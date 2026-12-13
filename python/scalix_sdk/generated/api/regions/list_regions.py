from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.region_catalog import RegionCatalog
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/regions",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | RegionCatalog | None:
    if response.status_code == 200:
        response_200 = RegionCatalog.from_dict(response.json())

        return response_200

    if response.status_code == 500:
        response_500 = ErrorResponse.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorResponse | RegionCatalog]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[ErrorResponse | RegionCatalog]:
    """List the live region catalog.

     Unauthenticated, read-only fleet topology: canonical region ids, status,
    datacenter metadata (location, jurisdictions, ingress facts, service
    capabilities) and aggregate node capacity. Backed by the `datacenters`
    registry — onboarding a region is a DB insert, not a code change.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | RegionCatalog]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
) -> ErrorResponse | RegionCatalog | None:
    """List the live region catalog.

     Unauthenticated, read-only fleet topology: canonical region ids, status,
    datacenter metadata (location, jurisdictions, ingress facts, service
    capabilities) and aggregate node capacity. Backed by the `datacenters`
    registry — onboarding a region is a DB insert, not a code change.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | RegionCatalog
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
) -> Response[ErrorResponse | RegionCatalog]:
    """List the live region catalog.

     Unauthenticated, read-only fleet topology: canonical region ids, status,
    datacenter metadata (location, jurisdictions, ingress facts, service
    capabilities) and aggregate node capacity. Backed by the `datacenters`
    registry — onboarding a region is a DB insert, not a code change.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | RegionCatalog]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
) -> ErrorResponse | RegionCatalog | None:
    """List the live region catalog.

     Unauthenticated, read-only fleet topology: canonical region ids, status,
    datacenter metadata (location, jurisdictions, ingress facts, service
    capabilities) and aggregate node capacity. Backed by the `datacenters`
    registry — onboarding a region is a DB insert, not a code change.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | RegionCatalog
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
