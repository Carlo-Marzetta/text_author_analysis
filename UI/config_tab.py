
from tkinter import ttk

from Input.user_inputs import UserInputs

from data_manager import DataManager
from data_object import DataObject
from Input.file_reader import FileReader
import tkinter as tk

def addConfigTab(parent):
    tk.Label(parent, text="Config Editor", font=("Helvetica", 14)).grid(row=3, column=0, pady=10)

    tk.Label(parent, text="Title:").grid(row=4, column=0, sticky="w")
    title_entry = tk.Entry(parent, textvariable=tk.StringVar(value=DataManager.getCurrentDataObject().title), width=50)
    title_entry.grid(row=4, column=1, sticky="ew")

    tk.Label(parent, text="Description:").grid(row=5, column=0, sticky="nw")
    description_entry = tk.Text(parent, width=50, height=6, wrap="word")
    description_entry.insert("1.0", DataManager.getCurrentDataObject().description)
    description_entry.grid(row=5, column=1, sticky="ew")


def addConfigSelector(parent):
    config = tk.Frame(parent)

    config_file = ttk.Combobox(
        config,
        values=FileReader.getConfigFileNames(),
        state="readonly",
        width=40,
    )
    config_file.bind("<<ComboboxSelected>>", lambda event: DataManager().loadConfig(config_name=config_file.get()))
    config_file.grid(row=0, column=0, padx=5, pady=5)

    return config;