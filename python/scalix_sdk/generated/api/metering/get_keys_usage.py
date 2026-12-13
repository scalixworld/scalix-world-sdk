from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.keys_usage_response import KeysUsageResponse
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/usage/keys",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | KeysUsageResponse | None:
    if response.status_code == 200:
        response_200 = KeysUsageResponse.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ErrorResponse.from_dict(response.json())

        return response_403

    if response.status_code == 500:
        response_500 = ErrorResponse.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorResponse | KeysUsageResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[ErrorResponse | KeysUsageResponse]:
    r"""List the org's API keys with their IAM-tracked metadata.

     XW-63: this is METADATA-ONLY — it returns each of the organization's API keys
    with the authoritative metadata IAM holds (id, name, non-secret prefix,
    `last_used_at`). Per-key *request counts* are NOT tracked: metering is keyed
    by org/project (see docs/IDENTITY.md), not by individual key, so there is no
    honest per-key total to return. The previous OpenAPI summary claimed
    \"per-API-key request counts for the current month\" while the body carried no
    counts — the description is corrected to match what is actually served.
    Response fields are unchanged (published surface). Org/project usage totals
    live at `/v1/usage/{id}`. Requires the `metering:read` scope.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | KeysUsageResponse]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
) -> ErrorResponse | KeysUsageResponse | None:
    r"""List the org's API keys with their IAM-tracked metadata.

     XW-63: this is METADATA-ONLY — it returns each of the organization's API keys
    with the authoritative metadata IAM holds (id, name, non-secret prefix,
    `last_used_at`). Per-key *request counts* are NOT tracked: metering is keyed
    by org/project (see docs/IDENTITY.md), not by individual key, so there is no
    honest per-key total to return. The previous OpenAPI summary claimed
    \"per-API-key request counts for the current month\" while the body carried no
    counts — the description is corrected to match what is actually served.
    Response fields are unchanged (published surface). Org/project usage totals
    live at `/v1/usage/{id}`. Requires the `metering:read` scope.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | KeysUsageResponse
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[ErrorResponse | KeysUsageResponse]:
    r"""List the org's API keys with their IAM-tracked metadata.

     XW-63: this is METADATA-ONLY — it returns each of the organization's API keys
    with the authoritative metadata IAM holds (id, name, non-secret prefix,
    `last_used_at`). Per-key *request counts* are NOT tracked: metering is keyed
    by org/project (see docs/IDENTITY.md), not by individual key, so there is no
    honest per-key total to return. The previous OpenAPI summary claimed
    \"per-API-key request counts for the current month\" while the body carried no
    counts — the description is corrected to match what is actually served.
    Response fields are unchanged (published surface). Org/project usage totals
    live at `/v1/usage/{id}`. Requires the `metering:read` scope.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | KeysUsageResponse]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
) -> ErrorResponse | KeysUsageResponse | None:
    r"""List the org's API keys with their IAM-tracked metadata.

     XW-63: this is METADATA-ONLY — it returns each of the organization's API keys
    with the authoritative metadata IAM holds (id, name, non-secret prefix,
    `last_used_at`). Per-key *request counts* are NOT tracked: metering is keyed
    by org/project (see docs/IDENTITY.md), not by individual key, so there is no
    honest per-key total to return. The previous OpenAPI summary claimed
    \"per-API-key request counts for the current month\" while the body carried no
    counts — the description is corrected to match what is actually served.
    Response fields are unchanged (published surface). Org/project usage totals
    live at `/v1/usage/{id}`. Requires the `metering:read` scope.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | KeysUsageResponse
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
