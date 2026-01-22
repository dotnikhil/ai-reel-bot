import requests, os

def generate_story():
    prompt = "Create a short motivational story for a 60 second Instagram reel."
    r = requests.post(
        f"{os.getenv('OLLAMA_URL')}/api/generate",
        json={"model": os.getenv("OLLAMA_MODEL"), "prompt": prompt, "stream": False}
    )
    return r.json()["response"]
