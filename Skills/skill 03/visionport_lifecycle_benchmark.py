"""Illustrative lifecycle chart using explicitly simulated latency values.

The stage values are synthetic teaching inputs. This module does not measure a
live API, TensorRT engine or GPU. Reported elapsed time is chart-generation time.
"""
from __future__ import annotations

import time
from pathlib import Path
from collections.abc import Sequence

import matplotlib.pyplot as plt
import numpy as np

DEFAULT_CONCURRENCY = (1, 4, 8, 16)
INGRESS_MS = (1.2, 1.5, 2.1, 3.4)
PREPROCESSING_MS = (4.5, 4.8, 5.2, 6.0)
GPU_INFERENCE_MS = (8.3, 9.1, 11.5, 15.2)
POSTPROCESSING_MS = (1.4, 1.6, 1.9, 2.3)


def _validate_concurrency(levels: Sequence[int]) -> tuple[int, ...]:
    values = tuple(levels)
    if len(values) != 4:
        raise ValueError("Exactly four concurrency levels are required.")
    if any(isinstance(value, bool) or not isinstance(value, int) or value < 1 for value in values):
        raise ValueError("Concurrency levels must be positive integers.")
    if tuple(sorted(set(values))) != values:
        raise ValueError("Concurrency levels must be strictly increasing and unique.")
    return values


def build_benchmark_figure(concurrency_levels: Sequence[int] | None = None):
    """Create a stacked chart; all stage inputs are illustrative, not measured."""
    levels = _validate_concurrency(concurrency_levels or DEFAULT_CONCURRENCY)
    x = np.arange(len(levels))
    width = 0.55
    ingress = np.asarray(INGRESS_MS)
    preprocessing = np.asarray(PREPROCESSING_MS)
    inference = np.asarray(GPU_INFERENCE_MS)
    postprocessing = np.asarray(POSTPROCESSING_MS)

    fig, ax = plt.subplots(figsize=(10, 6))
    ax.bar(x, ingress, width, label="API ingress (illustrative)")
    ax.bar(x, preprocessing, width, bottom=ingress, label="Preprocessing (illustrative)")
    bottom_inference = ingress + preprocessing
    ax.bar(x, inference, width, bottom=bottom_inference, label="GPU inference (illustrative)")
    bottom_post = bottom_inference + inference
    ax.bar(x, postprocessing, width, bottom=bottom_post, label="Postprocessing (illustrative)")

    for index, total in enumerate(ingress + preprocessing + inference + postprocessing):
        ax.text(x[index], total + 0.5, f"{total:.1f} ms", ha="center", va="bottom")

    ax.set_ylabel("Illustrative stage latency (ms)")
    ax.set_xlabel("Concurrency level")
    ax.set_title("VisionPort lifecycle stages — simulated example, not a live benchmark")
    ax.set_xticks(x, [str(value) for value in levels])
    ax.legend(loc="upper left")
    ax.grid(axis="y", linestyle="--", alpha=0.35)
    fig.tight_layout()
    return fig


def run_advanced_benchmark(output_filename="visionport_lifecycle_breakdown.png",
                           concurrency_levels=None, show=True):
    """Save the illustrative chart; elapsed time describes chart creation only."""
    output = Path(output_filename).expanduser()
    if output.suffix.lower() != ".png":
        raise ValueError("output_filename must use the .png extension")
    output.parent.mkdir(parents=True, exist_ok=True)
    started = time.perf_counter()
    figure = build_benchmark_figure(concurrency_levels)
    figure.savefig(output, dpi=220, bbox_inches="tight")
    plt.close(figure)
    generation_ms = (time.perf_counter() - started) * 1000
    print(f"Illustrative chart saved: {output.resolve()}")
    print(f"Chart-generation time (not inference latency): {generation_ms:.2f} ms")
    if show:
        from PIL import Image
        Image.open(output).show()
    return output


if __name__ == "__main__":
    run_advanced_benchmark()
