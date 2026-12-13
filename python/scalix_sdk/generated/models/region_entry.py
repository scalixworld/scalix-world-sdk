from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.datacenter_entry import DatacenterEntry
    from ..models.node_summary import NodeSummary


T = TypeVar("T", bound="RegionEntry")


@_attrs_define
class RegionEntry:
    """
    Attributes:
        region (str): Canonical region id (`eu-central-1`) — the value orgs/projects store
            and placement matches on.
        status (str): Derived: `active` (has active DCs AND active nodes), `coming-soon`
            (registered DCs, no active nodes yet), `maintenance` (no active DC).
        datacenters (list[DatacenterEntry]):
        nodes (NodeSummary):
        country_codes (list[str] | Unset): REG-ARCH-02: registry-sourced metadata rollups (distinct, sorted,
            from the region's datacenter rows — never fabricated in code).
            Empty until the DC rows carry the columns (migration 050).
        jurisdictions (list[str] | Unset):
        ingress_domains (list[str] | Unset):
        capabilities (list[str] | Unset): Union of the region's datacenter `capabilities` (migration 052):
            `compute`, `database`, `storage`. Registry facts only — empty (omitted)
            until the DC rows carry the column's values, so UIs fall back to
            neutral copy instead of inventing a tier.
    """

    region: str
    status: str
    datacenters: list[DatacenterEntry]
    nodes: NodeSummary
    country_codes: list[str] | Unset = UNSET
    jurisdictions: list[str] | Unset = UNSET
    ingress_domains: list[str] | Unset = UNSET
    capabilities: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        region = self.region

        status = self.status

        datacenters = []
        for datacenters_item_data in self.datacenters:
            datacenters_item = datacenters_item_data.to_dict()
            datacenters.append(datacenters_item)

        nodes = self.nodes.to_dict()

        country_codes: list[str] | Unset = UNSET
        if not isinstance(self.country_codes, Unset):
            country_codes = self.country_codes

        jurisdictions: list[str] | Unset = UNSET
        if not isinstance(self.jurisdictions, Unset):
            jurisdictions = self.jurisdictions

        ingress_domains: list[str] | Unset = UNSET
        if not isinstance(self.ingress_domains, Unset):
            ingress_domains = self.ingress_domains

        capabilities: list[str] | Unset = UNSET
        if not isinstance(self.capabilities, Unset):
            capabilities = self.capabilities

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "region": region,
                "status": status,
                "datacenters": datacenters,
                "nodes": nodes,
            }
        )
        if country_codes is not UNSET:
            field_dict["country_codes"] = country_codes
        if jurisdictions is not UNSET:
            field_dict["jurisdictions"] = jurisdictions
        if ingress_domains is not UNSET:
            field_dict["ingress_domains"] = ingress_domains
        if capabilities is not UNSET:
            field_dict["capabilities"] = capabilities

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.datacenter_entry import DatacenterEntry
        from ..models.node_summary import NodeSummary

        d = dict(src_dict)
        region = d.pop("region")

        status = d.pop("status")

        datacenters = []
        _datacenters = d.pop("datacenters")
        for datacenters_item_data in _datacenters:
            datacenters_item = DatacenterEntry.from_dict(datacenters_item_data)

            datacenters.append(datacenters_item)

        nodes = NodeSummary.from_dict(d.pop("nodes"))

        country_codes = cast("list[str]", d.pop("country_codes", UNSET))

        jurisdictions = cast("list[str]", d.pop("jurisdictions", UNSET))

        ingress_domains = cast("list[str]", d.pop("ingress_domains", UNSET))

        capabilities = cast("list[str]", d.pop("capabilities", UNSET))

        region_entry = cls(
            region=region,
            status=status,
            datacenters=datacenters,
            nodes=nodes,
            country_codes=country_codes,
            jurisdictions=jurisdictions,
            ingress_domains=ingress_domains,
            capabilities=capabilities,
        )

        region_entry.additional_properties = d
        return region_entry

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
