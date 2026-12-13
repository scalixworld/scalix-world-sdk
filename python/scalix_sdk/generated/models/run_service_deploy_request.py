from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.run_service_deploy_request_env_type_0 import RunServiceDeployRequestEnvType0
    from ..models.run_service_deploy_request_volumes_type_0 import (
        RunServiceDeployRequestVolumesType0,
    )


T = TypeVar("T", bound="RunServiceDeployRequest")


@_attrs_define
class RunServiceDeployRequest:
    """A Scalix Run service to deploy.

    Attributes:
        name (str): Service name, unique within the project. Example: api.
        image_ref (str): Container image to run. Example: registry.scalix.world/acme/api:1.4.0.
        port (int | None | Unset): Port the app listens on inside the instance. Default 8080. Example: 8080.
        env (None | RunServiceDeployRequestEnvType0 | Unset): Environment variables.
        memory_mb (int | None | Unset): Memory per instance in MB. Default 256, minimum 128. Example: 512.
        vcpus (int | None | Unset): vCPUs per instance. Default 1. Example: 1.
        min_instances (int | None | Unset): Minimum instances kept warm. Default 0 (scale to zero).
        max_instances (int | None | Unset): Maximum instances. Default 10. Example: 10.
        target_concurrency (int | None | Unset): Concurrent requests per instance before scaling out. Default 50.
            Example: 50.
        scale_down_delay_secs (int | None | Unset): Idle seconds before scaling in. Default 300. Example: 300.
        health_check_path (None | str | Unset): HTTP path for the readiness probe. Omit for the default check that the
            app is listening on `port`. Example: /healthz.
        timeout_secs (int | None | Unset): Per-request timeout in seconds. Default 300. Example: 300.
        rollout_strategy (None | str | Unset): `instant`, `health_gated` (default), or `canary`. Example: health_gated.
        volumes (None | RunServiceDeployRequestVolumesType0 | Unset): Persistent volumes. Attaching one pins the service
            to a single instance
            and the `instant` strategy.
    """

    name: str
    image_ref: str
    port: int | None | Unset = UNSET
    env: None | RunServiceDeployRequestEnvType0 | Unset = UNSET
    memory_mb: int | None | Unset = UNSET
    vcpus: int | None | Unset = UNSET
    min_instances: int | None | Unset = UNSET
    max_instances: int | None | Unset = UNSET
    target_concurrency: int | None | Unset = UNSET
    scale_down_delay_secs: int | None | Unset = UNSET
    health_check_path: None | str | Unset = UNSET
    timeout_secs: int | None | Unset = UNSET
    rollout_strategy: None | str | Unset = UNSET
    volumes: None | RunServiceDeployRequestVolumesType0 | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.run_service_deploy_request_env_type_0 import RunServiceDeployRequestEnvType0
        from ..models.run_service_deploy_request_volumes_type_0 import (
            RunServiceDeployRequestVolumesType0,
        )

        name = self.name

        image_ref = self.image_ref

        port: int | None | Unset
        if isinstance(self.port, Unset):
            port = UNSET
        else:
            port = self.port

        env: dict[str, Any] | None | Unset
        if isinstance(self.env, Unset):
            env = UNSET
        elif isinstance(self.env, RunServiceDeployRequestEnvType0):
            env = self.env.to_dict()
        else:
            env = self.env

        memory_mb: int | None | Unset
        if isinstance(self.memory_mb, Unset):
            memory_mb = UNSET
        else:
            memory_mb = self.memory_mb

        vcpus: int | None | Unset
        if isinstance(self.vcpus, Unset):
            vcpus = UNSET
        else:
            vcpus = self.vcpus

        min_instances: int | None | Unset
        if isinstance(self.min_instances, Unset):
            min_instances = UNSET
        else:
            min_instances = self.min_instances

        max_instances: int | None | Unset
        if isinstance(self.max_instances, Unset):
            max_instances = UNSET
        else:
            max_instances = self.max_instances

        target_concurrency: int | None | Unset
        if isinstance(self.target_concurrency, Unset):
            target_concurrency = UNSET
        else:
            target_concurrency = self.target_concurrency

        scale_down_delay_secs: int | None | Unset
        if isinstance(self.scale_down_delay_secs, Unset):
            scale_down_delay_secs = UNSET
        else:
            scale_down_delay_secs = self.scale_down_delay_secs

        health_check_path: None | str | Unset
        if isinstance(self.health_check_path, Unset):
            health_check_path = UNSET
        else:
            health_check_path = self.health_check_path

        timeout_secs: int | None | Unset
        if isinstance(self.timeout_secs, Unset):
            timeout_secs = UNSET
        else:
            timeout_secs = self.timeout_secs

        rollout_strategy: None | str | Unset
        if isinstance(self.rollout_strategy, Unset):
            rollout_strategy = UNSET
        else:
            rollout_strategy = self.rollout_strategy

        volumes: dict[str, Any] | None | Unset
        if isinstance(self.volumes, Unset):
            volumes = UNSET
        elif isinstance(self.volumes, RunServiceDeployRequestVolumesType0):
            volumes = self.volumes.to_dict()
        else:
            volumes = self.volumes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "image_ref": image_ref,
            }
        )
        if port is not UNSET:
            field_dict["port"] = port
        if env is not UNSET:
            field_dict["env"] = env
        if memory_mb is not UNSET:
            field_dict["memory_mb"] = memory_mb
        if vcpus is not UNSET:
            field_dict["vcpus"] = vcpus
        if min_instances is not UNSET:
            field_dict["min_instances"] = min_instances
        if max_instances is not UNSET:
            field_dict["max_instances"] = max_instances
        if target_concurrency is not UNSET:
            field_dict["target_concurrency"] = target_concurrency
        if scale_down_delay_secs is not UNSET:
            field_dict["scale_down_delay_secs"] = scale_down_delay_secs
        if health_check_path is not UNSET:
            field_dict["health_check_path"] = health_check_path
        if timeout_secs is not UNSET:
            field_dict["timeout_secs"] = timeout_secs
        if rollout_strategy is not UNSET:
            field_dict["rollout_strategy"] = rollout_strategy
        if volumes is not UNSET:
            field_dict["volumes"] = volumes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.run_service_deploy_request_env_type_0 import RunServiceDeployRequestEnvType0
        from ..models.run_service_deploy_request_volumes_type_0 import (
            RunServiceDeployRequestVolumesType0,
        )

        d = dict(src_dict)
        name = d.pop("name")

        image_ref = d.pop("image_ref")

        def _parse_port(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("int | None | Unset", data)

        port = _parse_port(d.pop("port", UNSET))

        def _parse_env(data: object) -> None | RunServiceDeployRequestEnvType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                env_type_0 = RunServiceDeployRequestEnvType0.from_dict(data)

                return env_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast("None | RunServiceDeployRequestEnvType0 | Unset", data)

        env = _parse_env(d.pop("env", UNSET))

        def _parse_memory_mb(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("int | None | Unset", data)

        memory_mb = _parse_memory_mb(d.pop("memory_mb", UNSET))

        def _parse_vcpus(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("int | None | Unset", data)

        vcpus = _parse_vcpus(d.pop("vcpus", UNSET))

        def _parse_min_instances(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("int | None | Unset", data)

        min_instances = _parse_min_instances(d.pop("min_instances", UNSET))

        def _parse_max_instances(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("int | None | Unset", data)

        max_instances = _parse_max_instances(d.pop("max_instances", UNSET))

        def _parse_target_concurrency(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("int | None | Unset", data)

        target_concurrency = _parse_target_concurrency(d.pop("target_concurrency", UNSET))

        def _parse_scale_down_delay_secs(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("int | None | Unset", data)

        scale_down_delay_secs = _parse_scale_down_delay_secs(d.pop("scale_down_delay_secs", UNSET))

        def _parse_health_check_path(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("None | str | Unset", data)

        health_check_path = _parse_health_check_path(d.pop("health_check_path", UNSET))

        def _parse_timeout_secs(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("int | None | Unset", data)

        timeout_secs = _parse_timeout_secs(d.pop("timeout_secs", UNSET))

        def _parse_rollout_strategy(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("None | str | Unset", data)

        rollout_strategy = _parse_rollout_strategy(d.pop("rollout_strategy", UNSET))

        def _parse_volumes(data: object) -> None | RunServiceDeployRequestVolumesType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                volumes_type_0 = RunServiceDeployRequestVolumesType0.from_dict(data)

                return volumes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast("None | RunServiceDeployRequestVolumesType0 | Unset", data)

        volumes = _parse_volumes(d.pop("volumes", UNSET))

        run_service_deploy_request = cls(
            name=name,
            image_ref=image_ref,
            port=port,
            env=env,
            memory_mb=memory_mb,
            vcpus=vcpus,
            min_instances=min_instances,
            max_instances=max_instances,
            target_concurrency=target_concurrency,
            scale_down_delay_secs=scale_down_delay_secs,
            health_check_path=health_check_path,
            timeout_secs=timeout_secs,
            rollout_strategy=rollout_strategy,
            volumes=volumes,
        )

        run_service_deploy_request.additional_properties = d
        return run_service_deploy_request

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
