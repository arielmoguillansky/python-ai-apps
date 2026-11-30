import os
from dotenv import load_dotenv
import requests
import smtplib

load_dotenv()

class NotificationManager:

    def __init__(self):
        self.telegram_url = os.getenv("TELEGRAM_URL")
        self.telegram_bot_token = os.getenv("T_BOT_TOKEN")
        self.chat_id = os.getenv("T_CHAT_ID")
        self.email = os.getenv("EMAIL_USER")
        self.email_password = os.getenv("EMAIL_PASSWORD")
        self.smtp_server = os.getenv("SMTP_SERVER")

    def send_msg(self, message_body):
        message = requests.post(url=f'{self.telegram_url}/bot{self.telegram_bot_token}/sendMessage', json={"chat_id": self.chat_id, "text": message_body})
        print(message.json())

    def send_emails(self, email_list, email_body):
        with smtplib.SMTP_SSL(self.smtp_server, port=465) as connection:
            connection.login(self.email, self.email_password)
            for email in email_list:
                connection.sendmail(
                    from_addr=self.email,
                    to_addrs=email,
                    msg=f"Subject:New Low Price Flight!\n\n{email_body}".encode('utf-8')
                )
