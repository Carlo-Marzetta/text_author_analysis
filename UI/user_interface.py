from UI.window import Window


class UserInterface:
    instance = None
    window = None
    current_data_object = None

    def __new__(cls, *args, **kwargs):
        if not cls.instance:
            cls.instance = super().__new__(cls)
        return cls.instance


    def createWindow(self):
        self.window = Window()


    def getInputData(self):
        pass

    def getOptionsData(self):
        pass

    def getVisualizationData(self):
        pass
