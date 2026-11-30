"""Susun Gambar 3.2(a)/(b): grid 5 kolom + baris ROI zoom, dan versi ROI saja.

Dibaca dari dataset/ (orig & blur) dan output/sharpened/ (3 metode),
hasil disimpan ke output/figures/.
"""

import cv2
import matplotlib.pyplot as plt
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CUR = ROOT / "dataset/blurred"          # *_orig.png, *_blur.png
SHARP = ROOT / "output/sharpened"
FIG = ROOT / "output/figures"

# (nama, ROI x, y, w, h) -- ROI diarahkan ke bibir kawah
CASES = {
    "fig_3_2a": ("tycho_crater_terrestrial", (200, 250, 220, 220)),
    "fig_3_2b": ("pierazzo_crater", (250, 230, 220, 220)),
}

SOURCES = [
    ("Original", None),
    ("Blurred (σ=1.5)", None),
    ("Laplacian (8-conn)", "Laplacian_8"),
    ("Unsharp Masking", "Unsharp_Masking"),
    ("Highboost (k=2.0)", "Highboost_2.0"),
]
ZOOM = 4
ROI_ZOOM = 6


def main():
    for out_name, (name, roi) in CASES.items():
        orig = cv2.imread(str(CUR / f"{name}_orig.png"))
        blur = cv2.imread(str(CUR / f"{name}_blur.png"))
        panels = [orig, blur] + [cv2.imread(str(SHARP / f"{name}_{m}.png")) for _, m in SOURCES[2:]]
        if any(p is None for p in panels):
            raise FileNotFoundError(name)
        labels = [label for label, _ in SOURCES]
        x, y, w, h = roi

        def crop(img, s):
            c = img[y:y + h, x:x + w]
            return cv2.cvtColor(cv2.resize(c, None, fx=s, fy=s, interpolation=cv2.INTER_NEAREST),
                                cv2.COLOR_BGR2RGB)

        # Fig 3.2: baris atas citra penuh, baris bawah ROI
        fig, axes = plt.subplots(2, 5, figsize=(20, 8.6))
        for col, (label, img) in enumerate(zip(labels, panels)):
            axes[0, col].imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
            axes[0, col].set_title(label, fontsize=11)
            axes[1, col].imshow(crop(img, ZOOM))
            for ax in (axes[0, col], axes[1, col]):
                ax.axis("off")
        axes[1, 0].set_ylabel(f"ROI ({x},{y}) {w}×{h} — {ZOOM}×", fontsize=10)
        fig.tight_layout()
        path = FIG / f"{out_name}_{name}.png"
        fig.savefig(path, dpi=150, bbox_inches="tight")
        plt.close(fig)
        print(path)

        # Subbab 3.2.2: ROI saja, diperbesar
        fig, axes = plt.subplots(1, 5, figsize=(20, 5))
        for ax, label, img in zip(axes, labels, panels):
            ax.imshow(crop(img, ROI_ZOOM))
            ax.set_title(f"{label}\nROI ({x},{y}) {w}×{h} {ROI_ZOOM}×", fontsize=9)
            ax.axis("off")
        fig.tight_layout()
        path = FIG / f"{out_name}_roi_{name}.png"
        fig.savefig(path, dpi=150, bbox_inches="tight")
        plt.close(fig)
        print(path)


if __name__ == "__main__":
    main()
