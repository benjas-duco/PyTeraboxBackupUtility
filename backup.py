import os
import json as js
from pathlib import Path
from datetime import datetime
import hashlib

files = []

def error(msg):
    print("[ERROR]",msg)

def load_json():
    with open("backup_info.json","r",encoding="utf-8") as file:
        return js.load(file)

def calculate_hash(f_path):
    sha256 = hashlib.sha256()

    with open(f_path,"rb") as file:
        while chunk := file.read(1024*1024):
            sha256.update(chunk)

    return sha256.hexdigest()

def scan_file(f_path):
    file = Path(f_path)

    if not file.is_file():
        error(f"{f_path} is not a file")

    file_data = {
        "name":file.name,
        "path":str(file),
        "size":file.stat().st_size,
        "modified":datetime.fromtimestamp(file.stat().st_mtime),
        "hash":calculate_hash(file)
    }

    files.append(file_data)

    print(f"- {file_data["name"]}")

def scan_folder(f_path):
    folder = Path(f_path)

    if not folder.exists():
        error(f"folder {f_path} doesn´t exists")
        return

    if not folder.is_dir():
        error(f"{f_path} is not a directory")

    print(f"{f_path}:")

    for file in folder.glob("*"):
        if file.is_file():
            scan_file(file)
        else:
            scan_folder(file)
        

if __name__ == "__main__":
    data = load_json()

    print("scanning folders and files...")
    for folder in data["folders"]:
        scan_folder(folder)

    for file in data["files"]:
        scan_file(file)