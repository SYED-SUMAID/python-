from pathlib import Path
import shutil
import argparse

FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".svg", ".webp"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".xlsx", ".pptx"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi"],
    "Audio": [".mp3", ".wav", ".aac", ".flac"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Code": [".py", ".js", ".html", ".css", ".java", ".cpp"],
}


def get_category(file):
    extension = file.suffix.lower()

    for category, extensions in FILE_CATEGORIES.items():
        if extension in extensions:
            return category

    return "Others"


def organize_files(folder):
    folder = Path(folder).expanduser().resolve()

    if not folder.is_dir():
        print("Error: Folder does not exist.")
        return

    moved = 0

    for file in list(folder.iterdir()):
        if not file.is_file():
            continue

        category = get_category(file)
        destination = folder / category
        destination.mkdir(exist_ok=True)

        target = destination / file.name
        counter = 1

        while target.exists():
            target = destination / f"{file.stem}_{counter}{file.suffix}"
            counter += 1

        shutil.move(str(file), str(target))
        print(f"Moved: {file.name} -> {category}/")
        moved += 1

    print(f"\nOrganization complete. {moved} files moved.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Organize files into folders based on file type."
    )

    parser.add_argument("folder", help="Path of the folder to organize")

    args = parser.parse_args()
    organize_files(args.folder)