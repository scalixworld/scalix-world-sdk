from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CheckoutRequest")


@_attrs_define
class CheckoutRequest:
    """Hosted checkout request (upgrade / first paid plan).

    Attributes:
        plan (str): Plan id to check out. The console sends `price_id` — accepted as
            an alias. Example: pro.
        success_url (str): URL to return to after a successful payment.
        cancel_url (str): URL to return to when the customer cancels.
        country_code (None | str | Unset): Customer country code (tax calculation).
        tenant_id (None | str | Unset): Tenant id; defaults to the caller's authenticated org.
        email (None | str | Unset): Customer email for the provider customer record.
        interval (None | str | Unset): Billing interval: "month" (default) or "year"/"annual".
    """

    plan: str
    success_url: str
    cancel_url: str
    country_code: None | str | Unset = UNSET
    tenant_id: None | str | Unset = UNSET
    email: None | str | Unset = UNSET
    interval: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        plan = self.plan

        success_url = self.success_url

        cancel_url = self.cancel_url

        country_code: None | str | Unset
        if isinstance(self.country_code, Unset):
            country_code = UNSET
        else:
            country_code = self.country_code

        tenant_id: None | str | Unset
        if isinstance(self.tenant_id, Unset):
            tenant_id = UNSET
        else:
            tenant_id = self.tenant_id

        email: None | str | Unset
        if isinstance(self.email, Unset):
            email = UNSET
        else:
            email = self.email

        interval: None | str | Unset
        if isinstance(self.interval, Unset):
            interval = UNSET
        else:
            interval = self.interval

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "plan": plan,
                "success_url": success_url,
                "cancel_url": cancel_url,
            }
        )
        if country_code is not UNSET:
            field_dict["country_code"] = country_code
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if email is not UNSET:
            field_dict["email"] = email
        if interval is not UNSET:
            field_dict["interval"] = interval

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        plan = d.pop("plan")

        success_url = d.pop("success_url")

        cancel_url = d.pop("cancel_url")

        def _parse_country_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("None | str | Unset", data)

        country_code = _parse_country_code(d.pop("country_code", UNSET))

        def _parse_tenant_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("None | str | Unset", data)

        tenant_id = _parse_tenant_id(d.pop("tenant_id", UNSET))

        def _parse_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("None | str | Unset", data)

        email = _parse_email(d.pop("email", UNSET))

        def _parse_interval(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("None | str | Unset", data)

        interval = _parse_interval(d.pop("interval", UNSET))

        checkout_request = cls(
            plan=plan,
            success_url=success_url,
            cancel_url=cancel_url,
            country_code=country_code,
            tenant_id=tenant_id,
            email=email,
            interval=interval,
        )

        checkout_request.additional_properties = d
        return checkout_request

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
