from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DatacenterEntry")


@_attrs_define
class DatacenterEntry:
    """
    Attributes:
        name (str):
        provider (str):
        status (str):
        location (None | str | Unset):
        country_code (None | str | Unset): REG-ARCH-02 (migration 050): ISO country, residency vocabularies this
            DC satisfies, provider aliases, and the regional ingress facts.
        jurisdictions (list[str] | Unset):
        aliases (list[str] | Unset):
        ingress_ip (None | str | Unset):
        ingress_domain (None | str | Unset):
        capabilities (list[str] | Unset): REG-ARCH-02 follow-up (migration 052): the services this DC provides
            (`compute`, `database`, `storage`) — a compute edge omits the stateful
            ones; empty until the row is populated.
    """

    name: str
    provider: str
    status: str
    location: None | str | Unset = UNSET
    country_code: None | str | Unset = UNSET
    jurisdictions: list[str] | Unset = UNSET
    aliases: list[str] | Unset = UNSET
    ingress_ip: None | str | Unset = UNSET
    ingress_domain: None | str | Unset = UNSET
    capabilities: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        provider = self.provider

        status = self.status

        location: None | str | Unset
        if isinstance(self.location, Unset):
            location = UNSET
        else:
            location = self.location

        country_code: None | str | Unset
        if isinstance(self.country_code, Unset):
            country_code = UNSET
        else:
            country_code = self.country_code

        jurisdictions: list[str] | Unset = UNSET
        if not isinstance(self.jurisdictions, Unset):
            jurisdictions = self.jurisdictions

        aliases: list[str] | Unset = UNSET
        if not isinstance(self.aliases, Unset):
            aliases = self.aliases

        ingress_ip: None | str | Unset
        if isinstance(self.ingress_ip, Unset):
            ingress_ip = UNSET
        else:
            ingress_ip = self.ingress_ip

        ingress_domain: None | str | Unset
        if isinstance(self.ingress_domain, Unset):
            ingress_domain = UNSET
        else:
            ingress_domain = self.ingress_domain

        capabilities: list[str] | Unset = UNSET
        if not isinstance(self.capabilities, Unset):
            capabilities = self.capabilities

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "provider": provider,
                "status": status,
            }
        )
        if location is not UNSET:
            field_dict["location"] = location
        if country_code is not UNSET:
            field_dict["country_code"] = country_code
        if jurisdictions is not UNSET:
            field_dict["jurisdictions"] = jurisdictions
        if aliases is not UNSET:
            field_dict["aliases"] = aliases
        if ingress_ip is not UNSET:
            field_dict["ingress_ip"] = ingress_ip
        if ingress_domain is not UNSET:
            field_dict["ingress_domain"] = ingress_domain
        if capabilities is not UNSET:
            field_dict["capabilities"] = capabilities

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        provider = d.pop("provider")

        status = d.pop("status")

        def _parse_location(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("None | str | Unset", data)

        location = _parse_location(d.pop("location", UNSET))

        def _parse_country_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("None | str | Unset", data)

        country_code = _parse_country_code(d.pop("country_code", UNSET))

        jurisdictions = cast("list[str]", d.pop("jurisdictions", UNSET))

        aliases = cast("list[str]", d.pop("aliases", UNSET))

        def _parse_ingress_ip(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("None | str | Unset", data)

        ingress_ip = _parse_ingress_ip(d.pop("ingress_ip", UNSET))

        def _parse_ingress_domain(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("None | str | Unset", data)

        ingress_domain = _parse_ingress_domain(d.pop("ingress_domain", UNSET))

        capabilities = cast("list[str]", d.pop("capabilities", UNSET))

        datacenter_entry = cls(
            name=name,
            provider=provider,
            status=status,
            location=location,
            country_code=country_code,
            jurisdictions=jurisdictions,
            aliases=aliases,
            ingress_ip=ingress_ip,
            ingress_domain=ingress_domain,
            capabilities=capabilities,
        )

        datacenter_entry.additional_properties = d
        return datacenter_entry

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
