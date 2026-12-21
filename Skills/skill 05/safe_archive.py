"""Safe ZIP extraction for student-provided dataset archives."""
from __future__ import annotations

import stat
import zipfile
from pathlib import Path, PurePosixPath

DEFAULT_MAX_FILES = 100_000
DEFAULT_MAX_UNCOMPRESSED_BYTES = 4 * 1024**3
DEFAULT_MAX_FILE_BYTES = 2 * 1024**3
DEFAULT_MAX_COMPRESSION_RATIO = 200.0


class UnsafeArchiveError(ValueError):
    """Raised when an archive member or archive size violates safety limits."""


def _safe_member_path(name: str) -> PurePosixPath:
    if not name or "\x00" in name or "\\" in name:
        raise UnsafeArchiveError(f"Invalid archive member path: {name!r}")
    path = PurePosixPath(name)
    if path.is_absolute() or any(part in ("", ".", "..") for part in path.parts):
        raise UnsafeArchiveError(f"Unsafe archive member path: {name!r}")
    if path.parts and (":" in path.parts[0] or path.parts[0].startswith("~")):
        raise UnsafeArchiveError(f"Drive or home-relative path not allowed: {name!r}")
    return path


def safe_extract_zip(
    archive_path: str | Path,
    destination: str | Path,
    *,
    max_files: int = DEFAULT_MAX_FILES,
    max_uncompressed_bytes: int = DEFAULT_MAX_UNCOMPRESSED_BYTES,
    max_file_bytes: int = DEFAULT_MAX_FILE_BYTES,
    max_compression_ratio: float = DEFAULT_MAX_COMPRESSION_RATIO,
) -> list[Path]:
    """Extract after rejecting traversal, absolute paths, symlinks and ZIP bombs."""
    archive = Path(archive_path).expanduser().resolve()
    target = Path(destination).expanduser().resolve()
    if not archive.is_file():
        raise FileNotFoundError(archive)
    if min(max_files, max_uncompressed_bytes, max_file_bytes) < 1 or max_compression_ratio <= 0:
        raise ValueError("Archive limits must be positive")
    target.mkdir(parents=True, exist_ok=True)

    with zipfile.ZipFile(archive) as zipped:
        members = zipped.infolist()
        if len(members) > max_files:
            raise UnsafeArchiveError("Archive entry-count limit exceeded")
        total_size = sum(info.file_size for info in members if not info.is_dir())
        if total_size > max_uncompressed_bytes:
            raise UnsafeArchiveError("Archive expanded-size limit exceeded")

        validated = []
        seen = set()
        for info in members:
            member = _safe_member_path(info.filename)
            normalized = member.as_posix().rstrip("/")
            if normalized in seen:
                raise UnsafeArchiveError(f"Duplicate archive member: {info.filename!r}")
            seen.add(normalized)
            mode = (info.external_attr >> 16) & 0xFFFF
            if stat.S_ISLNK(mode):
                raise UnsafeArchiveError(f"Symbolic link not allowed: {info.filename!r}")
            if info.file_size < 0 or info.file_size > max_file_bytes:
                raise UnsafeArchiveError(f"Member too large: {info.filename!r}")
            if info.file_size and info.compress_size == 0:
                raise UnsafeArchiveError(f"Invalid compressed size: {info.filename!r}")
            if info.compress_size and info.file_size / info.compress_size > max_compression_ratio:
                raise UnsafeArchiveError(f"Suspicious compression ratio: {info.filename!r}")
            output = (target / Path(*member.parts)).resolve()
            try:
                output.relative_to(target)
            except ValueError as error:
                raise UnsafeArchiveError(f"Member escapes extraction root: {info.filename!r}") from error
            validated.append((info, output))

        written = []
        for info, output in validated:
            if info.is_dir():
                output.mkdir(parents=True, exist_ok=True)
                continue
            output.parent.mkdir(parents=True, exist_ok=True)
            if output.exists():
                raise UnsafeArchiveError(f"Refusing to overwrite existing file: {output}")
            with zipped.open(info, "r") as source, output.open("xb") as destination_file:
                copied = 0
                while True:
                    chunk = source.read(1024 * 1024)
                    if not chunk:
                        break
                    copied += len(chunk)
                    if copied > max_file_bytes:
                        raise UnsafeArchiveError("Member expanded beyond configured limit")
                    destination_file.write(chunk)
            written.append(output)
    return written
