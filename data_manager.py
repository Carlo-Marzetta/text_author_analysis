from data_object import DataObject
from Input.file_reader import FileReader
from Input.user_inputs import UserInputs


class DataManager:
    instance = None
    current_data_object = None

    def __new__(cls, *args, **kwargs):
        if not cls.instance:
            cls.instance = super().__new__(cls)
        return cls.instance

    def loadConfig(self, config_name):
        print("loading config " + config_name)
        data_object = DataObject.parse(config_name)
        self.setCurrentDataObject(data_object)
        UserInputs().applyDataObject(data_object=data_object)


    @staticmethod
    def saveConfig(config_name: str):
        if config_name==FileReader.empty_config_name or not config_name or not config_name.strip():
            config_name = FileReader.getNextConfigFileName()
            UserInputs().config_name.set(config_name)

        user_inputs = UserInputs()
        obj: DataObject = DataManager.getCurrentDataObject()
        obj.setTitle(config_name)
        obj.setDescription(user_inputs.description.get())
        obj.setInputs(user_inputs.originFile.get())
        obj.setReplacements([
            [source.get(), replacement.get()]
            for source, replacement in user_inputs.replacements
        ])
        obj.setSeparators([
            separator.get()
            for separator in user_inputs.separators
        ])

        return FileReader.saveConfigFile(config_name=config_name, content=obj.toString())

    @staticmethod
    def saveCurrentConfig():
        user_inputs = UserInputs()
        config_name = (
            user_inputs.config_name.get().strip()
            or DataManager.getCurrentDataObject().getTitle()
        )
        return DataManager.saveConfig(config_name)

    def getCurrentDataObject() -> DataObject:
        manager = DataManager()
        if manager.current_data_object is None:
            manager.current_data_object = DataObject()
        return manager.current_data_object

    def setCurrentDataObject(self, data_object):
        self.current_data_object = data_object