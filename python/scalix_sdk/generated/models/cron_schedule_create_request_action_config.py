from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="CronScheduleCreateRequestActionConfig")


@_attrs_define
class CronScheduleCreateRequestActionConfig:
    """Per-type config. `function`: `{"function_id": "<id>"}` (required) — the
    function is invoked with the fixed payload `{"trigger":"cron",
    "project_id":…}`. `webhook`: `{"url": "<public https url>"}` (required,
    SSRF-validated at create and pinned per delivery) plus optional
    `"secret"` (HMAC header `x-scalix-signature: sha256=<hex>`) and
    `"headers"` (string map). Webhook deliveries are ALWAYS POST; a
    `method` key is ignored.

    """

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cron_schedule_create_request_action_config = cls()

        cron_schedule_create_request_action_config.additional_properties = d
        return cron_schedule_create_request_action_config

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
