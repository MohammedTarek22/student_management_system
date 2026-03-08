from abc import ABC
from datetime import datetime
from domain.persona import Persona

class Message(ABC):
    def __init__(self, content: str, sender: Persona):
        self.content = content
        self.sender = sender
        self.timestamp = datetime.now()