# llm_client.py
import requests


def call_llm(prompt, model="llama3.2:latest"):
    url = "http://localhost:11434/api/generate"
    data = {
        "model": model,
        "prompt": prompt,
        "stream": False
    }

    try:
        response = requests.post(url, json=data)
        if response.status_code == 200:
            return response.json()["response"]
        else:
            return f"Lỗi từ Ollama: {response.status_code}"
    except requests.exceptions.ConnectionError:
        return "Không thể kết nối tới Ollama. Hãy đảm bảo Ollama đang chạy (ollama serve)"
    except Exception as e:
        return f"Lỗi: {e}"



