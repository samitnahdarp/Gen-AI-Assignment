# level  3
import requests  
url = "https://api.chucknorris.io/jokes/categories"  
response = requests.get(url) 
categories = response.json()  
for category in categories:     
    print(category) 


category = "dev" 
url = "https://api.chucknorris.io/jokes/random"  
response = requests.get(     url,     params={"category": category} )  
data = response.json() 
print(data["value"]) 