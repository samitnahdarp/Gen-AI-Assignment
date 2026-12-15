from fastapi import FastAPI, HTTPException
import requests

app=FastAPI(
    title="Chuck Norris Joke Service",
    description="A REST API to for Chuck Norris jokes.",
    version="1.0.0"
)

base_url="https://api.chucknorris.io/jokes"

@app.get("/")
def home():
    return {"message": "Welcome to the Chuck Norris API"}

@app.get("/joke")
def random_joke(category: str = None): 
    try: 
        response = requests.get(
            f"{base_url}/random",
            params={"category": category} if category else {},
            timeout=10         
        )
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException:
        raise HTTPException(status_code=502, detail="External joke API unavailable.")

@app.get("/categories")
def get_categories():
    try:
        response = requests.get(f"{base_url}/categories", timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException:
        raise HTTPException(status_code=502, detail="Unable to retrieve categories.")

@app.get("/search") 
def search_jokes(query: str):
    try:
        response = requests.get(f"{base_url}/search", params={"query": query}, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException:
        raise HTTPException(status_code=502, detail="Search service unavailable.")