from abc import ABC, abstractmethod
from domain.input_message import InputMessage
from domain.response import Response

class BotEngine(ABC):

    @abstractmethod
    def generate_response(self, message: InputMessage) -> Response:
        pass