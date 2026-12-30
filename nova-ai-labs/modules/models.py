"""Read the list of models already installed in local Ollama."""
import http.client
import json


def list_models():
    connection = http.client.HTTPConnection("127.0.0.1", 11434, timeout=3)
    try:
        connection.request("GET", "/api/tags")
        response = connection.getresponse()
        if response.status != 200:
            raise ValueError("Ollama could not list models.")
        return [item["name"] for item in json.loads(response.read()).get("models", [])
                if "name" in item]
    finally:
        connection.close()
