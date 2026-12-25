from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse

app = Flask(__name__)

@app.route("/whatsapp", methods=["POST"])
def whatsapp_reply():
    msg = request.form.get("Body", "").lower()
    resp = MessagingResponse()
    msg_resp = resp.message()

    if "sph" in msg or "cylinder" in msg:
        msg_resp.body("आपका प्रिस्क्रिप्शन मिल गया है। इसका स्टैंडर्ड चार्ज ₹300 होगा।")
    else:
        msg_resp.body("कृपया अपना प्रिस्क्रिप्शन (SPH/CYL/AXIS) भेजें।")

    return str(resp)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
