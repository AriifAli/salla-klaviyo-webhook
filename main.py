from flask import Flask, request
import requests
import os

app = Flask(__name__)

KLAVIYO_API_KEY = os.getenv("KLAVIYO_API_KEY")

@app.route("/salla-webhook", methods=["POST"])
def salla_webhook():
    data = request.json

    email = data.get("data", {}).get("email")
    first_name = data.get("data", {}).get("first_name")
    phone = data.get("data", {}).get("mobile")

    if email:
        url = "https://a.klaviyo.com/api/profiles/"
        headers = {
            "Authorization": f"Klaviyo-API-Key {KLAVIYO_API_KEY}",
            "Content-Type": "application/json"
        }
        payload = {
            "data": {
                "type": "profile",
                "attributes": {
                    "email": email,
                    "first_name": first_name,
                    "phone_number": phone,
                    "consent": ["email"]
                }
            }
        }
        requests.post(url, json=payload, headers=headers)

    return {"status": "success"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
