from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AnomalyDetectionRequest")


@_attrs_define
class AnomalyDetectionRequest:
    """Body of `POST /api/v1/anomalies` — the caller supplies the activity
    window; the endpoint classifies it (the old description claimed it
    "analyzes recent activity" on its own). Mirrors `anomaly::DatabaseMetrics`.

        Attributes:
            query_rate (float): Observed queries per second.
            error_rate (float): Observed error rate (0.0–1.0).
            avg_response_time_ms (float): Observed average response time in milliseconds.
            connection_count (int): Observed open connection count.
    """

    query_rate: float
    error_rate: float
    avg_response_time_ms: float
    connection_count: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        query_rate = self.query_rate

        error_rate = self.error_rate

        avg_response_time_ms = self.avg_response_time_ms

        connection_count = self.connection_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "query_rate": query_rate,
                "error_rate": error_rate,
                "avg_response_time_ms": avg_response_time_ms,
                "connection_count": connection_count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        query_rate = d.pop("query_rate")

        error_rate = d.pop("error_rate")

        avg_response_time_ms = d.pop("avg_response_time_ms")

        connection_count = d.pop("connection_count")

        anomaly_detection_request = cls(
            query_rate=query_rate,
            error_rate=error_rate,
            avg_response_time_ms=avg_response_time_ms,
            connection_count=connection_count,
        )

        anomaly_detection_request.additional_properties = d
        return anomaly_detection_request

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
