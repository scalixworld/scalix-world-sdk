from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="BillingPlan")


@_attrs_define
class BillingPlan:
    """A billing plan as the pricing page and console BillingPage render it.

    Attributes:
        id (str): Plan id ("free", "starter", "pro", …). Example: pro.
        name (str): Display name. Example: Pro.
        slug (str): URL slug. Example: pro.
        price_cents (int): Base monthly price, in cents (USD). Example: 2000.
        max_team_seats (int): Maximum team seats included. Example: 10.
        max_projects (int): Maximum projects included. Example: 25.
        support_tier (str): Support tier ("community", "standard", "priority"). Example: standard.
        sla_pct (float): SLA percentage. Example: 99.9.
        features (list[str]): Feature list shown on the pricing page.
        annual_price_cents (int | None | Unset): Annual-billing price, in cents (USD); null when the plan has no
            annual price.
    """

    id: str
    name: str
    slug: str
    price_cents: int
    max_team_seats: int
    max_projects: int
    support_tier: str
    sla_pct: float
    features: list[str]
    annual_price_cents: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        slug = self.slug

        price_cents = self.price_cents

        max_team_seats = self.max_team_seats

        max_projects = self.max_projects

        support_tier = self.support_tier

        sla_pct = self.sla_pct

        features = self.features

        annual_price_cents: int | None | Unset
        if isinstance(self.annual_price_cents, Unset):
            annual_price_cents = UNSET
        else:
            annual_price_cents = self.annual_price_cents

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "slug": slug,
                "price_cents": price_cents,
                "max_team_seats": max_team_seats,
                "max_projects": max_projects,
                "support_tier": support_tier,
                "sla_pct": sla_pct,
                "features": features,
            }
        )
        if annual_price_cents is not UNSET:
            field_dict["annual_price_cents"] = annual_price_cents

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        slug = d.pop("slug")

        price_cents = d.pop("price_cents")

        max_team_seats = d.pop("max_team_seats")

        max_projects = d.pop("max_projects")

        support_tier = d.pop("support_tier")

        sla_pct = d.pop("sla_pct")

        features = cast("list[str]", d.pop("features"))

        def _parse_annual_price_cents(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("int | None | Unset", data)

        annual_price_cents = _parse_annual_price_cents(d.pop("annual_price_cents", UNSET))

        billing_plan = cls(
            id=id,
            name=name,
            slug=slug,
            price_cents=price_cents,
            max_team_seats=max_team_seats,
            max_projects=max_projects,
            support_tier=support_tier,
            sla_pct=sla_pct,
            features=features,
            annual_price_cents=annual_price_cents,
        )

        billing_plan.additional_properties = d
        return billing_plan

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
