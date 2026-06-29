from flask import Flask, request
from dotenv import load_dotenv
from line_client import send_reply

# .env読み込み
load_dotenv()
app = Flask(__name__)

@app.route("/callback", methods=["POST"])
def callback():
    data = request.json
    print(data)

    # イベントがない場合
    if not data["events"]:
        return "OK"
    
    for event in data["events"]:
        # メッセージ以外は無視
        if event["type"] != "message":
            continue

        reply_token = event["replyToken"]
        message = event["message"]["text"]

        print(
            "受信:",
            message
        )
        reply = """
ご利用ありがとうございます😊

このAIチャットは
プレミアムプラン限定です。
"""
        send_reply(
            reply_token,
            reply
        )
    return "OK"

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000
    )