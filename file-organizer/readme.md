# File Organizer

A small Python script to keep folders organized by sorting files into directories based on their file extensions.

## What it does

- Sorts files into categories such as Images, Documents, Videos, Audio, Archives, and Code.
- Creates folders automatically when needed.
- Keeps files with the same name without overwriting them.
- Places unrecognized file types inside an `Others` folder.

## Project Structure

```text
file-organizer/
├── main.py
├── README.md
└── requirements.txt
```

## Run

```bash
python3 main.py ~/Downloads
```

Replace `~/Downloads` with the path of the folder you want to organize.

## Requirements

- Python 3.8 or newer
- No external packages required.

The script uses Python's built-in libraries.

## Note

Files are moved from their original location into category folders. It's a good idea to test it on a sample directory before running it on important files.