use serde_json::{json, Value};

use crate::{client::ScalixClient, error::Result};

/// Scalix KV store client.
pub struct KvClient<'a> {
    client: &'a ScalixClient,
}

impl<'a> KvClient<'a> {
    pub(crate) fn new(client: &'a ScalixClient) -> Self {
        Self { client }
    }

    /// Get a key (`POST /v1/kv/get`).
    pub async fn get(&self, key: &str) -> Result<Value> {
        self.client.post("/v1/kv/get", &json!({ "key": key })).await
    }

    /// Set a key with an optional TTL in seconds (`POST /v1/kv/set`).
    pub async fn set(&self, key: &str, value: impl Into<Value>, ttl_seconds: Option<u64>) -> Result<Value> {
        let mut body = json!({ "key": key, "value": value.into() });
        if let Some(ttl) = ttl_seconds {
            body["ttl"] = json!(ttl);
        }
        self.client.post("/v1/kv/set", &body).await
    }

    /// Delete a key (`POST /v1/kv/del`).
    pub async fn delete(&self, key: &str) -> Result<Value> {
        self.client.post("/v1/kv/del", &json!({ "key": key })).await
    }

    /// List keys matching a prefix/pattern (`POST /v1/kv/keys`).
    pub async fn keys(&self, pattern: Option<&str>) -> Result<Value> {
        let body = match pattern {
            Some(p) => json!({ "pattern": p }),
            None => json!({ "pattern": "*" }),
        };
        self.client.post("/v1/kv/keys", &body).await
    }
}
