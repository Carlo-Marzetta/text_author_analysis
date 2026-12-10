from Input.file_reader import FileReader
from pathlib import Path
import json

class DataObject:
    title = "config_000"
    description = ""
    inputs = []
    decomposed = []
    evaluated = []

    def __init__(self, title=FileReader.getNextConfigFileName(), description=""):
       self.title = title
       self.description = description

    def setTitle(self, title):
        FileReader.setConfigFileName(self.title, FileReader.getConfigDirectory() + "/" + title + ".json")
        self.title = title

    def getTitle(self):
        return self.title

    def setDescription(self, description):
        self.description = description

    def getDescription(self):
        return self.description

    def setInputs(self, inputs):
        self.inputs = inputs

    def getInputs(self):
        return self.inputs

    def setDecomposed(self, decomposed):
        self.decomposed = decomposed

    def getDecomposed(self):
        return self.decomposed

    def setEvaluated(self, evaluated):
        self.evaluated = evaluated

    def getEvaluated(self):
        return self.evaluated

    def toJson(self):
        return json.dumps({
            "title": self.title,
            "description": self.description,
            "inputs": self.inputs,
            "decomposed": self.decomposed,
            "evaluated": self.evaluated
        }, indent = 4, sort_keys = False)

    # loads a DataObject from a JSON file using the config name
    def parse(title=None):
        instance = DataObject(title = title)

        path = Path(FileReader.getConfigDirectory() + "/" + title + ".json")

        if path.is_file():
            with open(file=path, mode="r") as f:
                data = f.read()
                data_dict = json.loads(data)
                instance.setDescription(data_dict.get("description", ""))
                instance.setInputs(data_dict.get("inputs", []))
                instance.setDecomposed(data_dict.get("decomposed", []))
                instance.setEvaluated(data_dict.get("evaluated", []))

        return instance