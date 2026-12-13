from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SpendingCapRequest")


@_attrs_define
class SpendingCapRequest:
    """Spending cap configuration.

    Attributes:
        monthly_cap_cents (int): Monthly spend cap, in cents. Example: 50000.
        alert_threshold_pct (int | None | Unset): Alert threshold as a percentage of the cap (e.g. 80 = alert at
            80%).
        hard_limit (bool | None | Unset): Hard-limit the org when the cap is reached (vs alert only).
    """

    monthly_cap_cents: int
    alert_threshold_pct: int | None | Unset = UNSET
    hard_limit: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        monthly_cap_cents = self.monthly_cap_cents

        alert_threshold_pct: int | None | Unset
        if isinstance(self.alert_threshold_pct, Unset):
            alert_threshold_pct = UNSET
        else:
            alert_threshold_pct = self.alert_threshold_pct

        hard_limit: bool | None | Unset
        if isinstance(self.hard_limit, Unset):
            hard_limit = UNSET
        else:
            hard_limit = self.hard_limit

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "monthly_cap_cents": monthly_cap_cents,
            }
        )
        if alert_threshold_pct is not UNSET:
            field_dict["alert_threshold_pct"] = alert_threshold_pct
        if hard_limit is not UNSET:
            field_dict["hard_limit"] = hard_limit

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        monthly_cap_cents = d.pop("monthly_cap_cents")

        def _parse_alert_threshold_pct(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("int | None | Unset", data)

        alert_threshold_pct = _parse_alert_threshold_pct(d.pop("alert_threshold_pct", UNSET))

        def _parse_hard_limit(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("bool | None | Unset", data)

        hard_limit = _parse_hard_limit(d.pop("hard_limit", UNSET))

        spending_cap_request = cls(
            monthly_cap_cents=monthly_cap_cents,
            alert_threshold_pct=alert_threshold_pct,
            hard_limit=hard_limit,
        )

        spending_cap_request.additional_properties = d
        return spending_cap_request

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
