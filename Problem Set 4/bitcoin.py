import json
import requests
import sys

# API Key: 64e31a6ab7ed93f852a09356f4c35100d5bef1a159275f3cef894f8e7c3d58e3
# https://rest.coincap.io/v3/assets/bitcoin?apiKey=64e31a6ab7ed93f852a09356f4c35100d5bef1a159275f3cef894f8e7c3d58e3

def main():
    if len(sys.argv) < 2:
        sys.exit("Missing command-line argument")
    
    try:
        bitcoins = float(sys.argv[1])

    except ValueError:
        sys.exit("Command-line argument is not a number")
        
    try:    
        response = requests.get("https://rest.coincap.io/v3/assets/bitcoin?apiKey=64e31a6ab7ed93f852a09356f4c35100d5bef1a159275f3cef894f8e7c3d58e3")
        response.raise_for_status()

    except requests.RequestException:
        sys.exit("Error: Problems with the connection")

    # print(json.dumps(response.json(), indent = 2))
    
    response_json = response.json()
    usd = float(response_json["data"]["priceUsd"]) * bitcoins

    print(f"${usd:,.4f}")


main()
