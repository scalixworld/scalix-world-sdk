from enum import Enum


class EventSubscriptionType(str, Enum):
    FUNCTION = "function"
    WEBHOOK = "webhook"

    def __str__(self) -> str:
        return str(self.value)
