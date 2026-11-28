from collections import defaultdict
from collections import deque

class ConversationMemory:
  # Maximum messages to keep
  WINDOW_SIZE = 5

  def __init__(self):
    self._memory = defaultdict(lambda: deque(maxlen=self.WINDOW_SIZE))

  def add_message(self, conversation_id: str, role: str, content: str) -> None:
    self._memory[conversation_id].append(
      {
        "role": role,
        "content": content
      }
    )

  def get_messages(self, conversation_id: str) -> list[dict]:
    return list(self._memory[conversation_id])

  def clear(self, conversation_id: str) -> None:
    self._memory.pop(conversation_id, None)

  def conversation_exists(self, conversation_id: str) -> bool:
    return (conversation_id in self._memory)

  def message_count(self, conversation_id: str) -> int:
    return len(self._memory[conversation_id])
  
# Global Short-Term Memory instance
memory = ConversationMemory()