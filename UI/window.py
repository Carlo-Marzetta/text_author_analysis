import os
from pathlib import Path
import tkinter as tk
from tkinter import ttk
from tkinter import filedialog
from Input.console import Console
from Input.file_reader import FileReader
from Input.user_inputs import UserInputs  
from UI.input_tab import *
from UI.config_tab import *


class Window:
    instance = None
    window = None
    config = None
    tabs = None

    def __new__(cls):
        if not cls.instance:
            cls.instance = super().__new__(cls)
            cls.instance.init()
        return cls.instance

    def init(self):
        self.instance.window = tk.Tk()
        self.instance.window.title("Text analysis")
        self.instance.window.geometry("1200x720")
        tabs = self.initTabs(self.instance.window)
        tabs.pack(expand=1, fill="both")

        
        self.instance.window.mainloop()

    #create tabs for workflow
    def initTabs(self, parent):
        ttk.Style().configure('Custom.TNotebook.Tab', padding=[30,4], width=100)
        tabControl = ttk.Notebook(parent, style = "Custom.TNotebook")

        tab0 = self.instance.initConfigTab(tabControl)
        tab1 = self.instance.initInputTab(tabControl)
        tab2 = self.instance.initOptionsTab(tabControl)
        tab3 = self.instance.initVisualizationTab(tabControl)
        tab4 = self.instance.getConsoleTab(tabControl)

        tabControl.add(tab0, text='Config')
        tabControl.add(tab1, text='Input')
        tabControl.add(tab2, text='Options')    
        tabControl.add(tab3, text='Visualization')
        tabControl.add(tab4, text='Console')

        return tabControl

    def initConfigHeader(self, parent):
        frame = tk.Frame(parent, bg="#BABABA")
        config = addConfigSelector(frame)
        ttk.Button(
            config,
            text="Save",
            command=saveCurrentConfigAndRefresh,
        ).grid(row=0, column=1, padx=5, pady=5)
        config.pack(side="top", fill="x")
        frame.pack(side="top", fill="x")

        return frame

    def initConfigTab(self, parent):
        frame, content = self.instance.getBaseLayout(parent)
        tk.Label(content, text="Text Author Analysis Tool", font=("Helvetica", 16)).grid(row=0, column=1, pady=10)
        tk.Label(content, text="Load an existing config").grid(row=1, column=1, pady=10)
        addConfigSelector(
            parent=content,
            add_empty_option=True,
            styling={ "row": 2, "column": 1, "pady": 10 }
        ).grid(row=2, column=1, pady=10)

        addConfigTab(content)

        def nextInputTab():
            saveCurrentConfigAndRefresh()
            parent.select(1)

        next = tk.Button(
            content, 
            text="Next", 
            command=nextInputTab
        ).grid(row=10, column=3, pady=10)

        return frame

    #input tab handles file input and initial changes to the text
    def initInputTab(self, parent):
        frame, content = self.instance.getBaseLayout(parent)
        self.initConfigHeader(content).grid(row=0, column=1, pady=10)

        tk.Label(content, text="Select Files:").grid(row=1, column=1, pady=10)
        tk.Entry(content, textvariable=UserInputs().originFile, width=50).grid(row=2, column=1)
        tk.Button(
            content, 
            text="Browse", 
            command=UserInputs().browseOriginFile
        ).grid(row=2, column=2, padx=5)
        tk.Label(content, textvariable=UserInputs().originFile).grid(row=3, column=1, pady=10)

        schedule_preview_refresh = addPreviews(content)
        addReplacementField(content, on_change=schedule_preview_refresh)
        addSeparatorField(content, on_change=schedule_preview_refresh)

        tk.Button(
            content, 
            text="Next", 
            command=lambda: parent.select(2)
        ).grid(row=7, column=2, sticky="e", pady=(12, 0))

        return frame

    #options tab handles analysis options and parameters
    def initOptionsTab(self, parent):
        frame, content = self.instance.getBaseLayout(parent)
        self.initConfigHeader(content).grid(row=0, column=1, pady=10)


        return frame

    #visualization tab handles the display of results in multiple ways
    def initVisualizationTab(self, parent):
        frame, content = self.instance.getBaseLayout(parent)
        self.initConfigHeader(content).grid(row=0, column=1, pady=10)

        return frame

    def getConsoleTab(self, parent):
        self.console = Console(parent)
        return self.console.frame

    def getBaseLayout(self, parent):
        frame = tk.Frame(parent, bg="#BABABA")
        frame.columnconfigure(0, weight=1)
        frame.columnconfigure(1, weight=5)
        frame.columnconfigure(2, weight=1)
        content = tk.Frame(frame, bg="#FAFAFA", padx=20, pady=20, )
        content.grid(row=0, column=1, sticky="ns", rowspan=3, ipady=1000)

        return frame, content

    def getWindow(self):
        return Window().window
    
    def getTabs(self):
        return Window().tabs