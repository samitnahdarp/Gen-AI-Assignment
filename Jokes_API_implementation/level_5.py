import requests  
url = "https://api.chucknorris.io/jokes/random"  
try:     
    response = requests.get(url, timeout=10)     
    response.raise_for_status()      
    data = response.json()      
    print("Chuck Norris says:")     
    print(data["value"])  
except requests.exceptions.Timeout:     
    print("Request timed out!")  
except requests.exceptions.ConnectionError:     
    print("Unable to connect to API!")  
except requests.exceptions.HTTPError as error:     
    print("HTTP Error:", error)  
except requests.exceptions.RequestException as error:     
    print("Request failed:", error) 