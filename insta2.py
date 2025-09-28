from flask import Flask, request, jsonify
import requests
import os

app = Flask(__name__)

# config
PAGE_ACCESS_TOKEN = os.environ.get("FB_PAGE_TOKEN")   # from Meta app
IG_USER_ID = os.environ.get("IG_USER_ID")            # your IG business user id

def send_ig_message(recipient_ig_user_id, message_text):
    # Use Graph API to send message. Endpoint & params depend on your app version.
    url = f"https://graph.facebook.com/v17.0/{IG_USER_ID}/messages"
    payload = {
        "recipient": {"id": recipient_ig_user_id},
        "message": {"text": message_text},
        "access_token": PAGE_ACCESS_TOKEN
    }
    r = requests.post(url, json=payload)
    return r.status_code, r.text

@app.route("/webhook", methods=["GET","POST"])
def webhook():
    if request.method == "GET":
        # webhook verification handshake
        mode = request.args.get("hub.mode")
        token = request.args.get("hub.verify_token")
        challenge = request.args.get("hub.challenge")
        if mode == "subscribe" and token == os.environ.get("VERIFY_TOKEN"):
            return challenge, 200
        return "Verification failed", 403

    data = request.json
    # parse incoming message (structure per Meta docs)
    # keep this simple: find sender id and text
    try:
        entry = data["entry"][0]
        messaging = entry.get("messaging", []) or entry.get("changes", [])
        # parsing differs; check the exact payload type in docs & logs
        # here we assume we found sender_id and message_text
        sender_id = ...  # extract from payload
        incoming_text = ... # extract

        # generate reply using Gemini
        prompt = f"User said: {incoming_text}\nReply in friendly Hindi (Hinglish), short, helpful."
        reply_text = generate_reply(prompt)

        send_ig_message(sender_id, reply_text)
    except Exception as e:
        print("Error parsing webhook:", e)
    return "ok", 200

if __name__ == "__main__":
    app.run(port=5000)
