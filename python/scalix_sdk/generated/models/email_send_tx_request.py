from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.email_send_tx_request_data_type_0 import EmailSendTxRequestDataType0


T = TypeVar("T", bound="EmailSendTxRequest")


@_attrs_define
class EmailSendTxRequest:
    """A templated transactional email to send.

    Attributes:
        template (str): Name of the template to render. Example: order_confirmation.
        to (str): Recipient address. Example: user@example.com.
        data (EmailSendTxRequestDataType0 | None | Unset): Variables substituted into the template.
    """

    template: str
    to: str
    data: EmailSendTxRequestDataType0 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.email_send_tx_request_data_type_0 import EmailSendTxRequestDataType0

        template = self.template

        to = self.to

        data: dict[str, Any] | None | Unset
        if isinstance(self.data, Unset):
            data = UNSET
        elif isinstance(self.data, EmailSendTxRequestDataType0):
            data = self.data.to_dict()
        else:
            data = self.data

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "template": template,
                "to": to,
            }
        )
        if data is not UNSET:
            field_dict["data"] = data

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.email_send_tx_request_data_type_0 import EmailSendTxRequestDataType0

        d = dict(src_dict)
        template = d.pop("template")

        to = d.pop("to")

        def _parse_data(data: object) -> EmailSendTxRequestDataType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                data_type_0 = EmailSendTxRequestDataType0.from_dict(data)

                return data_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast("EmailSendTxRequestDataType0 | None | Unset", data)

        data = _parse_data(d.pop("data", UNSET))

        email_send_tx_request = cls(
            template=template,
            to=to,
            data=data,
        )

        email_send_tx_request.additional_properties = d
        return email_send_tx_request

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
