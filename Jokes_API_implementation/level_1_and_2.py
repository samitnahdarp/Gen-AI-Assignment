# Level  1 and 2
import requests

url =  "https://api.chucknorris.io/jokes/random" 

response = requests.get(url)
print(response.json())


data = response.json()

print("Joke ID:", data["id"]) 
print("Joke:", data["value"]) 
print("URL:", data["url"]) 
print("Icon:", data["icon_url"]) 