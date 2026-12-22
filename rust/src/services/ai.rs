use serde::{Deserialize, Serialize};
use serde_json::Value;

use crate::{client::ScalixClient, error::Result};

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct ChatMessage {
    pub role: String,
    pub content: String,
}

impl ChatMessage {
    pub fn system(content: impl Into<String>) -> Self {
        Self {
            role: "system".into(),
            content: content.into(),
        }
    }

    pub fn user(content: impl Into<String>) -> Self {
        Self {
            role: "user".into(),
            content: content.into(),
        }
    }

    pub fn assistant(content: impl Into<String>) -> Self {
        Self {
            role: "assistant".into(),
            content: content.into(),
        }
    }
}

#[derive(Debug, Clone, Serialize)]
pub struct ChatCompletionRequest {
    pub model: String,
    pub messages: Vec<ChatMessage>,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub temperature: Option<f32>,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub max_tokens: Option<u32>,
}

#[derive(Debug, Clone, Deserialize)]
pub struct ChatCompletionResponse {
    pub id: Option<String>,
    pub model: Option<String>,
    #[serde(default)]
    pub choices: Vec<ChatChoice>,
    pub usage: Option<Value>,
}

impl ChatCompletionResponse {
    pub fn first_text(&self) -> Option<&str> {
        self.choices
            .first()
            .and_then(|c| c.message.content.as_deref())
    }
}

#[derive(Debug, Clone, Deserialize)]
pub struct ChatChoice {
    pub index: Option<u32>,
    pub message: ChatChoiceMessage,
    pub finish_reason: Option<String>,
}

#[derive(Debug, Clone, Deserialize)]
pub struct ChatChoiceMessage {
    pub role: Option<String>,
    pub content: Option<String>,
}

#[derive(Debug, Clone, Serialize)]
pub struct EmbeddingRequest {
    pub model: String,
    pub input: Vec<String>,
}

/// Scalix AI OpenAI-compatible inference client.
pub struct AiClient<'a> {
    client: &'a ScalixClient,
}

impl<'a> AiClient<'a> {
    pub(crate) fn new(client: &'a ScalixClient) -> Self {
        Self { client }
    }

    /// List available AI models (`GET /v1/ai/models`).
    pub async fn models(&self) -> Result<Value> {
        self.client.get("/v1/ai/models").await
    }

    /// Run a chat completion (`POST /v1/ai/chat/completions`).
    pub async fn chat(
        &self,
        model: impl Into<String>,
        messages: Vec<ChatMessage>,
    ) -> Result<ChatCompletionResponse> {
        let req = ChatCompletionRequest {
            model: model.into(),
            messages,
            temperature: None,
            max_tokens: None,
        };
        self.chat_completions(&req).await
    }

    /// Run a chat completion with full options (`POST /v1/ai/chat/completions`).
    pub async fn chat_completions(
        &self,
        req: &ChatCompletionRequest,
    ) -> Result<ChatCompletionResponse> {
        self.client.post("/v1/ai/chat/completions", req).await
    }

    /// Generate vector embeddings (`POST /v1/ai/embeddings`).
    pub async fn embeddings(&self, req: &EmbeddingRequest) -> Result<Value> {
        self.client.post("/v1/ai/embeddings", req).await
    }
}
