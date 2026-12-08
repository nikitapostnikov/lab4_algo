class AlgorythmicError(Exception):
    pass

class RecursiveInputError(AlgorythmicError):
    def __init__(self, message):
        self.message=message
        super().__init__("Wrong input for recursive function: "+message)


class StackSyntaxError(AlgorythmicError):
    def __init__(self, message):
        self.message=message
        super().__init__("Stack organisation error: "+message)


class GenerationError(AlgorythmicError):
    def __init__(self,message):
        self.message=message
        super().__init__("Generator error: "+message)
