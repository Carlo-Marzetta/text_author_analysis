
from tkinter import ttk

from Input.user_inputs import UserInputs

from data_manager import DataManager
from data_object import DataObject
from Input.file_reader import FileReader
import tkinter as tk

_config_selectors = []


def refreshConfigSelectors():
    active_name = UserInputs().config_name.get()
    for config_file, add_empty_option in _config_selectors:
        if not config_file.winfo_exists():
            continue

        values = FileReader.getConfigFileNames(add_empty_option=add_empty_option)
        config_file.configure(values=values)
        if active_name in values:
            config_file.current(values.index(active_name))


def saveCurrentConfigAndRefresh():
    saved = DataManager.saveCurrentConfig()
    if saved:
        refreshConfigSelectors()
    return saved


def addConfigTab(parent):
    tk.Label(parent, text="Config Editor", font=("Helvetica", 14)).grid(row=3, column=0, pady=10)

    tk.Label(parent, text="Title:").grid(row=4, column=0, sticky="w")
    title_entry = tk.Entry(parent, textvariable=UserInputs().config_name, width=50)
    title_entry.grid(row=4, column=1, sticky="ew")

    tk.Label(parent, text="Description:").grid(row=5, column=0, sticky="nw")
    description_entry = tk.Text(parent, width=50, height=6, wrap="word")
    description_entry.insert("1.0", UserInputs().description)

    def updateVar(event):
        UserInputs().description.set(description_entry.get("1.0", "end-1c"))
        description_entry.edit_modified(False)

    def updateUI(*args):
        if description_entry.get("1.0", "end-1c") != UserInputs().description.get():
            description_entry.delete("1.0", "end-1c")
            description_entry.insert("1.0", UserInputs().description.get())

    UserInputs().description.trace_add("write", updateUI)
    description_entry.bind(
        '<<Modified>>', 
        updateVar
    )

    description_entry.grid(row=5, column=1, sticky="ew")


def addConfigSelector(
    parent, 
    add_empty_option: bool = False, 
    styling={"row": 0, "column": 0, "padx": 5, "pady": 5}
    ):
    config = tk.Frame(parent)

    config_file = ttk.Combobox(
        config,
        values=FileReader.getConfigFileNames(add_empty_option=add_empty_option),
        textvariable=UserInputs().config_name,
        state="readonly",
        width=40,
    )
    _config_selectors.append((config_file, add_empty_option))

    if add_empty_option:
        config_file.current(0)

    config_file.grid(**styling)
    config_file.bind("<<ComboboxSelected>>", lambda event: DataManager().loadConfig(config_name=config_file.get()))

    return config;