import os
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from PIL import Image, ImageFilter
from torchvision import datasets

# Set plotting style for clean aesthetics
sns.set_theme(style="whitegrid")

# 1. Load dataset (CIFAR10 baseline; replace with ImageFolder if auditing custom images)
data_root = "/content/data"
ds = datasets.CIFAR10(root=data_root, train=True, download=True)
class_names = ds.classes
num_classes = len(class_names)

# 2. Audit class distribution, image quality, and annotations
# To make the audit faster for larger datasets, we can inspect a large subset or optimize the loop
total_samples = len(ds)
class_counts = np.zeros(num_classes, dtype=int)
widths, heights, means, sharpness_scores = [], [], [], []
corrupt_count = 0
invalid_label_count = 0

# Define audit sample size (audit all 50k or a large subset of 5000 for rapid iteration)
audit_limit = min(50000, total_samples)

for idx in range(audit_limit):
    img, label = ds[idx]

    # Annotation check
    if label is None or not (0 <= int(label) < num_classes):
        invalid_label_count += 1
        continue
    class_counts[int(label)] += 1

    # Image quality check
    try:
        if not isinstance(img, Image.Image):
            img = Image.fromarray(img)
        w, h = img.size
        widths.append(w)
        heights.append(h)

        # Convert to numpy array efficiently
        arr = np.asarray(img, dtype=np.float32) / 255.0
        means.append(float(arr.mean()))

        # Proxy sharpness via edge variance on grayscale to save computations
        gray_img = img.convert("L")
        edges = gray_img.filter(ImageFilter.FIND_EDGES)
        sharpness_scores.append(float(np.asarray(edges).var()))
    except Exception:
        corrupt_count += 1

imbalance_ratio = class_counts.max() / max(class_counts.min(), 1)

print("=== DATASET AUDIT SUMMARY ===")
print(f"Total samples audited : {audit_limit}")
print(f"Corrupt images        : {corrupt_count}")
print(f"Invalid annotations   : {invalid_label_count}")
print(f"Class counts          : {dict(zip(class_names, class_counts.tolist()))}")
print(f"Imbalance ratio       : {imbalance_ratio:.2f}x")
print(f"Resolution (W x H)    : {min(widths)}x{min(heights)} to {max(widths)}x{max(heights)}")
print(f"Mean pixel intensity  : {np.mean(means):.3f} (std {np.std(means):.3f})")
print(f"Edge sharpness (var)  : median {np.median(sharpness_scores):.1f}, min {np.min(sharpness_scores):.1f}")

# 3. Visualize results in a clean dashboard layout
fig = plt.figure(figsize=(16, 10))
gs = fig.add_gridspec(2, 3, height_ratios=[1, 1.2])

# Subplot 1: Class Distribution
ax1 = fig.add_subplot(gs[0, 0])
sns.barplot(x=class_names, y=class_counts, ax=ax1, palette="viridis", hue=class_names, legend=False)
ax1.set_title("Class Distribution (Train Split)", fontsize=12, fontweight='bold')
ax1.set_ylabel("Sample Count")
ax1.tick_params(axis="x", rotation=45)

# Subplot 2: Sharpness Distribution
ax2 = fig.add_subplot(gs[0, 1])
sns.histplot(sharpness_scores, bins=30, kde=True, ax=ax2, color="#4C78A8")
ax2.set_title("Image Sharpness Distribution", fontsize=12, fontweight='bold')
ax2.set_xlabel("Edge Variance (Sharpness)")

# Subplot 3: Pixel Intensity Distribution
ax3 = fig.add_subplot(gs[0, 2])
sns.histplot(means, bins=30, kde=True, ax=ax3, color="#E15759")
ax3.set_title("Mean Pixel Intensity Distribution", fontsize=12, fontweight='bold')
ax3.set_xlabel("Mean Pixel Value (Normalized)")

# Subplot 4: Sample Image Grid (Occupies the bottom row)
sub_gs = gs[1, :].subgridspec(2, 3)
for i in range(6):
    ax_img = fig.add_subplot(sub_gs[i // 3, i % 3])
    sample_img, sample_lbl = ds[i]
    ax_img.imshow(sample_img)
    ax_img.set_title(f"{class_names[sample_lbl]} (id={sample_lbl})", fontsize=10)
    ax_img.axis("off")

plt.suptitle("Dataset Audit & Quality Dashboard", fontsize=16, fontweight='bold', y=0.98)
plt.tight_layout()
plt.show()
