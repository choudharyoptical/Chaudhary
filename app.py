from twilio.twiml.messaging_response import MessagingResponse

app = Flask(__name__)

@app.route("/whatsapp", methods=["POST"])
def whatsapp_reply():
    msg = request.form.get("Body", "").lower()
    resp = MessagingResponse()
    msg_resp = resp.message()

    if "sph" in msg or "cylinder" in msg:—
