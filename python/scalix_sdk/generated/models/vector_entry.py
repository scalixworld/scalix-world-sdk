from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.vector_entry_metadata import VectorEntryMetadata


T = TypeVar("T", bound="VectorEntry")


@_attrs_define
class VectorEntry:
    """ONE vector entry — the flat body of `POST /vectors/upsert` (all four
    fields required, unknown fields rejected). Mirrors `crate::vector::
    VectorEntry`, the enforcing struct. The `{collection, entries[]}` wrapper
    is `VectorUpsertRequest`, which ONLY `/vectors/batch/upsert` accepts — the
    audit's documented-body-422 came from this exact mix-up.

        Attributes:
            id (str): Stable entry id within the collection.
            collection (str): Collection name — collections are keyed by NAME (there is no
                collection_id anywhere in the API).
            embedding (list[float]): Embedding values — length must equal the collection's dimensions.
            metadata (VectorEntryMetadata): Metadata stored alongside the vector. Required — send `{}` for none.
    """

    id: str
    collection: str
    embedding: list[float]
    metadata: VectorEntryMetadata
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        collection = self.collection

        embedding = self.embedding

        metadata = self.metadata.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "collection": collection,
                "embedding": embedding,
                "metadata": metadata,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.vector_entry_metadata import VectorEntryMetadata

        d = dict(src_dict)
        id = d.pop("id")

        collection = d.pop("collection")

        embedding = cast("list[float]", d.pop("embedding"))

        metadata = VectorEntryMetadata.from_dict(d.pop("metadata"))

        vector_entry = cls(
            id=id,
            collection=collection,
            embedding=embedding,
            metadata=metadata,
        )

        vector_entry.additional_properties = d
        return vector_entry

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
