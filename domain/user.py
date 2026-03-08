from domain.persona import Persona

class User(Persona):
    def __init__(self, name: str):
        super().__init__(name)