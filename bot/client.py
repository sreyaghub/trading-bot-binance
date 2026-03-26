from binance.client import Client
import os

def get_client():

    api_key = os.environ.get("API_KEY")
    api_secret = os.environ.get("API_SECRET")

    print("DEBUG KEY:", api_key)

    if not api_key or not api_secret:
        raise Exception("API keys not found")

    client = Client(api_key, api_secret)
    client.API_URL = "https://testnet.binance.vision/api"

    return client