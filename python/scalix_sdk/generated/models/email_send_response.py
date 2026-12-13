from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="EmailSendResponse")


@_attrs_define
class EmailSendResponse:
    """The accepted-for-delivery receipt returned by both send endpoints.

    Attributes:
        id (str): Message id, used to correlate later delivery events. Example: 01J8Z4T2QK9V3H.
        status (str): Delivery state at the time of the response. Example: queued.
        to (str): Recipient the message was accepted for. Example: user@example.com.
        template (None | str | Unset): Template used, echoed back on the templated send.
    """

    id: str
    status: str
    to: str
    template: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        status = self.status

        to = self.to

        template: None | str | Unset
        if isinstance(self.template, Unset):
            template = UNSET
        else:
            template = self.template

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "status": status,
                "to": to,
            }
        )
        if template is not UNSET:
            field_dict["template"] = template

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        status = d.pop("status")

        to = d.pop("to")

        def _parse_template(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("None | str | Unset", data)

        template = _parse_template(d.pop("template", UNSET))

        email_send_response = cls(
            id=id,
            status=status,
            to=to,
            template=template,
        )

        email_send_response.additional_properties = d
        return email_send_response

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
