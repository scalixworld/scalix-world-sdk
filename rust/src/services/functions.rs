use serde_json::Value;

use crate::{client::ScalixClient, error::Result};

/// Scalix Functions serverless client.
pub struct FunctionsClient<'a> {
    client: &'a ScalixClient,
}

impl<'a> FunctionsClient<'a> {
    pub(crate) fn new(client: &'a ScalixClient) -> Self {
        Self { client }
    }

    /// List functions (`GET /v1/functions`).
    pub async fn list(&self) -> Result<Value> {
        self.client.get("/v1/functions").await
    }

    /// Invoke a function (`POST /v1/functions/{id}/invoke`).
    pub async fn invoke(&self, function_id: &str, payload: &Value) -> Result<Value> {
        self.client
            .post(&format!("/v1/functions/{function_id}/invoke"), payload)
            .await
    }

    /// Delete a function (`DELETE /v1/functions/{id}`).
    pub async fn delete(&self, function_id: &str) -> Result<Value> {
        self.client
            .delete(&format!("/v1/functions/{function_id}"))
            .await
    }
}
