from domain.input_message import InputMessage

class ChatService:

    def __init__(self, user, bot, engine, chat_history):
        self.user = user
        self.bot = bot
        self.engine = engine
        self.chat_history = chat_history

    def send_message(self, content: str):
        user_message = InputMessage(content, self.user)
        self.chat_history.add_message(user_message)

        response = self.engine.generate_response(user_message)

        self.chat_history.add_message(response)

        return response