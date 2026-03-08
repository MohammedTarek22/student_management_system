from engines.bot_engine import BotEngine
from domain.response import Response

class IntelligentBotEngine(BotEngine):

    def generate_response(self, message):
        # Later integrate LLM here
        return Response("AI-powered response will be here.", message.sender)