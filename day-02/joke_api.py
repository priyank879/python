import requests
api_url = "https://official-joke-api.appspot.com/random_joke"
response = requests.get(url = api_url)
for key, value in response.json().items():
  print(key,value)