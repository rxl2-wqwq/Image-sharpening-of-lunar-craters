"""Sapuan nilai k pada Highboost Filtering -> Gambar 3.5 + tabel metrik.

Metrik dihitung terhadap citra asli (full-reference) dan dirata-rata
atas citra rekomendasi. Hasil: output/figures/fig_3_5_k_sweep.png,
output/metrics/k_sweep.csv
"""

import cv2
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
from skimage.metrics import peak_signal_noise_ratio as psnr
from skimage.metrics import structural_similarity as ssim

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "dataset/blurred"
FIG = ROOT / "output/figures"
MET = ROOT / "output/metrics"

K_VALUES = np.arange(1.0, 8.01, 0.25)
METHODS_CSV = MET / "metrics_summary.csv"


def highboost(img, k, ksize=(5, 5), sigma=1.0):
    blur = cv2.GaussianBlur(img, ksize, sigma)
    mask = img.astype(np.float32) - blur.astype(np.float32)
    return np.clip(img.astype(np.float32) + k * mask, 0, 255).astype(np.uint8)


def main():
    names = sorted(pd.read_csv(METHODS_CSV)["Image"].unique())
    rows = []
    for name in names:
        orig = cv2.imread(str(DATA / f"{name}_orig.png"), cv2.IMREAD_GRAYSCALE)
        blur = cv2.imread(str(DATA / f"{name}_blur.png"), cv2.IMREAD_GRAYSCALE)
        if orig is None or blur is None:
            raise FileNotFoundError(name)
        for k in K_VALUES:
            out = highboost(blur, k)
            rows.append({"Image": name, "k": round(float(k), 2),
                         "PSNR": psnr(orig, out, data_range=255),
                         "SSIM": ssim(orig, out, data_range=255)})

    df = pd.DataFrame(rows)
    agg = df.groupby("k")[["PSNR", "SSIM"]].agg(["mean", "std"])
    agg.columns = [f"{m}_{s}" for m, s in agg.columns]
    agg = agg.reset_index()
    agg.round(4).to_csv(MET / "k_sweep.csv", index=False)

    best_psnr = agg.loc[agg.PSNR_mean.idxmax()]
    best_ssim = agg.loc[agg.SSIM_mean.idxmax()]

    fig, axes = plt.subplots(1, 2, figsize=(13, 4.8))
    for ax, metric, best, fmt in [
        (axes[0], "PSNR", best_psnr, "{:.2f} dB"),
        (axes[1], "SSIM", best_ssim, "{:.4f}"),
    ]:
        m, s = agg[f"{metric}_mean"], agg[f"{metric}_std"]
        ax.plot(agg.k, m, "o-", color="#1f77b4", lw=1.6, ms=4, label=f"{metric} (mean)")
        ax.fill_between(agg.k, m - s, m + s, color="#1f77b4", alpha=0.15, label="±1 std")
        ax.axvline(best.k, color="crimson", ls="--", lw=1,
                   label=f"k optimal = {best.k:g}")
        ax.plot(best.k, best[f"{metric}_mean"], "*", color="crimson", ms=14)
        ax.annotate(fmt.format(best[f"{metric}_mean"]), (best.k, best[f"{metric}_mean"]),
                    textcoords="offset points", xytext=(8, 8), fontsize=9, color="crimson")
        ax.set_xlabel("Faktor penguat k")
        ax.set_ylabel(metric)
        ax.set_title(f"{metric} vs k (rata-rata {len(names)} citra)")
        ax.grid(alpha=0.3)
        ax.legend(fontsize=8)

    fig.tight_layout()
    path = FIG / "fig_3_5_k_sweep.png"
    fig.savefig(path, dpi=150, bbox_inches="tight")
    print(path)

    # Bukti visual halo: ROI bibir kawah Tycho pada beberapa nilai k
    tycho = cv2.imread(str(DATA / "tycho_crater_terrestrial_blur.png"), cv2.IMREAD_GRAYSCALE)
    xs, ys, ws, hs = 200, 250, 220, 220
    zoom = 4
    show_k = [1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 5.0]
    fig, axes = plt.subplots(1, len(show_k), figsize=(3.2 * len(show_k), 4.2))
    for ax, k in zip(axes, show_k):
        roi = highboost(tycho, k)[ys:ys + hs, xs:xs + ws]
        ax.imshow(cv2.resize(roi, None, fx=zoom, fy=zoom, interpolation=cv2.INTER_NEAREST),
                  cmap="gray", vmin=0, vmax=255)
        ax.set_title(f"k = {k}", fontsize=11)
        ax.axis("off")
    fig.tight_layout()
    path = FIG / "fig_3_5_halo_roi.png"
    fig.savefig(path, dpi=150, bbox_inches="tight")
    print(path)
    print(agg.round(4).to_string(index=False))


if __name__ == "__main__":
    main()
