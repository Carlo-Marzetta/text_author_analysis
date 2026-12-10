from data_object import DataObject
from Input.file_reader import FileReader

class DataManager:
    instance = None
    current_data_object = None

    def __new__(cls, *args, **kwargs):
        if not cls.instance:
            cls.instance = super().__new__(cls)
        return cls.instance

    def loadConfig(config_name):
        DataManager().loadConfig(config_name=config_name)

    def loadConfig(self, config_name):
        data_object = DataObject.parse(config_name)
        self.setCurrentDataObject(data_object)

        #todo update all UserInput fields to loaded config

    def getCurrentDataObject():
        return DataManager().current_data_object or DataObject()

    def setCurrentDataObject(self, data_object):
        self.current_data_object = data_object

