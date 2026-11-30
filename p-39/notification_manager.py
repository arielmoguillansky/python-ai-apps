import os
from dotenv import load_dotenv
import requests

load_dotenv()

class NotificationManager:

    def __init__(self):
        self.telegram_url = os.getenv("TELEGRAM_URL")
        self.telegram_bot_token = os.getenv("T_BOT_TOKEN")
        self.chat_id = os.getenv("T_CHAT_ID")

    def send_msg(self, message_body):
        message = requests.post(url=f'{self.telegram_url}/bot{self.telegram_bot_token}/sendMessage', json={"chat_id": self.chat_id, "text": message_body})
        print(message.json())
