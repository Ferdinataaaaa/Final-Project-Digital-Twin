"""Gabungkan tile point cloud menjadi satu file LAZ.

Jalankan di OSGeo4W Shell, dari folder hasil:
    cd C:\\Users\\user\\Downloads\\digtwin\\hasil
    python gabung_pointcloud.py
"""
import glob, json, os, subprocess, sys

for sumber, keluar in [("pointcloud_bersih", "pointcloud_bersih_gabung.laz"),
                       ("pointcloud_ground", "pointcloud_ground_gabung.laz")]:
    tile = sorted(glob.glob(os.path.join(sumber, "*.laz")))
    print(f"{sumber}: {len(tile)} tile")
    if not tile:
        print("  KOSONG, dilewati (rerun buat_pointcloud.py dulu)")
        continue
    pipe = [{"type": "readers.las", "filename": t.replace("\\", "/")} for t in tile]
    pipe.append({"type": "filters.merge"})
    pipe.append({"type": "writers.las", "filename": keluar, "compression": "laszip",
                 "forward": "all", "minor_version": 4, "dataformat_id": 6})
    fn = f"_gabung_{sumber}.json"
    json.dump(pipe, open(fn, "w"), indent=1)
    r = subprocess.run(["pdal", "pipeline", fn])
    if r.returncode == 0:
        print(f"  -> {keluar} ({os.path.getsize(keluar)/1024/1024:.0f} MB)")
        os.remove(fn)
    else:
        print("  GAGAL, lihat pesan di atas")
