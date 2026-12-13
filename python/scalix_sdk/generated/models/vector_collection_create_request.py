from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.vector_distance_metric import VectorDistanceMetric

T = TypeVar("T", bound="VectorCollectionCreateRequest")


@_attrs_define
class VectorCollectionCreateRequest:
    """Create a vector collection — the real body (previously undocumented).
    Mirrors `vector::CreateCollectionRequest`.

        Attributes:
            name (str): Collection name — unique per tenant. Example: documents.
            dimensions (int): Embedding dimensionality; every entry must match exactly. Example: 1536.
            distance_metric (VectorDistanceMetric): Distance metric for a collection (lowercase on the wire; `dot` also
                accepts the `inner_product` spelling). Mirrors `vector::DistanceMetric`.
    """

    name: str
    dimensions: int
    distance_metric: VectorDistanceMetric
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        dimensions = self.dimensions

        distance_metric = self.distance_metric.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "dimensions": dimensions,
                "distance_metric": distance_metric,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        dimensions = d.pop("dimensions")

        distance_metric = VectorDistanceMetric(d.pop("distance_metric"))

        vector_collection_create_request = cls(
            name=name,
            dimensions=dimensions,
            distance_metric=distance_metric,
        )

        vector_collection_create_request.additional_properties = d
        return vector_collection_create_request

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
