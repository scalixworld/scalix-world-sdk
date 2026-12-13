from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.email_domain_dns_records_type_0 import EmailDomainDnsRecordsType0


T = TypeVar("T", bound="EmailDomain")


@_attrs_define
class EmailDomain:
    """A sending domain owned by the org, with the DNS records it needs.

    Attributes:
        id (str): Domain id.
        domain (str): The domain itself. Example: mail.example.com.
        status (str): Verification state of the DNS records. Example: pending.
        dns_records (EmailDomainDnsRecordsType0 | None | Unset): DNS records that must exist for the domain to verify.
        delivery_enabled (bool | None | Unset): Whether this org may actually send through the domain. Verification
            alone is not sufficient: bring-your-own delivery is a separate switch.
    """

    id: str
    domain: str
    status: str
    dns_records: EmailDomainDnsRecordsType0 | None | Unset = UNSET
    delivery_enabled: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.email_domain_dns_records_type_0 import EmailDomainDnsRecordsType0

        id = self.id

        domain = self.domain

        status = self.status

        dns_records: dict[str, Any] | None | Unset
        if isinstance(self.dns_records, Unset):
            dns_records = UNSET
        elif isinstance(self.dns_records, EmailDomainDnsRecordsType0):
            dns_records = self.dns_records.to_dict()
        else:
            dns_records = self.dns_records

        delivery_enabled: bool | None | Unset
        if isinstance(self.delivery_enabled, Unset):
            delivery_enabled = UNSET
        else:
            delivery_enabled = self.delivery_enabled

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "domain": domain,
                "status": status,
            }
        )
        if dns_records is not UNSET:
            field_dict["dns_records"] = dns_records
        if delivery_enabled is not UNSET:
            field_dict["delivery_enabled"] = delivery_enabled

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.email_domain_dns_records_type_0 import EmailDomainDnsRecordsType0

        d = dict(src_dict)
        id = d.pop("id")

        domain = d.pop("domain")

        status = d.pop("status")

        def _parse_dns_records(data: object) -> EmailDomainDnsRecordsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                dns_records_type_0 = EmailDomainDnsRecordsType0.from_dict(data)

                return dns_records_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast("EmailDomainDnsRecordsType0 | None | Unset", data)

        dns_records = _parse_dns_records(d.pop("dns_records", UNSET))

        def _parse_delivery_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("bool | None | Unset", data)

        delivery_enabled = _parse_delivery_enabled(d.pop("delivery_enabled", UNSET))

        email_domain = cls(
            id=id,
            domain=domain,
            status=status,
            dns_records=dns_records,
            delivery_enabled=delivery_enabled,
        )

        email_domain.additional_properties = d
        return email_domain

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
