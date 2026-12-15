# level  4
import requests  
url = "https://api.chucknorris.io/jokes/search" 
keyword = "computer"  
response = requests.get(     url,     params={"query": keyword} )  
data = response.json()  
print("Total jokes:", data["total"])  
for joke in data["result"]:     
    print(joke["value"])     
    print("-" * 50) 