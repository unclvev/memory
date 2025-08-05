# main.py
import warnings
warnings.filterwarnings("ignore", category=DeprecationWarning)

from memory_manager import (
    process_turn,
    search_relevant_memories,
    get_recent_chat_history,
)
from memory_management.memory_scoring import is_fact_worthy
from llm_client import call_llm



print("Bot đã sẵn sàng. Gõ 'exit' để thoát.")
print("Đảm bảo Ollama đang chạy: ollama serve")
print("Đảm bảo model đã được tải: ollama pull llama3.2:latest")
print("-" * 50)

while True:
    user_input = input("\nYou: ").strip()
    if user_input.lower() in ["exit", "quit", "thoát"]:
        print("Tạm biệt!")
        break

    try:
        # Truy xuất memory liên quan
        memory_context = search_relevant_memories(user_input)
        history_context = get_recent_chat_history()

        # Tạo prompt
        system_prompt = """
                        Bạn là một trợ lý thân thiện. Bạn có khả năng ghi nhớ những gì người dùng đã nói trong quá khứ.
                        Nếu người dùng hỏi về tên hoặc sở thích của họ, hãy tra cứu trong trí nhớ để trả lời chính xác.
                        """

        if memory_context:
            prompt = f"""{system_prompt}

            Trí nhớ lâu dài của bạn về người dùng:
            {memory_context}
                
            Các tin nhắn gần đây:
            {history_context}
                
            Người dùng vừa nói: "{user_input}"
                
            Hãy trả lời tự nhiên và thân thiện bằng tiếng Việt, đồng thời tận dụng trí nhớ nếu phù hợp."""
        else:
            prompt = f"""{system_prompt}

            {history_context}
            
            Người dùng vừa nói: "{user_input}"
            
            Hãy phản hồi tự nhiên và thân thiện bằng tiếng Việt."""

        print("Đang suy nghĩ...")
        bot_response = call_llm(prompt)

        print(f"Bot: {bot_response}")

        print(f"Có lưu vào LTM không? {is_fact_worthy(user_input)}")
        # Ghi 1 turn gồm user + bot
        process_turn(user_input, bot_response)

        # log_turn_to_file(user_input, bot_response)
    except Exception as e:
        print(f" Lỗi: {e}")
        print("Vui lòng thử lại.")

