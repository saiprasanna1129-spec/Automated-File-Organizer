from pathlib import Path
from organizer import organize_folder


def main():
    print("=" * 45)
    print("          AUTOMATED FILE ORGANIZER")
    print("=" * 45)

    default_folder = Path(__file__).parent / "test_files"
    print(f"\nPractice folder: {default_folder}")
    print("\n1. Organize the practice folder")
    print("2. Enter another folder path")
    print("3. Exit")

    choice = input("\nChoose an option (1-3): ").strip()

    if choice == "1":
        folder = default_folder
    elif choice == "2":
        entered_path = input("Enter the folder path: ").strip().strip('"')
        folder = Path(entered_path).expanduser()
    elif choice == "3":
        print("Goodbye!")
        return
    else:
        print("Invalid choice. Please run the program again.")
        return

    if not folder.exists() or not folder.is_dir():
        print("Error: The folder does not exist or is not a folder.")
        return

    print(f"\nSelected folder: {folder.resolve()}")
    confirm = input("Organize files in this folder? (yes/no): ").strip().lower()

    if confirm not in {"yes", "y"}:
        print("Cancelled. No files were moved.")
        return

    moved, skipped, errors = organize_folder(folder)

    print("\n" + "=" * 45)
    print("                 SUMMARY")
    print("=" * 45)
    print(f"Files organized : {moved}")
    print(f"Files skipped   : {skipped}")
    print(f"Errors          : {errors}")
    print("\nDone!")


if __name__ == "__main__":
    main()
