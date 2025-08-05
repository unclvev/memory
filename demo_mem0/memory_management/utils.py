# memory_management/utils.py

def extract_content(r):
    if isinstance(r, dict):
        for key in ["content", "message", "text", "memory"]:
            value = r.get(key)
            if isinstance(value, dict) and "content" in value:
                return value["content"]
            if isinstance(value, str):
                return value
    return str(r)

import datetime
#
# def log_turn_to_file(user_input: str, bot_response: str, path="memory_log.txt"):
#     timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
#     with open(path, "a", encoding="utf-8") as f:
#         f.write(f"[{timestamp}]\n")
#         f.write(f" You: {user_input}\n")
#         f.write(f" Bot: {bot_response}\n")
#         f.write("-" * 50 + "\n")
