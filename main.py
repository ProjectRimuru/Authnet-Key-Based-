import requests
import json

# Replace these with your Authorize.Net API credentials
MERCHANT_LOGIN_ID = "3Ca5hYQ6h"
MERCHANT_TRANSACTION_KEY = "8bt8Kr5gPZ3ZE23C"

# Authorize.Net API endpoint for sandbox/testing
URL = "https://api.authorize.net/xml/v1/request.api"



def check_credit_card(credit_card_number, expiration_date, card_code, amount):
    # Construct the API request payload
    payload = {
        "createTransactionRequest": {
            "merchantAuthentication": {
                "name": MERCHANT_LOGIN_ID,
                "transactionKey": MERCHANT_TRANSACTION_KEY,
            },
            "transactionRequest": {
                "transactionType": "authOnlyTransaction",  # Authorize only
                "amount": str(amount),
                "payment": {
                    "creditCard": {
                        "cardNumber": credit_card_number,
                        "expirationDate": expiration_date,  # Format: YYYY-MM
                        "cardCode": card_code,
                    }
                },
            },
        }
    }

    # Send the request to Authorize.Net
    headers = {"Content-Type": "application/json"}
    response = requests.post(URL, headers=headers, json=payload)
    print(response.text)

    # Parse the response
    if response.status_code == 200:
        # Handle BOM by decoding the text
        response_text = response.content.decode('utf-8-sig')
        try:
            response_data = json.loads(response_text)
            print(json.dumps(response_data, indent=4))
            if response_data.get("transactionResponse", {}).get("responseCode") == "1":
                print("Transaction Approved!")
            else:
                print("Transaction Declined or Error")
        except json.JSONDecodeError as e:
            print(f"JSON Decode Error: {e}")
            print(f"Response Text: {response_text}")
    else:
        print(f"HTTP Error: {response.status_code}")
        print(response.text)

# Example usage
check_credit_card(
    credit_card_number="444444444444444444",  # Example card number
    expiration_date="2030-04",
    card_code="000",
    amount=0.01
)
