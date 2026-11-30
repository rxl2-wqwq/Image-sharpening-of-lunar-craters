"""Gambar kegagalan visual Highboost: halo di bibir kawah + noise di area bayangan.

Output: output/figures/fig_3_6_failure_visual.png
"""

import cv2
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "dataset/blurred"
FIG = ROOT / "output/figures"

IMAGE = "tycho_crater_terrestrial"
K_SHOW = [2.0, 3.0, 4.0, 5.0]
ROIS = [
    ("Bibir kawah", (200, 250, 220, 220)),
    ("Area bayangan", (450, 380, 180, 180)),
]
ZOOM = {"Bibir kawah": 4, "Area bayangan": 5}


def highboost(img, k, ksize=(5, 5), sigma=1.0):
    blur = cv2.GaussianBlur(img, ksize, sigma)
    mask = img.astype(np.float32) - blur.astype(np.float32)
    return np.clip(img.astype(np.float32) + k * mask, 0, 255).astype(np.uint8)


def main():
    blur = cv2.imread(str(DATA / f"{IMAGE}_blur.png"), cv2.IMREAD_GRAYSCALE)
    panels = [("Blurred", blur)] + [(f"k = {k}", highboost(blur, k)) for k in K_SHOW]

    fig, axes = plt.subplots(2, len(panels), figsize=(3.4 * len(panels), 7.6))
    for row, (label, (x, y, w, h)) in enumerate(ROIS):
        for col, (title, img) in enumerate(panels):
            crop = img[y:y + h, x:x + w]
            crop = cv2.resize(crop, None, fx=ZOOM[label], fy=ZOOM[label],
                              interpolation=cv2.INTER_NEAREST)
            ax = axes[row, col]
            ax.imshow(crop, cmap="gray", vmin=0, vmax=255)
            ax.axis("off")
            if row == 0:
                ax.set_title(title, fontsize=11)
        axes[row, 0].text(-0.06, 0.5, f"{label}\nROI ({x},{y}) {w}×{h}",
                          transform=axes[row, 0].transAxes, rotation=90,
                          va="center", ha="right", fontsize=9)

    fig.tight_layout()
    path = FIG / "fig_3_6_failure_visual.png"
    fig.savefig(path, dpi=150, bbox_inches="tight")
    print(path)


if __name__ == "__main__":
    main()
