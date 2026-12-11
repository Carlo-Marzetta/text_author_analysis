import tkinter as tk
from data_object import DataObject

class UserInputs:
    instance = None

    config_name = None
    description = None
    originFile = None
    replacements = None
    splitDelimiter = None
    analysisOptions = None



    def __new__(cls, *args, **kwargs):
        if not cls.instance:
            cls.instance = super().__new__(cls)
            cls.instance.preInit()
        return cls.instance

    def preInit(self):
        self.originFile = tk.StringVar()   #make bindable to UI field
        self.replacements = []

    def applyDataObject(self, data_object: DataObject):
        self.config_name.set(data_object.getTitle())
        self.description.set(data_object.getDescription())
