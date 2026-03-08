from abc import ABC

class Persona(ABC):
    def __init__(self, name: str):
        self.name = name