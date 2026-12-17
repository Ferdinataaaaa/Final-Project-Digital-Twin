"""Buat tile terrain 3D dari DTM untuk Cesium (format terrain-RGB, 0.1 m).

Jalankan di OSGeo4W Shell:
    python buat_terrain.py FILE_DTM FOLDER_WEB
contoh:
    python buat_terrain.py C:\\Users\\user\\Downloads\\digtwin\\hasil\\DTM_KIPP.tif C:\\Users\\user\\Downloads\\digtwin\\web

Hasil: FOLDER_WEB/terrain/{z}/{x}/{y}.png dan FOLDER_WEB/terrain_info.json
Tinggi di-encode:  h = (R*65536 + G*256 + B) * 0.1 - 10000   (alpha 0 = tidak ada data)
"""
import json, os, subprocess, sys
import numpy as np
from osgeo import gdal

SRC = sys.argv[1] if len(sys.argv) > 1 else os.path.join("hasil", "DTM_KIPP.tif")
WEB = sys.argv[2] if len(sys.argv) > 2 else "web"
MINZ, MAXZ = 12, 17
ULANG = "--ulang" in sys.argv

tmp = os.path.join(os.path.dirname(os.path.abspath(SRC)), "_terrain_rgba.tif")
out_dir = os.path.join(WEB, "terrain")
os.makedirs(WEB, exist_ok=True)

ds = gdal.Open(SRC)
b = ds.GetRasterBand(1)
nd = b.GetNoDataValue()
if nd is None:
    nd = -9999
W, H = ds.RasterXSize, ds.RasterYSize
print(f"DTM: {W} x {H} piksel, nodata = {nd}")

print("Mengubah tinggi menjadi RGB ...")
drv = gdal.GetDriverByName("GTiff")
out = drv.Create(tmp, W, H, 4, gdal.GDT_Byte,
                 options=["TILED=YES", "COMPRESS=DEFLATE", "BIGTIFF=IF_SAFER"])
out.SetGeoTransform(ds.GetGeoTransform())
out.SetProjection(ds.GetProjection())
for i, ci in enumerate((gdal.GCI_RedBand, gdal.GCI_GreenBand, gdal.GCI_BlueBand, gdal.GCI_AlphaBand), 1):
    out.GetRasterBand(i).SetColorInterpretation(ci)

sampel = []
BARIS = 512
for y0 in range(0, H, BARIS):
    n = min(BARIS, H - y0)
    a = b.ReadAsArray(0, y0, W, n).astype("float64")
    ok = np.isfinite(a) & (a != nd) & (a > -9000)
    v = np.clip(np.round((np.where(ok, a, 0) + 10000) * 10), 0, 16777215).astype(np.uint32)
    for i, kanal in enumerate(((v >> 16) & 255, (v >> 8) & 255, v & 255), 1):
        out.GetRasterBand(i).WriteArray(kanal.astype(np.uint8), 0, y0)
    out.GetRasterBand(4).WriteArray((ok * 255).astype(np.uint8), 0, y0)
    if ok.any():
        sampel.append(a[ok][::37])
out.FlushCache()
out = None
ds = None

semua = np.concatenate(sampel)
info = {"fallback": round(float(np.median(semua)), 2), "min": round(float(semua.min()), 2),
        "max": round(float(semua.max()), 2), "minz": MINZ, "maxz": MAXZ}
print("Tinggi DTM:", info)

if os.path.isdir(out_dir) and os.listdir(out_dir) and not ULANG:
    print("Folder terrain sudah ada, dilewati (tambahkan --ulang untuk membuat ulang)")
else:
    cmd = [sys.executable, "-m", "osgeo_utils.gdal2tiles", "--xyz", "-z", f"{MINZ}-{MAXZ}",
           "-r", "near", "-w", "none", "--processes=4", tmp, out_dir]
    print(">", " ".join(cmd))
    subprocess.run(cmd, check=True)

with open(os.path.join(WEB, "terrain_info.json"), "w") as f:
    json.dump(info, f)
print("Selesai. Tile terrain ada di", out_dir)
