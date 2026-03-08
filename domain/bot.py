from domain.persona import Persona

class Bot(Persona):
    def __init__(self, name: str):
        super().__init__(name)