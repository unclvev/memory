from mem0 import MemoryClient
from memory_management.short_term import ShortTermMemory
from memory_management.long_term import LongTermMemory
from memory_management.memory_scoring import compute_heat_score, is_fact_worthy
from memory_management.utils import extract_content
from llm_client import call_llm



USER_ID = "vietnh"
API_KEY = "m0-SQ3uo2Z19CwG3mLc2Kn3JqnGYZ8R6BucIyMEIlzp"
memory_client = MemoryClient(api_key=API_KEY)

stm = ShortTermMemory(USER_ID)
ltm = LongTermMemory(memory_client, USER_ID)

chat_history = []
turn_count = 0

def search_relevant_memories(user_input):
    try:
        results = stm.search(user_input)
        return "\n".join([extract_content(r) for r in results])
    except Exception as e:
        print(f"Search error: {e}")
        return ""

def summarize_and_store_to_ltm():
    recent = chat_history[-10:]
    dialogue = "\n".join([f"{msg['role']}: {msg['content']}" for msg in recent])
    prompt = (
        "Tóm tắt lại những gì người dùng đã chia sẻ trong đoạn hội thoại sau. "
        "Chỉ giữ thông tin quan trọng, dài hạn, có thể ghi nhớ:\n\n"
        f"{dialogue}\n\nTóm tắt:"
    )
    summary = call_llm(prompt)
    if summary:
        stm.add_summary(summary)
        ltm.commit()
        print("Lưu tóm tắt vào LTM:", summary)

def get_recent_chat_history(n=6):
    return "\n".join([f"{msg['role']}: {msg['content']}" for msg in chat_history[-n:]])

def process_turn(user_input: str, bot_response: str):
    global turn_count
    chat_history.append({"role": "user", "content": user_input})
    chat_history.append({"role": "assistant", "content": bot_response})

    stm.add_turn(user_input, bot_response)
    if is_fact_worthy(user_input):
        ltm.commit()
        print("Lưu vào LTM ngay (vì là fact)")

    turn_count += 1
    if turn_count >= 5:
        summarize_and_store_to_ltm()
        turn_count = 0
