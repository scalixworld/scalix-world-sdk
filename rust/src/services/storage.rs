use serde_json::{json, Value};

use crate::{client::ScalixClient, error::Result};

/// Scalix Object Storage client.
pub struct StorageClient<'a> {
    client: &'a ScalixClient,
}

impl<'a> StorageClient<'a> {
    pub(crate) fn new(client: &'a ScalixClient) -> Self {
        Self { client }
    }

    /// List storage buckets (`GET /v1/storage/buckets`).
    pub async fn list_buckets(&self) -> Result<Value> {
        self.client.get("/v1/storage/buckets").await
    }

    /// Create a storage bucket (`POST /v1/storage/buckets`).
    pub async fn create_bucket(&self, name: &str, public: bool) -> Result<Value> {
        self.client
            .post("/v1/storage/buckets", &json!({ "name": name, "public": public }))
            .await
    }

    /// Delete a storage bucket (`DELETE /v1/storage/buckets/{name}`).
    pub async fn delete_bucket(&self, name: &str) -> Result<Value> {
        self.client
            .delete(&format!("/v1/storage/buckets/{name}"))
            .await
    }

    /// Generate a presigned URL (`POST /v1/storage/presign`).
    pub async fn presign(&self, bucket: &str, key: &str, method: &str, expires_in: u64) -> Result<Value> {
        self.client
            .post(
                "/v1/storage/presign",
                &json!({
                    "bucket": bucket,
                    "key": key,
                    "method": method,
                    "expires_in": expires_in
                }),
            )
            .await
    }
}
