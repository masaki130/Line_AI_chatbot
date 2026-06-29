import os
from dotenv import load_dotenv
from linebot import LineBotApi
from linebot.models import TextSendMessage

# .envを読み込む
load_dotenv()

# LINE API初期化
line_bot_api = LineBotApi(
    os.getenv(
        "LINE_CHANNEL_ACCESS_TOKEN"
    )
)

def send_reply(reply_token, text):
    line_bot_api.reply_message(
        reply_token,
        TextSendMessage(
            text=text
        )
    )