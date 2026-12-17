"""Buat point cloud BERSIH (tanpa noise) dan GROUND-ONLY dari hasil proses_ikn.py.

Jalankan di OSGeo4W Shell, di folder yang sama dengan proses_ikn.py (berisi data25.laz dan auto_las/):
    python buat_pointcloud.py

Yang dilakukan per petak di auto_las/:
  1. Dipotong kembali ke petak 500 m murni (buang tumpang tindih 25 m, supaya tidak ada titik ganda)
  2. bersih/  : semua titik kecuali noise (Classification 7)
  3. ground/  : hanya titik ground (Classification 2)
Hasil: folder hasil/pointcloud_bersih dan hasil/pointcloud_ground (satu file .laz per petak).
"""
import glob, json, math, os, subprocess, sys

INPUT = "data25.laz"
SIZE = 500          # harus sama dengan proses_ikn.py
EPS = 1e-6

info = json.loads(subprocess.check_output(["pdal", "info", INPUT, "--summary"]))
b = info["summary"]["bounds"]
x0, y0 = math.floor(b["minx"]), math.floor(b["miny"])

d_bersih = os.path.join("hasil", "pointcloud_bersih")
d_ground = os.path.join("hasil", "pointcloud_ground")
for d in (d_bersih, d_ground):
    os.makedirs(d, exist_ok=True)

tiles = sorted(glob.glob("auto_las/*.laz"))
if not tiles:
    sys.exit("Folder auto_las/ kosong atau tidak ada. Jalankan proses_ikn.py dulu.")
gagal, kosong = [], []
os.makedirs("auto_las_pc_ok", exist_ok=True)


def jalankan(f, bounds, limits, keluar):
    """Satu pipeline: baca -> crop petak murni -> saring kelas -> tulis."""
    pipe = [
        f.replace("\\", "/"),
        {"type": "filters.crop", "bounds": bounds},
        {"type": "filters.range", "limits": limits},
        {"type": "writers.las", "filename": keluar.replace("\\", "/"),
         "compression": "laszip", "forward": "all"},
    ]
    with open("pipeline_pc.json", "w") as fh:
        json.dump(pipe, fh)
    return subprocess.run(["pdal", "pipeline", "pipeline_pc.json"]).returncode == 0


for k, f in enumerate(tiles, 1):
    name = os.path.splitext(os.path.basename(f))[0]
    i, j = map(int, name.split("_")[1:])
    if os.path.exists(os.path.join("auto_las_pc_ok", name + ".ok")):
        continue
    print(f"[{k}/{len(tiles)}] {name}")
    xa, xb = x0 + i * SIZE, x0 + (i + 1) * SIZE - EPS
    ya, yb = y0 + j * SIZE, y0 + (j + 1) * SIZE - EPS
    bounds = f"([{xa:.6f},{xb:.6f}],[{ya:.6f},{yb:.6f}])"
    ob = os.path.join(d_bersih, name + ".laz")
    og = os.path.join(d_ground, name + ".laz")
    ok1 = jalankan(f, bounds, "Classification![7:7]", ob)
    ok2 = jalankan(f, bounds, "Classification[2:2]", og)
    if not (ok1 and ok2):
        gagal.append(name)
        continue
    if not os.path.exists(og):
        kosong.append(name)      # petak tanpa titik ground (kelas 2)
    open(os.path.join("auto_las_pc_ok", name + ".ok"), "w").close()

if kosong:
    print("Petak tanpa titik ground:", kosong)
if gagal:
    sys.exit(f"Petak gagal: {gagal}. Kirim pesan error, lalu jalankan ulang.")
print("Selesai. Lihat hasil/pointcloud_bersih dan hasil/pointcloud_ground")
