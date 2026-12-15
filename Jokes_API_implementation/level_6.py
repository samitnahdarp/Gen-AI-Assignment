# building an interactive joke generrator
import requests

base_url = "https://api.chucknorris.io/jokes"

def get_random_joke(category=None):
    """Fetch a random joke, optionally filtered by category."""
    params = {}
    if category:
        params["category"] = category

    try:
        response = requests.get(f"{base_url}/random", params=params, timeout=10)
        response.raise_for_status()
        return response.json()["value"]
    except requests.exceptions.RequestException as error:
        return f"API Error: {error}"


def get_categories():
    """Fetch the available joke categories from the API."""
    try:         
        response = requests.get(f"{base_url}/categories", timeout=10)         
        response.raise_for_status()         
        return response.json()      
    except requests.exceptions.RequestException:         
        return []   

while True:
    print("\n===== CHUCK NORRIS JOKE GENERATOR =====")
    print("1. Random Joke")
    print("2. Joke by Category")
    print("3. Show Categories")
    print("4. Exit")
    choice = input("Enter choice: ")
    if choice == "1":
        print(get_random_joke())
    elif choice == "2":
        category = input("Enter category: ")
        print(get_random_joke(category))
    elif choice == "3":
        print(get_categories())
    elif choice == "4":
        break
    else:
        print("Invalid choice!") 

