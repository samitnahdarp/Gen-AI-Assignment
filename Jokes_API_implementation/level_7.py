# creating a reusable API client using OOP

import requests

class ChuckNorrisAPI:
    base_url = "https://api.chucknorris.io/jokes"
    
    def __init__(self):
        self.session = requests.Session()
    
    def get_random_joke(self, category=None):
        params = {}
        if category:
            params["category"] = category
        response = self.session.get(f"{self.base_url}/random", params=params, timeout=10)
        response.raise_for_status()
        return response.json()
    def get_categories(self):
        response = self.session.get(f"{self.base_url}/categories", timeout=10)
        response.raise_for_status()
        return response.json()
    def search_jokes(self, query):
        params = {"query": query}
        response = self.session.get(f"{self.base_url}/search", params=params, timeout=10)
        response.raise_for_status()
        return response.json()


api=ChuckNorrisAPI()
result=api.get_random_joke()

print(result.get("value"))
