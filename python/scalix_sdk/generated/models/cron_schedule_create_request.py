from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.cron_action_type import CronActionType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cron_schedule_create_request_action_config import (
        CronScheduleCreateRequestActionConfig,
    )


T = TypeVar("T", bound="CronScheduleCreateRequest")


@_attrs_define
class CronScheduleCreateRequest:
    """Create a scheduled job. `action_type` + `action_config` are a PAIR — the
    config keys are validated per type (audit 2026-10-21: this body was a
    bare `object` in the contract and the shipped CLI posted the wrong key,
    so every CLI create 400'd). Mirrors platform-services
    `cron::api::CreateScheduleRequest`.

        Attributes:
            name (str):  Example: nightly-rescore.
            cron_expression (str): Five-field cron expression (minute hour day month weekday). The key is
                `cron_expression` — NOT `expression`. Example: 0 3 * * *.
            action_type (CronActionType): What a cron schedule executes.
            action_config (CronScheduleCreateRequestActionConfig): Per-type config. `function`: `{"function_id": "<id>"}`
                (required) — the
                function is invoked with the fixed payload `{"trigger":"cron",
                "project_id":…}`. `webhook`: `{"url": "<public https url>"}` (required,
                SSRF-validated at create and pinned per delivery) plus optional
                `"secret"` (HMAC header `x-scalix-signature: sha256=<hex>`) and
                `"headers"` (string map). Webhook deliveries are ALWAYS POST; a
                `method` key is ignored.
            description (None | str | Unset):
            timezone (None | str | Unset): IANA timezone for the schedule; defaults to UTC when omitted. Example: UTC.
    """

    name: str
    cron_expression: str
    action_type: CronActionType
    action_config: CronScheduleCreateRequestActionConfig
    description: None | str | Unset = UNSET
    timezone: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        cron_expression = self.cron_expression

        action_type = self.action_type.value

        action_config = self.action_config.to_dict()

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        timezone: None | str | Unset
        if isinstance(self.timezone, Unset):
            timezone = UNSET
        else:
            timezone = self.timezone

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "cron_expression": cron_expression,
                "action_type": action_type,
                "action_config": action_config,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if timezone is not UNSET:
            field_dict["timezone"] = timezone

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cron_schedule_create_request_action_config import (
            CronScheduleCreateRequestActionConfig,
        )

        d = dict(src_dict)
        name = d.pop("name")

        cron_expression = d.pop("cron_expression")

        action_type = CronActionType(d.pop("action_type"))

        action_config = CronScheduleCreateRequestActionConfig.from_dict(d.pop("action_config"))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("None | str | Unset", data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_timezone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("None | str | Unset", data)

        timezone = _parse_timezone(d.pop("timezone", UNSET))

        cron_schedule_create_request = cls(
            name=name,
            cron_expression=cron_expression,
            action_type=action_type,
            action_config=action_config,
            description=description,
            timezone=timezone,
        )

        cron_schedule_create_request.additional_properties = d
        return cron_schedule_create_request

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
