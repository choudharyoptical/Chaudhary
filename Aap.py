from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse

app = Flask(__name__)

@app.route("/whatsapp", methods=["POST"])
def whatsapp_reply():
    msg = request.form.get("Body", "").lower()
    resp = MessagingResponse()
    msg_resp = resp.message()

    # यहाँ प्रिस्क्रिप्शन कीवर्ड्स के हिसाब से जवाब तैयार करें
    if "sph" in msg or "cylinder" in msg:
        msg_resp.body(
            "आपका प्रिस्क्रिप्शन मिल गया है! चश्मे का कुल रेट ₹300 होगा।"
        )
    else:
        msg_resp.body(
            "कृपया अपना प्रिस्क्रिप्शन (जैसे -1 SPH, -1 CYL) भेजें।"
        )

    return str(resp)

if __name__ == "__main__":
    app.run(port=5000)
