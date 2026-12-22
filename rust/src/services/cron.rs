use serde_json::{json, Value};

use crate::{client::ScalixClient, error::Result};

/// Scalix Cron scheduled jobs client (`/v1/cron/schedules`).
pub struct CronClient<'a> {
    client: &'a ScalixClient,
}

impl<'a> CronClient<'a> {
    pub(crate) fn new(client: &'a ScalixClient) -> Self {
        Self { client }
    }

    pub async fn list(&self) -> Result<Value> {
        self.client.get("/v1/cron/schedules").await
    }

    pub async fn create(&self, body: &Value) -> Result<Value> {
        self.client.post("/v1/cron/schedules", body).await
    }

    pub async fn trigger(&self, schedule_id: &str) -> Result<Value> {
        self.client
            .post(&format!("/v1/cron/schedules/{schedule_id}/trigger"), &json!({}))
            .await
    }

    pub async fn delete(&self, schedule_id: &str) -> Result<Value> {
        self.client
            .delete(&format!("/v1/cron/schedules/{schedule_id}"))
            .await
    }
}
