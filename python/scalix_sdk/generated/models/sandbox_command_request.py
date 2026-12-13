from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.sandbox_command_request_env import SandboxCommandRequestEnv


T = TypeVar("T", bound="SandboxCommandRequest")


@_attrs_define
class SandboxCommandRequest:
    """Request body for running a command inside a sandbox.

    Attributes:
        cmd (str):  Example: node.
        args (list[str] | None | Unset):
        cwd (None | str | Unset): Working directory inside the guest.
        env (SandboxCommandRequestEnv | Unset):
        detached (bool | None | Unset): Run without waiting for completion.
    """

    cmd: str
    args: list[str] | None | Unset = UNSET
    cwd: None | str | Unset = UNSET
    env: SandboxCommandRequestEnv | Unset = UNSET
    detached: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cmd = self.cmd

        args: list[str] | None | Unset
        if isinstance(self.args, Unset):
            args = UNSET
        elif isinstance(self.args, list):
            args = self.args

        else:
            args = self.args

        cwd: None | str | Unset
        if isinstance(self.cwd, Unset):
            cwd = UNSET
        else:
            cwd = self.cwd

        env: dict[str, Any] | Unset = UNSET
        if not isinstance(self.env, Unset):
            env = self.env.to_dict()

        detached: bool | None | Unset
        if isinstance(self.detached, Unset):
            detached = UNSET
        else:
            detached = self.detached

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "cmd": cmd,
            }
        )
        if args is not UNSET:
            field_dict["args"] = args
        if cwd is not UNSET:
            field_dict["cwd"] = cwd
        if env is not UNSET:
            field_dict["env"] = env
        if detached is not UNSET:
            field_dict["detached"] = detached

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sandbox_command_request_env import SandboxCommandRequestEnv

        d = dict(src_dict)
        cmd = d.pop("cmd")

        def _parse_args(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                args_type_0 = cast("list[str]", data)

                return args_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast("list[str] | None | Unset", data)

        args = _parse_args(d.pop("args", UNSET))

        def _parse_cwd(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("None | str | Unset", data)

        cwd = _parse_cwd(d.pop("cwd", UNSET))

        _env = d.pop("env", UNSET)
        env: SandboxCommandRequestEnv | Unset
        if isinstance(_env, Unset):
            env = UNSET
        else:
            env = SandboxCommandRequestEnv.from_dict(_env)

        def _parse_detached(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("bool | None | Unset", data)

        detached = _parse_detached(d.pop("detached", UNSET))

        sandbox_command_request = cls(
            cmd=cmd,
            args=args,
            cwd=cwd,
            env=env,
            detached=detached,
        )

        sandbox_command_request.additional_properties = d
        return sandbox_command_request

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
