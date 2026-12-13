from enum import Enum


class WebhookEventName(str, Enum):
    APIKEYEXPIRINGSOON = "ApiKeyExpiringSoon"
    APPROVALGRANTED = "ApprovalGranted"
    APPROVALREJECTED = "ApprovalRejected"
    APPROVALREQUIRED = "ApprovalRequired"
    DELETE = "Delete"
    INSERT = "Insert"
    SANDBOXCREATED = "SandboxCreated"
    SANDBOXDESTROYED = "SandboxDestroyed"
    SCHEMACHANGE = "SchemaChange"
    TOKENCREATED = "TokenCreated"
    TOKENREVOKED = "TokenRevoked"
    UPDATE = "Update"

    def __str__(self) -> str:
        return str(self.value)
