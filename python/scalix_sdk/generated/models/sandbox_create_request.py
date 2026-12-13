from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.sandbox_create_request_env import SandboxCreateRequestEnv
    from ..models.sandbox_create_request_resources import SandboxCreateRequestResources
    from ..models.sandbox_create_request_source import SandboxCreateRequestSource


T = TypeVar("T", bound="SandboxCreateRequest")


@_attrs_define
class SandboxCreateRequest:
    """Request body for creating an ephemeral sandbox.

    Attributes:
        runtime (None | str | Unset): Runtime image. `node22` is available today; other values are rolling
            out and fail placement until their images ship. Example: node22.
        resources (SandboxCreateRequestResources | Unset): Resource shape. Defaults: 1 vCPU, 512 MB memory, 5 GB disk.
        timeout_ms (int | None | Unset): Hard lifetime in milliseconds (60000..86400000, default 300000). The
            sandbox also stops earlier at its idle timeout.
        ports (list[int] | None | Unset): Guest ports to expose.
        source (SandboxCreateRequestSource | Unset): `{type: "git", url, branch?}` clones a repository into the sandbox.
        env (SandboxCreateRequestEnv | Unset): Environment variables for the guest.
    """

    runtime: None | str | Unset = UNSET
    resources: SandboxCreateRequestResources | Unset = UNSET
    timeout_ms: int | None | Unset = UNSET
    ports: list[int] | None | Unset = UNSET
    source: SandboxCreateRequestSource | Unset = UNSET
    env: SandboxCreateRequestEnv | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        runtime: None | str | Unset
        if isinstance(self.runtime, Unset):
            runtime = UNSET
        else:
            runtime = self.runtime

        resources: dict[str, Any] | Unset = UNSET
        if not isinstance(self.resources, Unset):
            resources = self.resources.to_dict()

        timeout_ms: int | None | Unset
        if isinstance(self.timeout_ms, Unset):
            timeout_ms = UNSET
        else:
            timeout_ms = self.timeout_ms

        ports: list[int] | None | Unset
        if isinstance(self.ports, Unset):
            ports = UNSET
        elif isinstance(self.ports, list):
            ports = self.ports

        else:
            ports = self.ports

        source: dict[str, Any] | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source.to_dict()

        env: dict[str, Any] | Unset = UNSET
        if not isinstance(self.env, Unset):
            env = self.env.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if runtime is not UNSET:
            field_dict["runtime"] = runtime
        if resources is not UNSET:
            field_dict["resources"] = resources
        if timeout_ms is not UNSET:
            field_dict["timeout_ms"] = timeout_ms
        if ports is not UNSET:
            field_dict["ports"] = ports
        if source is not UNSET:
            field_dict["source"] = source
        if env is not UNSET:
            field_dict["env"] = env

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sandbox_create_request_env import SandboxCreateRequestEnv
        from ..models.sandbox_create_request_resources import SandboxCreateRequestResources
        from ..models.sandbox_create_request_source import SandboxCreateRequestSource

        d = dict(src_dict)

        def _parse_runtime(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("None | str | Unset", data)

        runtime = _parse_runtime(d.pop("runtime", UNSET))

        _resources = d.pop("resources", UNSET)
        resources: SandboxCreateRequestResources | Unset
        if isinstance(_resources, Unset):
            resources = UNSET
        else:
            resources = SandboxCreateRequestResources.from_dict(_resources)

        def _parse_timeout_ms(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("int | None | Unset", data)

        timeout_ms = _parse_timeout_ms(d.pop("timeout_ms", UNSET))

        def _parse_ports(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                ports_type_0 = cast("list[int]", data)

                return ports_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast("list[int] | None | Unset", data)

        ports = _parse_ports(d.pop("ports", UNSET))

        _source = d.pop("source", UNSET)
        source: SandboxCreateRequestSource | Unset
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = SandboxCreateRequestSource.from_dict(_source)

        _env = d.pop("env", UNSET)
        env: SandboxCreateRequestEnv | Unset
        if isinstance(_env, Unset):
            env = UNSET
        else:
            env = SandboxCreateRequestEnv.from_dict(_env)

        sandbox_create_request = cls(
            runtime=runtime,
            resources=resources,
            timeout_ms=timeout_ms,
            ports=ports,
            source=source,
            env=env,
        )

        sandbox_create_request.additional_properties = d
        return sandbox_create_request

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
