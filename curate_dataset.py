#!/usr/bin/env python3
"""
Curate downloaded NASA images: keep only lunar crater images, rename descriptively.
"""
import os
import shutil

RAW_DIR = "dataset/raw"
CURATED_DIR = "dataset/curated"
os.makedirs(CURATED_DIR, exist_ok=True)

# Mapping: downloaded filename -> curated name
KEEP = {
    "22_Tycho_Crater_terrestrial.png": "tycho_crater_terrestrial.png",
    "49_Reiner_Gamma_terrestrial.png": "reiner_gamma_swirl.png",
    "shackleton-1.png": "shackleton_crater_rim.png",
    "plato.jpg": "plato_crater_vent.jpg",
    "MalapertMassif-1.png": "malapert_massif.png",
    "Komarov.png": "komarov_crater_fractured.png",
    "s4-1280.jpg": "dionysius_crater_rim.jpg",
    "pit.png": "lunar_pit_collapse.png",
    "PIA23210.tif": "wrinkle_ridges_mare_frigoris.tif",
    "m1265532953.jpg": "pierazzo_crater.jpg",
    "PIA13515.tif": "natural_bridge_moon.tif",
    "12_Aristarchus_Plateau_terrestrial.png": "aristarchus_plateau_oblique.png",
    "lunarbeauty.png": "aristarchus_crater_rays.png",
    "CopernPeak-2.png": "copernicus_central_peak.png",
    "PIA13517.tif": "lunar_surface_color_composite.tif",
    "apollo_11_trails.png": "apollo11_landing_site.png",
    "content_jackson_crop1.png": "jackson_crater_ridge.png",
    "hawke.png": "jackson_crater_peak.png",
    "jacksoncrater.jpg": "jackson_crater.jpg",
    "RyderCrater.jpg": "ryder_crater_oblique.jpg",
    "s5-1280.jpg": "clerke_crater_interior.jpg",
    "Aristarchus.jpg": "aristarchus_crater_lro.png",
    "PIA14426.jpg": "fresh_crater_ejecta.jpg",
    "lro_hadley.jpg": "hadley_rille.jpg",
    "PIA14024.tif": "moon_north_pole.tif",
    "bruno.jpg": "giordano_bruno_crater.jpg",
    "tycho-crater.jpg": "tycho_crater_hubble.jpg",
    "cassini_moon.jpg": "moon_from_cassini.jpg",
    "lunarorb_copernicus.jpg": "copernicus_lunar_orbiter.jpg",
    "PIA02975.jpg": "ranger7_first_moon_image.jpg",
    "surveyor7_mosaic.jpg": "surveyor7_mosaic.jpg",
}

def main():
    kept = 0
    for src_name, dst_name in KEEP.items():
        src = os.path.join(RAW_DIR, src_name)
        dst = os.path.join(CURATED_DIR, dst_name)
        if os.path.exists(src):
            shutil.copy2(src, dst)
            size_mb = os.path.getsize(dst) / (1024 * 1024)
            print(f"✓ {dst_name} ({size_mb:.1f} MB)")
            kept += 1
        else:
            print(f"✗ Missing: {src_name}")
    
    print(f"\nCurated {kept} images to {CURATED_DIR}/")
    print("\nRecommended subset for sharpening project (10-15 diverse craters):")
    RECOMMENDED = [
        "tycho_crater_terrestrial.png",
        "copernicus_central_peak.png",
        "aristarchus_crater_rays.png",
        "shackleton_crater_rim.png",
        "dionysius_crater_rim.jpg",
        "pierazzo_crater.jpg",
        "giordano_bruno_crater.jpg",
        "jackson_crater.jpg",
        "komarov_crater_fractured.png",
        "aristarchus_plateau_oblique.png",
        "reiner_gamma_swirl.png",
        "malapert_massif.png",
        "plato_crater_vent.jpg",
        "hadley_rille.jpg",
        "tycho_crater_hubble.jpg",
    ]
    for name in RECOMMENDED:
        path = os.path.join(CURATED_DIR, name)
        if os.path.exists(path):
            size_mb = os.path.getsize(path) / (1024 * 1024)
            print(f"  ★ {name} ({size_mb:.1f} MB)")

if __name__ == "__main__":
    main()