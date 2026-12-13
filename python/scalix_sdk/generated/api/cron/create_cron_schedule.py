from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.cron_schedule_create_request import CronScheduleCreateRequest
from ...models.error_response import ErrorResponse
from ...types import Response


def _get_kwargs(
    *,
    body: CronScheduleCreateRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/cron/schedules",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | ErrorResponse | None:
    if response.status_code == 201:
        response_201 = cast("Any", None)
        return response_201

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 500:
        response_500 = ErrorResponse.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CronScheduleCreateRequest,
) -> Response[Any | ErrorResponse]:
    """Create a cron schedule.

     Creates a new scheduled job.

    Args:
        body (CronScheduleCreateRequest): Create a scheduled job. `action_type` + `action_config`
            are a PAIR — the
            config keys are validated per type (audit 2026-10-21: this body was a
            bare `object` in the contract and the shipped CLI posted the wrong key,
            so every CLI create 400'd). Mirrors platform-services
            `cron::api::CreateScheduleRequest`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ErrorResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: CronScheduleCreateRequest,
) -> Any | ErrorResponse | None:
    """Create a cron schedule.

     Creates a new scheduled job.

    Args:
        body (CronScheduleCreateRequest): Create a scheduled job. `action_type` + `action_config`
            are a PAIR — the
            config keys are validated per type (audit 2026-10-21: this body was a
            bare `object` in the contract and the shipped CLI posted the wrong key,
            so every CLI create 400'd). Mirrors platform-services
            `cron::api::CreateScheduleRequest`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ErrorResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CronScheduleCreateRequest,
) -> Response[Any | ErrorResponse]:
    """Create a cron schedule.

     Creates a new scheduled job.

    Args:
        body (CronScheduleCreateRequest): Create a scheduled job. `action_type` + `action_config`
            are a PAIR — the
            config keys are validated per type (audit 2026-10-21: this body was a
            bare `object` in the contract and the shipped CLI posted the wrong key,
            so every CLI create 400'd). Mirrors platform-services
            `cron::api::CreateScheduleRequest`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ErrorResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: CronScheduleCreateRequest,
) -> Any | ErrorResponse | None:
    """Create a cron schedule.

     Creates a new scheduled job.

    Args:
        body (CronScheduleCreateRequest): Create a scheduled job. `action_type` + `action_config`
            are a PAIR — the
            config keys are validated per type (audit 2026-10-21: this body was a
            bare `object` in the contract and the shipped CLI posted the wrong key,
            so every CLI create 400'd). Mirrors platform-services
            `cron::api::CreateScheduleRequest`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
