# Automated File Organizer

A beginner-friendly Python project that organizes files into folders based on file extensions.

## Features

- Sorts images, documents, videos, audio, archives, and code files.
- Places unrecognized file types in an `Others` folder.
- Creates category folders automatically.
- Avoids overwriting files with the same name.
- Includes a confirmation step before moving files.
- Uses only Python's standard library.

## Requirements

- Python 3.9 or newer
- Visual Studio Code (recommended)

No external Python packages are required.

## Project structure

```text
AutomatedFileOrganizer/
├── main.py
├── organizer.py
├── config.py
├── requirements.txt
├── README.md
└── test_files/
```

## Run in VS Code

1. Open this folder in VS Code.
2. Open the integrated terminal: **Terminal → New Terminal**.
3. Run:

   ```bash
   python main.py
   ```

   On some systems, use `python3 main.py`.

4. Choose option `1` to organize the included practice folder, or option `2` to enter another folder path.
5. Confirm the action when prompted.

## Important safety note

Test with copies of files first. The program moves files in the selected folder directly into category subfolders. It does not scan existing subfolders recursively. Do not select important folders such as your Desktop, Documents, or Downloads until you understand the behavior and have backed up your files.

## Example

A practice folder containing `photo.jpg`, `notes.pdf`, and `song.mp3` will be organized into:

```text
test_files/
├── Images/
│   └── photo.jpg
├── Documents/
│   └── notes.pdf
└── Audio/
    └── song.mp3
```

## Internship Details

- **Organization:** Codtech IT Solutions Pvt. Ltd.
- **Internship Domain:** Python Programming
- **Internship ID:** CIS590
- **Project Name:** Automated File Organizer
- **Project Type:** Internship Project
