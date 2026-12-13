from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CheckoutSession")


@_attrs_define
class CheckoutSession:
    """A hosted checkout session.

    Attributes:
        session_id (str): Provider session id.
        url (str): Hosted payment page URL.
        provider (str): Payment provider that owns the session. Example: razorpay.
        razorpay_key_id (None | str | Unset): Razorpay only: the public key id the console needs to open
            Checkout.js as an in-page modal.
    """

    session_id: str
    url: str
    provider: str
    razorpay_key_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        session_id = self.session_id

        url = self.url

        provider = self.provider

        razorpay_key_id: None | str | Unset
        if isinstance(self.razorpay_key_id, Unset):
            razorpay_key_id = UNSET
        else:
            razorpay_key_id = self.razorpay_key_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "session_id": session_id,
                "url": url,
                "provider": provider,
            }
        )
        if razorpay_key_id is not UNSET:
            field_dict["razorpay_key_id"] = razorpay_key_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        session_id = d.pop("session_id")

        url = d.pop("url")

        provider = d.pop("provider")

        def _parse_razorpay_key_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("None | str | Unset", data)

        razorpay_key_id = _parse_razorpay_key_id(d.pop("razorpay_key_id", UNSET))

        checkout_session = cls(
            session_id=session_id,
            url=url,
            provider=provider,
            razorpay_key_id=razorpay_key_id,
        )

        checkout_session.additional_properties = d
        return checkout_session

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
