import datetime
import time
from demo_mem0.llm_client import call_llm

#retrieval score
def retrieval_count_score(retrieval_count: int, max_count: int = 10) -> float:
    return min(retrieval_count / max_count, 1.0)

#time score
def recency_score(last_access_ts: float, now_ts: float = None, decay_secs: int = 3600):
    now_ts = now_ts or time.time()
    elapsed = now_ts - last_access_ts
    score = max(1.0 - (elapsed / decay_secs), 0.0)
    return round(score, 3)

#feedback user
def user_feedback_score(upvotes: int, downvotes: int) -> float:
    total = upvotes + downvotes
    if total == 0:
        return 0.5  # trung lập
    return round(upvotes / total, 2)

#tính toán heat score
def compute_heat_score(mem: dict) -> float:
    # Lấy từng trường từ memory item
    retrievals = mem.get("retrieval_count", 0)
    last_access_ts = mem.get("last_access_ts", 0)
    upvotes = mem.get("upvotes", 0)
    downvotes = mem.get("downvotes", 0)

    # Thành phần điểm
    retrieval = retrieval_count_score(retrievals)
    recency = recency_score(last_access_ts)
    feedback = user_feedback_score(upvotes, downvotes)

    # Có thể tùy chỉnh trọng số!
    score = (
        0.5 * retrieval +
        0.3 * recency +
        0.2 * feedback
    )
    return round(score, 3)


# Đánh giá xem nội dung có nên lưu LTM ngay không
def is_fact_worthy(text: str) -> bool:
    prompt = f"""
            Bạn là một AI filter chuyên đánh dấu thông tin profile quan trọng của người dùng.
            Đây là một câu hội thoại: "{text}"
            Nếu câu này có chứa thông tin dài hạn về user (như tên, nghề nghiệp, sở thích, dị ứng, thói quen, nơi sống, ...), hãy trả lời 'yes'.
            Nếu không, trả lời 'no'.
            Ví dụ:
            - "Tôi tên là Linh" -> yes
            - "Tôi bị dị ứng phấn hoa" -> yes
            - "Tôi thích bơi lội" -> yes
            - "Tôi sinh ngày 23 tháng 4" -> yes
            - "Hôm nay trời đẹp" -> no
            - "Tôi vừa ăn cơm" -> no
            Chỉ trả lời 'yes' hoặc 'no'.
            """
    result = call_llm(prompt).strip().lower()
    print("LLM trả về:", result)
    return result.startswith("yes")
