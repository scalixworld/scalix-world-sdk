use serde_json::{json, Value};

use crate::{client::ScalixClient, error::Result};

/// Scalix Computers persistent Linux machines client (`/v1/computers`).
pub struct ComputersClient<'a> {
    client: &'a ScalixClient,
}

impl<'a> ComputersClient<'a> {
    pub(crate) fn new(client: &'a ScalixClient) -> Self {
        Self { client }
    }

    pub async fn list(&self) -> Result<Value> {
        self.client.get("/v1/computers").await
    }

    pub async fn create(&self, body: &Value) -> Result<Value> {
        self.client.post("/v1/computers", body).await
    }

    pub async fn get(&self, id: &str) -> Result<Value> {
        self.client.get(&format!("/v1/computers/{id}")).await
    }

    pub async fn exec(&self, id: &str, command: &str) -> Result<Value> {
        self.client
            .post(&format!("/v1/computers/{id}/exec"), &json!({ "command": command }))
            .await
    }

    pub async fn start(&self, id: &str) -> Result<Value> {
        self.client
            .post(&format!("/v1/computers/{id}/start"), &json!({}))
            .await
    }

    pub async fn stop(&self, id: &str) -> Result<Value> {
        self.client
            .post(&format!("/v1/computers/{id}/stop"), &json!({}))
            .await
    }

    pub async fn delete(&self, id: &str) -> Result<Value> {
        self.client.delete(&format!("/v1/computers/{id}")).await
    }
}
