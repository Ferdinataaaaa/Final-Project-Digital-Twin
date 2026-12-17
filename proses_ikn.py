"""Tahap A otomatis: DTM, DSM, hillshade, slope, kontur.
Jalankan di OSGeo4W Shell dari folder yang berisi data25.laz:  python proses_ikn.py
"""
import glob, json, math, os, subprocess, sys

INPUT = "data25.laz"
SIZE = 500      # ukuran petak (m)
BUFFER = 25     # tumpang tindih (m)
RES = 0.5       # resolusi raster (m)
ND = -9999


def run(cmd):
    subprocess.run(cmd, check=True)


info = json.loads(subprocess.check_output(["pdal", "info", INPUT, "--summary"]))
b = info["summary"]["bounds"]
x0, y0 = math.floor(b["minx"]), math.floor(b["miny"])

for d in ("auto_tiles", "auto_las", "auto_dtm", "auto_dsm", "hasil"):
    os.makedirs(d, exist_ok=True)

if not os.path.exists("auto_tiles/selesai.txt"):
    print("Memotong petak (bisa lama)...")
    run(["pdal", "tile", INPUT, "auto_tiles/t_#.laz",
         "--length", str(SIZE), "--buffer", str(BUFFER),
         "--origin_x", str(x0), "--origin_y", str(y0)])
    open("auto_tiles/selesai.txt", "w").close()

tiles = sorted(glob.glob("auto_tiles/*.laz"))
gagal = []
for k, f in enumerate(tiles, 1):
    name = os.path.splitext(os.path.basename(f))[0]
    i, j = map(int, name.split("_")[1:])
    done = f"auto_las/{name}.ok"
    if os.path.exists(done):
        continue
    print(f"[{k}/{len(tiles)}] {name}")
    cells = int(SIZE / RES)
    grid = dict(type="writers.gdal", resolution=RES,
                origin_x=x0 + i * SIZE, origin_y=y0 + j * SIZE,
                width=cells, height=cells, data_type="float32",
                nodata=ND, gdalopts="COMPRESS=DEFLATE")
    pipeline = [
        f.replace("\\", "/"),
        {"type": "filters.assign",
         "value": ["Classification = 0", "ReturnNumber = 1", "NumberOfReturns = 1"]},
        {"type": "filters.outlier", "method": "statistical",
         "mean_k": 8, "multiplier": 2.5},
        {"type": "filters.csf", "resolution": 1.0, "threshold": 0.5,
         "where": "Classification != 7"},
        {"type": "writers.las", "filename": f"auto_las/{name}.laz", "forward": "all"},
        dict(grid, filename=f"auto_dsm/{name}.tif", output_type="max",
             where="Classification != 7"),
        dict(grid, filename=f"auto_dtm/{name}.tif", output_type="mean",
             where="Classification == 2"),
    ]
    with open("pipeline.json", "w") as fh:
        json.dump(pipeline, fh)
    if subprocess.run(["pdal", "pipeline", "pipeline.json"]).returncode == 0:
        open(done, "w").close()
    else:
        gagal.append(name)

if gagal:
    sys.exit(f"Petak gagal: {gagal}. Kirim pesan error, lalu jalankan ulang.")

print("Menggabungkan petak...")
for kind in ("dtm", "dsm"):
    with open(f"{kind}.txt", "w") as fh:
        fh.write("\n".join(glob.glob(f"auto_{kind}/*.tif")))
    run(["gdalbuildvrt", "-overwrite", "-input_file_list", f"{kind}.txt", f"{kind}.vrt"])

opt = ["-co", "COMPRESS=DEFLATE", "-co", "TILED=YES", "-co", "BIGTIFF=IF_SAFER"]
run(["gdal_translate"] + opt + ["dsm.vrt", "hasil/DSM_KIPP.tif"])
run(["gdal_translate"] + opt + ["dtm.vrt", "hasil/DTM_raw.tif"])

print("Mengisi lubang DTM...")
run([sys.executable, "-m", "osgeo_utils.gdal_fillnodata",
     "-md", "200", "hasil/DTM_raw.tif", "hasil/DTM_KIPP.tif"])

print("Hillshade, slope, kontur...")
run(["gdaldem", "hillshade", "hasil/DTM_KIPP.tif", "hasil/hillshade.tif",
     "-az", "315", "-alt", "45", "-compute_edges"])
run(["gdaldem", "slope", "hasil/DTM_KIPP.tif", "hasil/slope.tif", "-compute_edges"])
if os.path.exists("hasil/kontur_1m.gpkg"):
    os.remove("hasil/kontur_1m.gpkg")
run(["gdal_contour", "-a", "elev", "-i", "1", "-f", "GPKG",
     "hasil/DTM_KIPP.tif", "hasil/kontur_1m.gpkg"])
print("Selesai. Hasil ada di folder 'hasil'.")
