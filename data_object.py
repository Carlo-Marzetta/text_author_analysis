from Input.file_reader import FileReader
from pathlib import Path
import json


#todo: sanitize inputs in set functions

class DataObject:
    title = "config_000"
    description = ""
    inputs = []
    replacements = []
    separators = []
    dismantled = []
    evaluated = []

    def __init__(self, title=FileReader.getNextConfigFileName(), description=""):
       self.title = title
       self.description = description
       self.inputs = []
       self.replacements = []
       self.separators = []
       self.dismantled = []
       self.evaluated = []

    def setTitle(self, title):
        self.title = title

    def getTitle(self):
        return self.title

    def setDescription(self, description):
        self.description = description

    def getDescription(self):
        return self.description

    def getReplacements(self):
        return self.replacements

    def setReplacements(self, replacements):
        self.replacements = replacements

    def getSeparators(self):
        return self.separators

    def setSeparators(self, separators):
        self.separators = separators

    def setInputs(self, inputs):
        self.inputs = inputs

    def getInputs(self):
        return self.inputs

    def setDismantled(self, dismantled):
        self.dismantled = dismantled

    def getDismantled(self):
        return self.dismantled

    def setEvaluated(self, evaluated):
        self.evaluated = evaluated

    def getEvaluated(self):
        return self.evaluated

    def toString(self):
        return json.dumps({
            "title": self.title,
            "description": self.description,
            "inputs": self.inputs,
            "replacements": self.replacements,
            "separators": self.separators,
            "dismantled": self.dismantled,
            "evaluated": self.evaluated
        }, indent = 4, sort_keys = False)

    # loads a DataObject from a JSON file using the config name
    def parse(title=None):
        instance = DataObject(title = title)

        path = Path(FileReader.getConfigDirectory() + "/" + title + ".json")################################

        if path.is_file():
            with open(file=path, mode="r") as f:
                data = f.read()
                data_dict = json.loads(data)
                instance.setDescription(data_dict.get("description", ""))
                instance.setInputs(data_dict.get("inputs", []))
                instance.setReplacements(data_dict.get("replacements", []))
                instance.setSeparators(data_dict.get("separators", []))
                instance.setDismantled(data_dict.get("dismantled", []))
                instance.setEvaluated(data_dict.get("evaluated", []))

        return instance