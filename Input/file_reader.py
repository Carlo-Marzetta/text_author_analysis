import os
import tkinter as tk
from pathlib import Path
from tkinter import filedialog
from Input.user_inputs import UserInputs

class FileReader:

    origin = None
    instance = None

    def __init__(self):
        pass

    def getFileReaderWidget():
        pass

    def browseFile(self):
        path = filedialog.askopenfilename(
            title="Select a file",
            filetypes=[
                ("All files", "*.*"),
            ],
        )
        if path:
            UserInputs().originFile.set(path)

    def getConfigDirectory():
        current_directory = os.path.dirname(os.path.abspath(__file__))
        config_directory = os.path.join(current_directory, "..", "_configs")
        os.makedirs(config_directory, exist_ok=True)
        return config_directory

    def getConfigFiles(add_empty_option=False):
        config_files = sorted(
            path.name for path in Path(FileReader.getConfigDirectory()).resolve().iterdir() 
                if path.is_file()
        )
        if add_empty_option:
            config_files.insert(0, "New Config")

        return config_files

    def getConfigFileNames(add_empty_option=False):
        return [Path(file).stem for file in FileReader.getConfigFiles(add_empty_option=add_empty_option)]

    def getNextConfigFileName():
        fileNum = int(
            sorted(
                path.name for path in Path(FileReader.getConfigDirectory()).resolve().iterdir() 
                    if path.is_file() and path.name.startswith("config_") and path.name.endswith(".json")
            )[-1][7:-5]
        ) + 1

        return f"config_{fileNum}.json"

    def setConfigFileName(old_name, new_name):
        old_path = os.path.join(FileReader.getConfigDirectory(), old_name)
        new_path = os.path.join(FileReader.getConfigDirectory(), new_name)
        os.rename(old_path, new_path)