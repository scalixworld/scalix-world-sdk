use std::time::Duration;

use reqwest::{header, Client, Method};
use serde::{de::DeserializeOwned, Serialize};
use serde_json::Value;

use crate::error::{Result, ScalixError};
use crate::services::{
    ai::AiClient, build::BuildClient, computers::ComputersClient, cron::CronClient, db::DbClient,
    domains::DomainsClient, events::EventsClient, functions::FunctionsClient,
    integrations::IntegrationsClient, kv::KvClient, run::RunClient, sandboxes::SandboxesClient,
    storage::StorageClient,
};

pub const DEFAULT_BASE_URL: &str = "https://api.scalix.world";

/// Configuration for [`ScalixClient`].
#[derive(Debug, Clone)]
pub struct ClientConfig {
    pub api_key: String,
    pub base_url: String,
    pub timeout: Duration,
}

impl ClientConfig {
    pub fn new(api_key: impl Into<String>) -> Self {
        Self {
            api_key: api_key.into(),
            base_url: DEFAULT_BASE_URL.to_string(),
            timeout: Duration::from_secs(60),
        }
    }

    pub fn with_base_url(mut self, base_url: impl Into<String>) -> Self {
        self.base_url = base_url.into();
        self
    }

    pub fn with_timeout(mut self, timeout: Duration) -> Self {
        self.timeout = timeout;
        self
    }
}

/// Async client for the Scalix Cloud platform API.
#[derive(Debug, Clone)]
pub struct ScalixClient {
    http: Client,
    base_url: String,
}

impl ScalixClient {
    /// Create a client using `SCALIX_API_KEY` (fallback: `SCALIX_TOKEN`) and optional `SCALIX_API_URL`.
    pub fn from_env() -> Result<Self> {
        let api_key = std::env::var("SCALIX_API_KEY")
            .or_else(|_| std::env::var("SCALIX_TOKEN"))
            .map_err(|_| ScalixError::MissingApiKey)?;
        if api_key.trim().is_empty() {
            return Err(ScalixError::MissingApiKey);
        }
        let base_url = std::env::var("SCALIX_API_URL").unwrap_or_else(|_| DEFAULT_BASE_URL.into());
        Self::with_config(ClientConfig::new(api_key).with_base_url(base_url))
    }

    /// Create a client with an explicit API key against `https://api.scalix.world`.
    pub fn new(api_key: impl Into<String>) -> Result<Self> {
        Self::with_config(ClientConfig::new(api_key))
    }

    /// Create a client with custom [`ClientConfig`].
    pub fn with_config(config: ClientConfig) -> Result<Self> {
        if config.api_key.trim().is_empty() {
            return Err(ScalixError::MissingApiKey);
        }
        let trimmed_base = config.base_url.trim_end_matches('/').to_string();
        if !trimmed_base.starts_with("http://") && !trimmed_base.starts_with("https://") {
            return Err(ScalixError::InvalidBaseUrl(trimmed_base));
        }

        let mut headers = header::HeaderMap::new();
        let auth_val = header::HeaderValue::from_str(&format!("Bearer {}", config.api_key.trim()))
            .map_err(|_| ScalixError::MissingApiKey)?;
        headers.insert(header::AUTHORIZATION, auth_val);

        let http = Client::builder()
            .default_headers(headers)
            .user_agent(concat!("scalix-sdk-rust/", env!("CARGO_PKG_VERSION")))
            .timeout(config.timeout)
            .build()?;

        Ok(Self {
            http,
            base_url: trimmed_base,
        })
    }

    /// Capability discovery for the authenticated API key (`GET /v1/me`).
    pub async fn me(&self) -> Result<Value> {
        self.get("/v1/me").await
    }

    pub fn db(&self) -> DbClient<'_> {
        DbClient::new(self)
    }

    pub fn ai(&self) -> AiClient<'_> {
        AiClient::new(self)
    }

    pub fn run(&self) -> RunClient<'_> {
        RunClient::new(self)
    }

    pub fn build(&self) -> BuildClient<'_> {
        BuildClient::new(self)
    }

    pub fn functions(&self) -> FunctionsClient<'_> {
        FunctionsClient::new(self)
    }

    pub fn kv(&self) -> KvClient<'_> {
        KvClient::new(self)
    }

    pub fn storage(&self) -> StorageClient<'_> {
        StorageClient::new(self)
    }

    pub fn domains(&self) -> DomainsClient<'_> {
        DomainsClient::new(self)
    }

    pub fn integrations(&self) -> IntegrationsClient<'_> {
        IntegrationsClient::new(self)
    }

    pub fn computers(&self) -> ComputersClient<'_> {
        ComputersClient::new(self)
    }

    pub fn sandboxes(&self) -> SandboxesClient<'_> {
        SandboxesClient::new(self)
    }

    pub fn events(&self) -> EventsClient<'_> {
        EventsClient::new(self)
    }

    pub fn cron(&self) -> CronClient<'_> {
        CronClient::new(self)
    }

    pub(crate) async fn get<T: DeserializeOwned>(&self, path: &str) -> Result<T> {
        self.request::<(), T>(Method::GET, path, None).await
    }

    pub(crate) async fn post<B: Serialize, T: DeserializeOwned>(
        &self,
        path: &str,
        body: &B,
    ) -> Result<T> {
        self.request(Method::POST, path, Some(body)).await
    }

    pub(crate) async fn delete<T: DeserializeOwned>(&self, path: &str) -> Result<T> {
        self.request::<(), T>(Method::DELETE, path, None).await
    }

    async fn request<B: Serialize, T: DeserializeOwned>(
        &self,
        method: Method,
        path: &str,
        body: Option<&B>,
    ) -> Result<T> {
        let url = format!("{}{}", self.base_url, path);
        let mut req = self.http.request(method, &url);
        if let Some(payload) = body {
            req = req.json(payload);
        }
        let resp = req.send().await?;
        let status = resp.status();
        let text = resp.text().await?;
        if !status.is_success() {
            return Err(ScalixError::from_response(status.as_u16(), &text));
        }
        if text.trim().is_empty() {
            return Ok(serde_json::from_str("null")?);
        }
        Ok(serde_json::from_str(&text)?)
    }
}
