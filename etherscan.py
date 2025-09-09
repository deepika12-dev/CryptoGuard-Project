import requests

API_KEY = "GG63BME3SBZF5118KDPYGRGD3JZQFPXZE6"

def fetch_wallet_transactions(wallet_address):
    url = f"https://api.etherscan.io/api?module=account&action=txlist&address={wallet_address}&startblock=0&endblock=99999999&sort=asc&apikey={API_KEY}"
    
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        if data["status"] == "1":
            return data["result"]
        else:
            raise Exception("No transactions found or invalid address.")
    else:
        raise Exception("API request failed.")
