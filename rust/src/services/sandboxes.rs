use serde_json::Value;

use crate::{client::ScalixClient, error::Result};

/// Scalix Sandboxes isolated microVM execution client (`/v1/sandboxes`).
pub struct SandboxesClient<'a> {
    client: &'a ScalixClient,
}

impl<'a> SandboxesClient<'a> {
    pub(crate) fn new(client: &'a ScalixClient) -> Self {
        Self { client }
    }

    pub async fn list(&self) -> Result<Value> {
        self.client.get("/v1/sandboxes").await
    }

    pub async fn create(&self, body: &Value) -> Result<Value> {
        self.client.post("/v1/sandboxes", body).await
    }

    pub async fn exec(&self, id: &str, body: &Value) -> Result<Value> {
        self.client
            .post(&format!("/v1/sandboxes/{id}/commands"), body)
            .await
    }

    pub async fn delete(&self, id: &str) -> Result<Value> {
        self.client.delete(&format!("/v1/sandboxes/{id}")).await
    }
}
