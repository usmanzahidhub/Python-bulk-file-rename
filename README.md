# 📂 Bulk File Renamer (Python)

![Python](https://img.shields.io/badge/Python-3.14.3-blue)
![Status](https://img.shields.io/badge/Project-Complete-green)

A simple Python automation script that renames multiple files in a folder using sequential numbering and an optional prefix.

This project was created to automate the repetitive task of renaming large numbers of files. Instead of manually renaming files one by one, this script allows you to select a folder and rename all files automatically in just a few seconds.

---

# ✨ Features

- 📁 Select a folder using a graphical dialog
- 🔢 Automatically rename all files in the selected directory
- 🏷 Add a custom prefix to filenames
- 🔢 Sequential numbering with zero-padding (`001`, `002`, `003`)
- 📄 Keeps the original file extensions
- ⚠ Prevents overwriting existing files
- 📊 Displays progress while renaming files
- 🛑 Handles errors gracefully

---

# 📸 Example

## Before Renaming

```
image.png
document.pdf
notes.txt
```

## After Renaming (Prefix: `file_`)

```
file_001.png
file_002.pdf
file_003.txt
```

---

# ⚙️ How It Works

1. The program opens a folder selection dialog.
2. The user selects the directory containing files.
3. The script collects all files in that folder.
4. Files are sorted to ensure consistent numbering.
5. Each file is renamed using the format:

```
<prefix><number><extension>
```

Example:

```
file_001.txt
file_002.txt
file_003.txt
```

6. If a file with the new name already exists, the script skips that file and continues processing.

---

# 🗂 Project Structure

```
bulk-file-renamer
│
├── renamer.py
└── README.md
```

---

# 🚀 How to Run the Script

### 1️⃣ Clone the repository

```bash
git clone https://github.com/yourusername/bulk-file-renamer.git
```

### 2️⃣ Navigate into the project

```bash
cd bulk-file-renamer
```

### 3️⃣ Run the script

```bash
python renamer.py
```

---

# 📋 Usage

1. Run the script.
2. A folder selection dialog will appear.
3. Select the folder containing the files.
4. Enter the prefix for the filenames.
5. The script will rename all files automatically.

Example console output:

```
Renamed  1/10
Renamed  2/10
Renamed  3/10
Renaming completed.
```

---

# 🔮 Possible Future Improvements

Some ideas for improving this project in the future:

- Add suffix support
- Add a graphical interface (GUI)
- Add a progress bar
- Support renaming files inside subfolders
- Allow command-line arguments

---

# 👨‍💻 Author

Created by **Usman Zahid**

If you found this project useful, feel free to ⭐ the repository.

---
