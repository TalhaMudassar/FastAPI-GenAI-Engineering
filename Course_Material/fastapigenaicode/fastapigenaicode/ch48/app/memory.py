from collections import defaultdict
import tiktoken

class ConversationMemory:
  # Maximum tokens allowed inside one conversation.
  MAX_TOKENS = 100
  MODEL_NAME = "gpt-4.1-mini"

  def __init__(self):
    self._memory = defaultdict(list)
    self._encoding = tiktoken.encoding_for_model(self.MODEL_NAME)

  def total_tokens(self, conversation_id: str) -> int:
    total = 0
    for message in self._memory[conversation_id]:
      total += len(self._encoding.encode(message["content"]))
    return total
  
  def _trim(self, conversation_id: str) -> None:
    conversation = self._memory[conversation_id]
    while (
      conversation and self.total_tokens(conversation_id) > self.MAX_TOKENS
    ):
      conversation.pop(0)

  def add_message(self, conversation_id: str, role: str, content: str) -> None:
    self._memory[conversation_id].append(
      {
        "role": role,
        "content": content
      }
    )
    self._trim(conversation_id)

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