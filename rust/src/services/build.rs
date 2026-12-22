use std::collections::HashMap;

use serde::Serialize;
use serde_json::{json, Value};

use crate::{client::ScalixClient, error::Result};

#[derive(Debug, Clone, Serialize)]
pub struct CreateBuildRequest {
    pub source_type: String,
    pub source_url: String,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub source_ref: Option<String>,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub dockerfile_path: Option<String>,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub image_tag: Option<String>,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub build_args: Option<HashMap<String, String>>,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub timeout_seconds: Option<u32>,
}

/// Scalix Build container builder client.
pub struct BuildClient<'a> {
    client: &'a ScalixClient,
}

impl<'a> BuildClient<'a> {
    pub(crate) fn new(client: &'a ScalixClient) -> Self {
        Self { client }
    }

    /// List builds (`GET /v1/build`).
    pub async fn list(&self) -> Result<Value> {
        self.client.get("/v1/build").await
    }

    /// Start a new container image build (`POST /v1/build`).
    pub async fn create(&self, req: &CreateBuildRequest) -> Result<Value> {
        self.client.post("/v1/build", req).await
    }

    /// Get build status (`GET /v1/build/{id}`).
    pub async fn get(&self, build_id: &str) -> Result<Value> {
        self.client.get(&format!("/v1/build/{build_id}")).await
    }

    /// Fetch build logs (`GET /v1/build/{id}/logs`).
    pub async fn logs(&self, build_id: &str) -> Result<Value> {
        self.client.get(&format!("/v1/build/{build_id}/logs")).await
    }

    /// Cancel an in-progress build (`POST /v1/build/{id}/cancel`).
    pub async fn cancel(&self, build_id: &str) -> Result<Value> {
        self.client
            .post(&format!("/v1/build/{build_id}/cancel"), &json!({}))
            .await
    }
}
