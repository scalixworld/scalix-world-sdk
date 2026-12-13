from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="EmailSendRawRequest")


@_attrs_define
class EmailSendRawRequest:
    """A one-off email with its body supplied inline.

    Attributes:
        to (str): Recipient address. Example: user@example.com.
        subject (str): Subject line. Example: Your receipt.
        html (str): HTML body. Example: <p>Thanks for your order.</p>.
    """

    to: str
    subject: str
    html: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        to = self.to

        subject = self.subject

        html = self.html

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "to": to,
                "subject": subject,
                "html": html,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        to = d.pop("to")

        subject = d.pop("subject")

        html = d.pop("html")

        email_send_raw_request = cls(
            to=to,
            subject=subject,
            html=html,
        )

        email_send_raw_request.additional_properties = d
        return email_send_raw_request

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
