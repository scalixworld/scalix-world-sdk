from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.sql_column_info import SqlColumnInfo
    from ..models.sql_query_cost import SqlQueryCost
    from ..models.sql_response_rows import SqlResponseRows


T = TypeVar("T", bound="SqlResponse")


@_attrs_define
class SqlResponse:
    """Result set returned by a SQL query. Matches the wire shape produced by
    `http.rs::SqlResponse` - `columns` entries are objects (name + Postgres
    type), not bare strings.

        Attributes:
            columns (list[SqlColumnInfo]): Result-set columns, in result order.
            rows (SqlResponseRows): Rows; each row is an array of cell values aligned to `columns`.
            row_count (int): Number of rows returned (or affected).
            command (str): The SQL command tag (e.g. `SELECT`, `INSERT`). Example: SELECT.
            duration_ms (float): Server-side execution time in milliseconds.
            cost (SqlQueryCost): Per-query resource cost breakdown.
    """

    columns: list[SqlColumnInfo]
    rows: SqlResponseRows
    row_count: int
    command: str
    duration_ms: float
    cost: SqlQueryCost
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        columns = []
        for columns_item_data in self.columns:
            columns_item = columns_item_data.to_dict()
            columns.append(columns_item)

        rows = self.rows.to_dict()

        row_count = self.row_count

        command = self.command

        duration_ms = self.duration_ms

        cost = self.cost.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "columns": columns,
                "rows": rows,
                "row_count": row_count,
                "command": command,
                "duration_ms": duration_ms,
                "cost": cost,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sql_column_info import SqlColumnInfo
        from ..models.sql_query_cost import SqlQueryCost
        from ..models.sql_response_rows import SqlResponseRows

        d = dict(src_dict)
        columns = []
        _columns = d.pop("columns")
        for columns_item_data in _columns:
            columns_item = SqlColumnInfo.from_dict(columns_item_data)

            columns.append(columns_item)

        rows = SqlResponseRows.from_dict(d.pop("rows"))

        row_count = d.pop("row_count")

        command = d.pop("command")

        duration_ms = d.pop("duration_ms")

        cost = SqlQueryCost.from_dict(d.pop("cost"))

        sql_response = cls(
            columns=columns,
            rows=rows,
            row_count=row_count,
            command=command,
            duration_ms=duration_ms,
            cost=cost,
        )

        sql_response.additional_properties = d
        return sql_response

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
