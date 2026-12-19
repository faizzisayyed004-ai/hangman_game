import os
import shutil
from pathlib import Path

EXTENSION_MAP = {
    ".pdf": "Documents", ".doc": "Documents", ".docx": "Documents",
    ".txt": "Documents", ".xlsx": "Documents", ".pptx": "Documents",
    ".jpg": "Images", ".jpeg": "Images", ".png": "Images",
    ".gif": "Images", ".webp": "Images",
    ".mp4": "Videos", ".mkv": "Videos", ".avi": "Videos", ".mov": "Videos",
    ".zip": "Archives", ".rar": "Archives", ".7z": "Archives", ".tar": "Archives",
    ".py": "Code", ".js": "Code", ".html": "Code", ".css": "Code",
    ".java": "Code", ".cpp": "Code",
}

CATEGORIES = {"Documents", "Images", "Videos", "Archives", "Code", "Others"}


def unique_path(dest: Path) -> Path:
    """Agar same naam ki file pehle se hai to naam ke aage _1, _2 laga do."""
    if not dest.exists():
        return dest
    counter = 1
    while True:
        new_dest = dest.with_name(f"{dest.stem}_{counter}{dest.suffix}")
        if not new_dest.exists():
            return new_dest
        counter += 1


def organize(folder: str):
    base = Path(folder)
    if not base.is_dir():
        print("Ye folder nahi mila. Path check karo.")
        return

    moved = 0
    skipped = 0
    summary = {}

    with os.scandir(base) as entries:
        files = [e for e in entries if e.is_file()]

    for entry in files:
        src = Path(entry.path)
        category = EXTENSION_MAP.get(src.suffix.lower(), "Others")
        target_dir = base / category

        try:
            target_dir.mkdir(exist_ok=True)
            dest = unique_path(target_dir / src.name)
            shutil.move(str(src), str(dest))
            moved += 1
            summary[category] = summary.get(category, 0) + 1
            print(f"Moved: {src.name} -> {category}/{dest.name}")
        except PermissionError:
            print(f"Permission nahi mili, skip: {src.name}")
            skipped += 1
        except FileExistsError:
            print(f"Naam collision, skip: {src.name}")
            skipped += 1
        except OSError as e:
            print(f"Error ({e}), skip: {src.name}")
            skipped += 1

    print("\n" + "=" * 40)
    print("EXECUTION SUMMARY")
    print("=" * 40)
    for cat, count in sorted(summary.items()):
        print(f"{cat:<12}: {count} file(s)")
    print("-" * 40)
    print(f"Total files moved  : {moved}")
    print(f"Total files skipped: {skipped}")
    print("=" * 40)


if __name__ == "__main__":
    path = input("Folder ka path daalo (e.g. C:\\Users\\Dell\\Desktop\\test_folder): ").strip().strip('"')
    organize(path)