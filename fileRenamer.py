"""
Bulk File Renamer

Description:
This script automatically renames all files in a selected folder using
sequential numbering with an optional prefix. It preserves the original
file extensions and prevents overwriting existing files.

Features:
- Select folder using a graphical dialog (Tkinter)
- Automatically rename multiple files
- Sequential numbering with zero padding (001, 002, 003)
- Optional prefix for file names
- Skips files if the target filename already exists
- Displays progress during renaming
- Handles errors gracefully

Usage:
1. Run the script.
2. Select the folder containing the files.
3. Enter a prefix for the new filenames.
4. The script will rename all files in the folder.

Author: Usman Zahid
Project: Bulk File Renamer
"""

import os
from tkinter import filedialog
import glob

def select_folder():
    selected_folder = filedialog.askdirectory(title="Select Folder")
    if not selected_folder:
        raise ValueError("No folder selected!")

    return selected_folder

def rename_files(selected_folder, files_name = ""):
    files = [
    file for file in sorted(glob.glob(os.path.join(selected_folder, "*")))
    if os.path.isfile(file) ]

    for i, src_path in enumerate(files, start = 1):
        name, extension = os.path.splitext(os.path.basename(src_path))

        dst_name = os.path.join(selected_folder,f"{files_name}{(i):03}{extension}")
        
        if os.path.exists(dst_name):
            print(f"\nSkipping {os.path.basename(dst_name)}; (Alrady exists)")
            continue

        try:
            os.rename(src_path,dst_name)
            print(f"\rRenamed {i:3}/{len(files)}", end="")
        
        except Exception as error:
            print(f"\nError renaming {os.path.basename(src_path)}: {error}")

    print("\nRenaming completed.")

def main():
    try:
        folder = select_folder()

        print(folder)

        files_name = input("Enter Files Name: ")
        rename_files(folder,files_name)

    except Exception as error:
        print(error)

if __name__ == "__main__":
    main()