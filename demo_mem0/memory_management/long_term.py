# memory_management/long_term.py

from mem0 import MemoryClient

class LongTermMemory:
    def __init__(self, memory_client, user_id):
        self.memory = memory_client
        self.user_id = user_id

    def commit(self):
        #Lưu toàn bộ buffer hiện tại vào LTM (Mem0 dùng commit để ghi vào LTM)
        self.memory.commit(user_id=self.user_id)

