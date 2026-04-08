import os
import requests
from dotenv import load_dotenv

load_dotenv()

class Notifier:
    def __init__(self):
        self.bot_token = os.getenv("TELEGRAM_BOT_TOKEN")
        self.chat_id = os.getenv("TELEGRAM_CHAT_ID")
        self.base_url = f"https://api.telegram.org/bot{self.bot_token}"

    def send_message(self, text):
        url = f"{self.base_url}/sendMessage"
        params = {
            "chat_id": self.chat_id,
            "text": text
        }
        response = requests.post(url, params=params)
        return response.json()

    def send_video(self, video_path, caption=""):
        url = f"{self.base_url}/sendVideo"
        with open(video_path, 'rb') as video_file:
            files = {'video': video_file}
            data = {
                'chat_id': self.chat_id,
                'caption': caption,
                'reply_markup': {
                    'inline_keyboard': [[
                        {'text': '✅ Approve & Publish', 'callback_data': 'approve'},
                        {'text': '❌ Reject', 'callback_data': 'reject'}
                    ]]
                }
            }
            # Note: Inline keyboard requires the bot to be running a listener to process callback_data.
            # For simplicity in this script, we will just send the video and wait for 'Approve' manually.
            response = requests.post(url, files=files, data={'chat_id': self.chat_id, 'caption': caption})
            return response.json()

if __name__ == "__main__":
    print("Notifier logic implemented.")
