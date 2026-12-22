use std::collections::HashMap;

use serde::Serialize;
use serde_json::{json, Value};

use crate::{client::ScalixClient, error::Result};

#[derive(Debug, Clone, Serialize)]
pub struct DeployServiceRequest {
    pub name: String,
    pub image: String,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub port: Option<u16>,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub min_instances: Option<u32>,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub max_instances: Option<u32>,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub env: Option<HashMap<String, String>>,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub region: Option<String>,
}

/// Scalix Run managed container service client.
pub struct RunClient<'a> {
    client: &'a ScalixClient,
}

impl<'a> RunClient<'a> {
    pub(crate) fn new(client: &'a ScalixClient) -> Self {
        Self { client }
    }

    /// List deployed Run services (`GET /v1/run/services`).
    pub async fn list(&self) -> Result<Value> {
        self.client.get("/v1/run/services").await
    }

    /// Deploy or update a Run service (`POST /v1/run/services`).
    pub async fn deploy(&self, req: &DeployServiceRequest) -> Result<Value> {
        self.client.post("/v1/run/services", req).await
    }

    /// Fetch a Run service by ID (`GET /v1/run/services/{id}`).
    pub async fn get(&self, service_id: &str) -> Result<Value> {
        self.client
            .get(&format!("/v1/run/services/{service_id}"))
            .await
    }

    /// List revisions for a Run service (`GET /v1/run/services/{id}/revisions`).
    pub async fn revisions(&self, service_id: &str) -> Result<Value> {
        self.client
            .get(&format!("/v1/run/services/{service_id}/revisions"))
            .await
    }

    /// Roll back a Run service to a previous revision (`POST /v1/run/services/{id}/rollback`).
    pub async fn rollback(&self, service_id: &str, revision: Option<u32>) -> Result<Value> {
        let body = match revision {
            Some(rev) => json!({ "revision": rev }),
            None => json!({}),
        };
        self.client
            .post(&format!("/v1/run/services/{service_id}/rollback"), &body)
            .await
    }

    /// Delete a Run service (`DELETE /v1/run/services/{id}`).
    pub async fn delete(&self, service_id: &str) -> Result<Value> {
        self.client
            .delete(&format!("/v1/run/services/{service_id}"))
            .await
    }
}
