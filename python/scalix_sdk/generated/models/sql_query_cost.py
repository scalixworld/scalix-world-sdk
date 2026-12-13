from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="SqlQueryCost")


@_attrs_define
class SqlQueryCost:
    """Per-query resource cost breakdown.

    Attributes:
        compute_ms (float): Compute time consumed, in milliseconds.
        pages_read (int): Pages read to serve the query.
        bytes_transferred (int): Bytes transferred to the client.
        estimated_usd (float): Estimated cost in USD.
    """

    compute_ms: float
    pages_read: int
    bytes_transferred: int
    estimated_usd: float
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        compute_ms = self.compute_ms

        pages_read = self.pages_read

        bytes_transferred = self.bytes_transferred

        estimated_usd = self.estimated_usd

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "compute_ms": compute_ms,
                "pages_read": pages_read,
                "bytes_transferred": bytes_transferred,
                "estimated_usd": estimated_usd,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        compute_ms = d.pop("compute_ms")

        pages_read = d.pop("pages_read")

        bytes_transferred = d.pop("bytes_transferred")

        estimated_usd = d.pop("estimated_usd")

        sql_query_cost = cls(
            compute_ms=compute_ms,
            pages_read=pages_read,
            bytes_transferred=bytes_transferred,
            estimated_usd=estimated_usd,
        )

        sql_query_cost.additional_properties = d
        return sql_query_cost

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
