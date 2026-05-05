import requests

API_KEY = "abcd123456789your_real_key"

def verify_source(query):
    try:
        url = f"https://newsapi.org/v2/everything?q={query}&apiKey={API_KEY}"
        res = requests.get(url).json()
        
        if res.get("totalResults",0) > 3:
            return 1
        elif res.get("totalResults",0) > 0:
            return 0.5
        else:
            return 0
    except:
        return 0
