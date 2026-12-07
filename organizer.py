from pathlib import Path
import shutil

from config import FILE_CATEGORIES, OTHER_FOLDER


def get_category(file_path: Path) -> str:
    """Return the folder category for a file based on its extension."""
    extension = file_path.suffix.lower()

    for category, extensions in FILE_CATEGORIES.items():
        if extension in extensions:
            return category

    return OTHER_FOLDER


def get_unique_destination(destination: Path) -> Path:
    """Avoid overwriting a file by adding a number to its name."""
    if not destination.exists():
        return destination

    parent = destination.parent
    stem = destination.stem
    suffix = destination.suffix
    counter = 1

    while True:
        candidate = parent / f"{stem}_{counter}{suffix}"
        if not candidate.exists():
            return candidate
        counter += 1


def organize_folder(folder_path: Path):
    """
    Organize files directly inside folder_path.
    Existing subfolders are not scanned.
    Returns (moved_count, skipped_count, error_count).
    """
    folder_path = Path(folder_path).expanduser().resolve()

    moved_count = 0
    skipped_count = 0
    error_count = 0

    # Take a snapshot before creating category folders.
    for item in list(folder_path.iterdir()):
        if not item.is_file():
            skipped_count += 1
            continue

        try:
            category = get_category(item)
            category_folder = folder_path / category
            category_folder.mkdir(exist_ok=True)

            destination = get_unique_destination(category_folder / item.name)
            shutil.move(str(item), str(destination))
            print(f"Moved: {item.name} -> {category}/{destination.name}")
            moved_count += 1

        except (OSError, shutil.Error) as error:
            print(f"Could not move {item.name}: {error}")
            error_count += 1

    return moved_count, skipped_count, error_count
