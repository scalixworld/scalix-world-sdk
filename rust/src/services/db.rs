use serde::Serialize;
use serde_json::{json, Value};

use crate::{client::ScalixClient, error::Result};

#[derive(Debug, Clone, Serialize)]
pub struct CreateDatabaseRequest {
    pub name: String,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub pg_version: Option<String>,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub isolation: Option<String>,
}

/// ScalixNova serverless PostgreSQL client.
pub struct DbClient<'a> {
    client: &'a ScalixClient,
}

impl<'a> DbClient<'a> {
    pub(crate) fn new(client: &'a ScalixClient) -> Self {
        Self { client }
    }

    /// Execute a SQL query (`POST /api/v1/sql`).
    pub async fn query(&self, sql: &str, params: Option<Vec<Value>>) -> Result<Value> {
        let mut body = json!({ "sql": sql });
        if let Some(p) = params {
            body["params"] = Value::Array(p);
        }
        self.client.post("/api/v1/sql", &body).await
    }

    /// List ScalixNova databases (`GET /v1/databases`).
    pub async fn list(&self) -> Result<Value> {
        self.client.get("/v1/databases").await
    }

    /// Provision a new ScalixNova database (`POST /v1/databases`).
    pub async fn create(&self, req: &CreateDatabaseRequest) -> Result<Value> {
        self.client.post("/v1/databases", req).await
    }

    /// Fetch database metadata by ID (`GET /v1/databases/{id}`).
    pub async fn get(&self, id: &str) -> Result<Value> {
        self.client.get(&format!("/v1/databases/{id}")).await
    }

    /// Delete a database by ID (`DELETE /v1/databases/{id}`).
    pub async fn delete(&self, id: &str) -> Result<Value> {
        self.client.delete(&format!("/v1/databases/{id}")).await
    }
}
