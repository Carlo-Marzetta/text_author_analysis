import tkinter as tk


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
            cls.instance.originFile = tk.StringVar()   #make bindable to UI field
            cls.instance.replacements = []
        return cls.instance

    