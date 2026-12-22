use serde_json::{json, Value};

use crate::{client::ScalixClient, error::Result};

/// Scalix Events pub/sub client (`/v1/events`).
pub struct EventsClient<'a> {
    client: &'a ScalixClient,
}

impl<'a> EventsClient<'a> {
    pub(crate) fn new(client: &'a ScalixClient) -> Self {
        Self { client }
    }

    pub async fn list_topics(&self) -> Result<Value> {
        self.client.get("/v1/events/topics").await
    }

    pub async fn create_topic(&self, name: &str) -> Result<Value> {
        self.client
            .post("/v1/events/topics", &json!({ "name": name }))
            .await
    }

    pub async fn publish(&self, topic_id: &str, payload: &Value) -> Result<Value> {
        self.client
            .post(&format!("/v1/events/topics/{topic_id}/publish"), payload)
            .await
    }
}
