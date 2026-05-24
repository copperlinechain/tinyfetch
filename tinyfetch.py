#!/usr/bin/env python3
import os, shutil, platform

def mem():
    with open("/proc/meminfo") as f:
        d = dict(l.split(":", 1) for l in f if ":" in l)
    tot = int(d["MemTotal"].split()[0]) // 1024
    av = int(d["MemAvailable"].split()[0]) // 1024
    return f"{(tot-av)/1024:.1f}/{tot/1024:.0f}G"

def main():
    up = float(open("/proc/uptime").read().split()[0])
    d, h = int(up // 86400), int(up % 86400 // 3600)
    disk = shutil.disk_usage("/")
    print(f"{platform.system().lower()} {platform.release()} | up {d}d {h}h | "
          f"mem {mem()} | disk {disk.used*100//disk.total}% | {os.cpu_count()} cores")

if __name__ == "__main__":
    main()
