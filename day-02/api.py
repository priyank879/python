import requests
api_url = "https://coinmarketcap.com/api"
response = requests.get(url = api_url)
print (response.json())