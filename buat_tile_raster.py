"""Buat tile web (XYZ) dari raster hasil: DTM, DSM, nDSM, hillshade, slope.

Jalankan di OSGeo4W Shell:
    python buat_tile_raster.py FOLDER_TIF FOLDER_WEB
contoh:
    python buat_tile_raster.py C:\\Users\\user\\Downloads\\digtwin\\hasil C:\\Users\\user\\Downloads\\digtwin\\web

File yang dicari di FOLDER_TIF (yang tidak ada dilewati):
    DTM_KIPP.tif  DSM_KIPP.tif  nDSM.tif (atau nDSM_KIPP.tif)  hillshade.tif  slope.tif
Hasil: FOLDER_WEB/dtm, dsm, ndsm, hillshade, slope  +  raster_info.json
Tambahkan --ulang untuk membuat ulang layer yang tilenya sudah ada.
"""
import json, os, subprocess, sys
import numpy as np
from osgeo import gdal

args = [a for a in sys.argv[1:] if not a.startswith("--")]
ULANG = "--ulang" in sys.argv
SRC = args[0] if len(args) > 0 else "."
WEB = args[1] if len(args) > 1 else "web"
ZOOM = "14-18"
TMP = os.path.join(SRC, "_tmp_tile")
os.makedirs(TMP, exist_ok=True)
os.makedirs(WEB, exist_ok=True)

# warna (RGB), rendah -> tinggi
ELEVASI = [(43, 131, 186), (171, 221, 164), (255, 255, 191), (253, 174, 97), (215, 25, 28)]


def cari(*nama):
    for n in nama:
        p = os.path.join(SRC, n)
        if os.path.exists(p):
            return p
    return None


def run(cmd):
    print(">", " ".join(cmd))
    subprocess.run(cmd, check=True)


def persentil(path, lo=1, hi=99):
    ds = gdal.Open(path)
    b = ds.GetRasterBand(1)
    nd = b.GetNoDataValue()
    f = max(1.0, max(ds.RasterXSize, ds.RasterYSize) / 2500.0)
    a = b.ReadAsArray(buf_xsize=int(ds.RasterXSize / f), buf_ysize=int(ds.RasterYSize / f)).astype("float64")
    m = np.isfinite(a) & (a > -9000)
    if nd is not None:
        m &= a != nd
    return float(np.percentile(a[m], lo)), float(np.percentile(a[m], hi))


def tile(src, nama, stops, warna, alpha=None):
    out = os.path.join(WEB, nama)
    if os.path.isdir(out) and os.listdir(out) and not ULANG:
        print(f"[{nama}] tile sudah ada, dilewati (pakai --ulang untuk membuat ulang)")
        return
    ramp = os.path.join(TMP, nama + "_ramp.txt")
    with open(ramp, "w") as f:
        f.write("nv 0 0 0 0\n")
        for i, (v, (r, g, b)) in enumerate(zip(stops, warna)):
            f.write(f"{v:.3f} {r} {g} {b} {alpha[i] if alpha else 255}\n")
    rgba = os.path.join(TMP, nama + "_rgba.tif")
    run(["gdaldem", "color-relief", src, ramp, rgba, "-alpha", "-co", "COMPRESS=DEFLATE"])
    run([sys.executable, "-m", "osgeo_utils.gdal2tiles", "--xyz", "-z", ZOOM, "-w", "none",
         "--processes=4", rgba, out])


info_path = os.path.join(WEB, "raster_info.json")
info = json.load(open(info_path)) if os.path.exists(info_path) else {}

for nama, p in (("dtm", cari("DTM_KIPP.tif")), ("dsm", cari("DSM_KIPP.tif"))):
    if not p:
        print(f"[{nama}] file tidak ditemukan, dilewati"); continue
    lo, hi = persentil(p)
    info[nama] = [round(lo, 1), round(hi, 1)]
    tile(p, nama, list(np.linspace(lo, hi, 5)), ELEVASI)

p = cari("nDSM.tif", "nDSM_KIPP.tif", "ndsm.tif")
if p:
    info["ndsm"] = [0, 60]
    warna = [(255, 255, 178)] * 2 + [(254, 204, 92), (253, 141, 60), (240, 59, 32), (189, 0, 38)]
    # 0 m transparan (tanah kosong), 0.5 m ke atas makin merah
    tile(p, "ndsm", [0, 0.5, 5, 15, 30, 60], warna, alpha=[0, 255, 255, 255, 255, 255])
else:
    print("[ndsm] file tidak ditemukan, dilewati")

p = cari("hillshade.tif")
if p:
    tile(p, "hillshade", [1, 255], [(0, 0, 0), (255, 255, 255)])
else:
    print("[hillshade] file tidak ditemukan, dilewati")

p = cari("slope.tif")
if p:
    info["slope"] = [0, 60]
    warna = [(26, 150, 65), (166, 217, 106), (255, 255, 192), (253, 174, 97), (215, 25, 28), (130, 0, 0)]
    tile(p, "slope", [0, 5, 10, 20, 35, 60], warna)
else:
    print("[slope] file tidak ditemukan, dilewati")

with open(info_path, "w") as f:
    json.dump(info, f)
print("Selesai. Tile ada di", WEB)
