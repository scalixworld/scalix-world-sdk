from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.webhook_event_name import WebhookEventName

if TYPE_CHECKING:
    from ..models.webhook_test_request_payload import WebhookTestRequestPayload


T = TypeVar("T", bound="WebhookTestRequest")


@_attrs_define
class WebhookTestRequest:
    """Fire a test delivery at a registered webhook (POST `.../webhooks/{id}/test`).
    BOTH fields are required and unknown fields are rejected — mirrors the
    gateway's runtime `TestWebhookBody` (`deny_unknown_fields`). The re-audit
    2026-10-23 got 415 on every guessed body because this operation published
    no requestBody at all. The response reports how many webhooks were
    triggered (`{"triggered_webhooks": n}`); delivery outcome lands in the
    webhook's deliveries list, not in this response.

        Attributes:
            event (WebhookEventName): The webhook `events` element — case-sensitive wire names accepted by
                `CreateWebhookRequest` (the audit found this enum existed nowhere in the
                contract while the error sanitizer withheld serde's variant list).
            payload (WebhookTestRequestPayload): JSON body delivered to the endpoint as the event payload.
    """

    event: WebhookEventName
    payload: WebhookTestRequestPayload
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        event = self.event.value

        payload = self.payload.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "event": event,
                "payload": payload,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.webhook_test_request_payload import WebhookTestRequestPayload

        d = dict(src_dict)
        event = WebhookEventName(d.pop("event"))

        payload = WebhookTestRequestPayload.from_dict(d.pop("payload"))

        webhook_test_request = cls(
            event=event,
            payload=payload,
        )

        webhook_test_request.additional_properties = d
        return webhook_test_request

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
