use serde::Serialize;
use serde_json::Value;

use crate::{client::ScalixClient, error::Result};

#[derive(Debug, Clone, Serialize)]
pub struct CreateIntegrationRequest {
    pub provider: String,
    pub repo_url: String,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub branch_filter: Option<String>,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub auto_build: Option<bool>,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub auto_deploy: Option<bool>,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub service_id: Option<String>,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub preview_enabled: Option<bool>,
}

/// Automated Git-triggered CI/CD integrations client (`/v1/integrations`).
pub struct IntegrationsClient<'a> {
    client: &'a ScalixClient,
}

impl<'a> IntegrationsClient<'a> {
    pub(crate) fn new(client: &'a ScalixClient) -> Self {
        Self { client }
    }

    pub async fn list(&self) -> Result<Value> {
        self.client.get("/v1/integrations").await
    }

    pub async fn create(&self, req: &CreateIntegrationRequest) -> Result<Value> {
        self.client.post("/v1/integrations", req).await
    }

    pub async fn github_repos(&self) -> Result<Value> {
        self.client.get("/v1/integrations/github/repos").await
    }

    pub async fn delete(&self, integration_id: &str) -> Result<Value> {
        self.client
            .delete(&format!("/v1/integrations/{integration_id}"))
            .await
    }
}
