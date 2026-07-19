from datetime import datetime
from typing import Any

from models import Message


class MessageBus:
    def __init__(self):
        self.messages: list[Message] = []

    def send(self, sender: str, recipient: str, message_type: str, payload: dict[str, Any]) -> None:
        self.messages.append(Message(
            sender=sender,
            recipient=recipient,
            message_type=message_type,
            payload=payload,
            timestamp=datetime.utcnow()
        ))

    def get_for_recipient(self, recipient: str) -> list[Message]:
        return [m for m in self.messages if m.recipient == recipient or m.recipient == "broadcast"]

    def get_all(self) -> list[Message]:
        return self.messages

    def last_from(self, sender: str) -> Message | None:
        for m in reversed(self.messages):
            if m.sender == sender:
                return m
        return None
