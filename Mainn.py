import json
import requests
city_name = input('Enter city city: ')
api_key = '41a6566ca6918590309e0dd713aff76b'
api_url = f'https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={api_key}&units=metric'
response = requests.get(api_url)
var=response.json()
print(var)

# print(response)
