# main.py

import requests
from config import HUGGINGFACE_API_KEY

# =========================
# API SETUP
# =========================

API_URL = (
    "https://api-inference.huggingface.co/models/"
    "mrm8488/bert-tiny-finetuned-sms-spam-detection"
)

headers = {
    "Authorization": f"Bearer {HUGGINGFACE_API_KEY}"
}

# =========================
# CLASSIFIER
# =========================

def Check_Message(Message):

    payload = {
        "inputs": Message
    }

    response = requests.post(
        API_URL,
        headers=headers,
        json=payload
    )

    return response.json()

# =========================
# MAIN PROGRAM
# =========================

def Main():

    print("🛡️ AI Spam Detector")

    Message = input("\nEnter Message: ")

    Result = Check_Message(Message)

    try:

        Label = Result[0][0]["label"]
        Score = Result[0][0]["score"]

        print("\n=== RESULT ===")

        if "spam" in Label.lower():

            print("🚨 Classification: SPAM")

        else:

            print("✅ Classification: SAFE")

        print(f"Confidence: {round(Score * 100, 2)}%")

    except:

        print("❌ Could not classify message.")
        print(Result)

if __name__ == "__main__":

    Main()