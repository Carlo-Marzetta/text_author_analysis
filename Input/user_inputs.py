import tkinter as tk
from pathlib import Path

from data_object import DataObject
from Input.file_reader import FileReader

class UserInputs:
    instance = None

    config_name = None
    description = None
    originFile = None
    inputs = None
    replacements = None
    separators = None
    splitDelimiter = None
    analysisOptions = None



    def __new__(cls, *args, **kwargs):
        if not cls.instance:
            cls.instance = super().__new__(cls)
            cls.instance.preInit()
        return cls.instance

    def preInit(self):
        self.config_name = tk.StringVar()
        self.description = tk.StringVar()
        self.originFile = tk.StringVar()   #make bindable to UI field
        self.inputs = []
        self.replacements = []
        self.separators = []
        self.update_replacements_ui = None
        self.update_separators_ui = None

    def browseOriginFile(self):
        files = FileReader.browseFile()
        if not files:
            return

        self.inputs = [Path(file_path).read_text(encoding="utf-8") for file_path in files]
        self.originFile.set(", ".join([Path(file_path).name for file_path in files]))


    def applyDataObject(self, data_object: DataObject):
        self.config_name.set(data_object.getTitle())
        self.description.set(data_object.getDescription())
        self.inputs = []
        self.originFile.set(data_object.getInputs())
        self.replacements = [
            (tk.StringVar(value=source), tk.StringVar(value=replacement))
            for source, replacement in data_object.getReplacements()
        ]
        self.separators = [
            tk.StringVar(value=separator)
            for separator in data_object.getSeparators()
        ]
        if self.update_replacements_ui is not None:
            self.update_replacements_ui()
        if self.update_separators_ui is not None:
            self.update_separators_ui()
