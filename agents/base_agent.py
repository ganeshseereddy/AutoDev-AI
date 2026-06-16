
class BaseAgent:
    def __init__(self, llm):
        self.llm = llm

    def execute(self, task, context=None):
        raise NotImplementedError("Subclasses must implement this method")
