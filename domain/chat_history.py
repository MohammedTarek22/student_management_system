class ChatHistory:
    def __init__(self):
        self._messages = []

    def add_message(self, message):
        self._messages.append(message)

    def get_all(self):
        return self._messages

    def clear(self):
        self._messages.clear()