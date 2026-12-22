use serde_json::{json, Value};

use crate::{client::ScalixClient, error::Result};

/// Scalix custom domains & SSL client.
pub struct DomainsClient<'a> {
    client: &'a ScalixClient,
}

impl<'a> DomainsClient<'a> {
    pub(crate) fn new(client: &'a ScalixClient) -> Self {
        Self { client }
    }

    /// List custom domains (`GET /v1/domains`).
    pub async fn list(&self) -> Result<Value> {
        self.client.get("/v1/domains").await
    }

    /// Add a custom domain (`POST /v1/domains`).
    pub async fn add(&self, domain: &str) -> Result<Value> {
        self.client
            .post("/v1/domains", &json!({ "domain": domain }))
            .await
    }

    /// Trigger DNS verification & SSL provisioning (`POST /v1/domains/{id}/verify`).
    pub async fn verify(&self, domain_id: &str) -> Result<Value> {
        self.client
            .post(&format!("/v1/domains/{domain_id}/verify"), &json!({}))
            .await
    }

    /// Delete a custom domain (`DELETE /v1/domains/{id}`).
    pub async fn delete(&self, domain_id: &str) -> Result<Value> {
        self.client
            .delete(&format!("/v1/domains/{domain_id}"))
            .await
    }
}
