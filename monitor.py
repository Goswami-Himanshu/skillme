import os
import shutil
from datetime import datetime


def disk_usage(path):
    usage = shutil.disk_usage(path)
    gb = 1024 ** 3
    return usage.total / gb, usage.used / gb, usage.free / gb


def human_size(num_bytes):
    size = float(num_bytes)
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if size < 1024 or unit == "TB":
            return f"{size:.1f} {unit}"
        size /= 1024


def folder_size(path):
    total = 0
    for root, _, files in os.walk(path):
        for name in files:
            try:
                total += os.path.getsize(os.path.join(root, name))
            except (PermissionError, OSError):
                continue
    return total


def largest_files(path, n=5):
    items = []
    for root, _, files in os.walk(path):
        for name in files:
            filepath = os.path.join(root, name)
            try:
                items.append((os.path.getsize(filepath), filepath))
            except (PermissionError, OSError):
                continue
    items.sort(key=lambda item: item[0], reverse=True)
    return items[:n]


def count_extensions(path):
    counts = {}
    for root, _, files in os.walk(path):
        for name in files:
            ext = os.path.splitext(name)[1].lower() or "no_ext"
            counts[ext] = counts.get(ext, 0) + 1
    return counts


def main():
    path = input("Enter folder path (press Enter for current folder): ").strip() or "."
    if not os.path.isdir(path):
        print(f"Folder not found: {path}")
        return

    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    total_gb, used_gb, free_gb = disk_usage(path)
    free_pct = (free_gb / total_gb) * 100 if total_gb else 0.0
    total_bytes = folder_size(path)
    formatted_folder = human_size(total_bytes)
    top_files = largest_files(path, 5)
    ext_counts = sorted(count_extensions(path).items(), key=lambda item: item[1], reverse=True)

    print(f"\nSystem Health Report ({now})")
    print(f"Scanned Folder: {os.path.abspath(path)}")
    print(f"Disk Space: {total_gb:.1f} GB total | {used_gb:.1f} GB used | {free_gb:.1f} GB free ({free_pct:.1f}% free)")
    print(f"Folder Size: {formatted_folder}")

    print("\nTop 5 Largest Files:")
    if top_files:
        for size, filepath in top_files:
            print(f"  {human_size(size):>10}  {filepath}")
    else:
        print("  No files found.")

    print("\nFile Counts by Extension:")
    if ext_counts:
        for ext, count in ext_counts:
            print(f"  {count} {ext}")
    else:
        print("  No files found.")

    with open("health_log.txt", "a", encoding="utf-8") as log_file:
        log_file.write(f"{now} | Free Disk: {free_pct:.1f}% | Folder Size: {formatted_folder}\n")


if __name__ == "__main__":
    main()