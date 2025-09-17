import requests

url = "https://api.coingecko.com/api/v3/coins/markets"
params = {
    "vs_currency": "inr",     
    "order": "market_cap_desc",
    "per_page": 100,          
    "page": 1
}

response = requests.get(url, params=params)
data = response.json()


ascending_data = sorted(data, key=lambda x: x["current_price"])

print("Ascending Order")
for coin in ascending_data:
    print(coin["id"], "-", coin["symbol"], "-", coin["current_price"], "INR")


descending_data = sorted(data, key=lambda x: x["current_price"], reverse=True)

print("Descending Order")
for coin in descending_data:
    print(coin["id"], "-", coin["symbol"], "-", coin["current_price"], "INR")
