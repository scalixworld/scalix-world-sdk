use thiserror::Error;

pub type Result<T> = std::result::Result<T, ScalixError>;

/// Errors returned by [`crate::ScalixClient`].
#[derive(Debug, Error)]
pub enum ScalixError {
    #[error("missing Scalix API key: set SCALIX_API_KEY (or SCALIX_TOKEN) or pass a key explicitly")]
    MissingApiKey,

    #[error("invalid base URL: {0}")]
    InvalidBaseUrl(String),

    #[error("authentication failed (HTTP 401): {message}")]
    Unauthorized {
        message: String,
        request_id: Option<String>,
    },

    #[error("account billing unfunded or read-only (HTTP 402): {message}")]
    BillingUnfunded {
        message: String,
        request_id: Option<String>,
    },

    #[error("permission denied (HTTP 403): {message}")]
    Forbidden {
        message: String,
        request_id: Option<String>,
    },

    #[error("resource not found (HTTP 404): {message}")]
    NotFound {
        message: String,
        request_id: Option<String>,
    },

    #[error("rate limited (HTTP 429): {message}")]
    RateLimited {
        message: String,
        request_id: Option<String>,
    },

    #[error("Scalix API error (HTTP {status}{}): {message}", code.as_deref().map(|c| format!(" {c}")).unwrap_or_default())]
    Api {
        status: u16,
        code: Option<String>,
        message: String,
        request_id: Option<String>,
    },

    #[error("HTTP transport error: {0}")]
    Http(#[from] reqwest::Error),

    #[error("JSON serialization error: {0}")]
    Json(#[from] serde_json::Error),
}

impl ScalixError {
    pub(crate) fn from_response(status: u16, body: &str) -> Self {
        let parsed = serde_json::from_str::<serde_json::Value>(body).ok();
        let message = parsed
            .as_ref()
            .and_then(|v| {
                v.get("error")
                    .and_then(|e| e.as_str().or_else(|| e.get("message").and_then(|m| m.as_str())))
                    .or_else(|| v.get("message").and_then(|m| m.as_str()))
            })
            .unwrap_or(if body.is_empty() {
                "empty error response"
            } else {
                body
            })
            .to_string();
        let code = parsed
            .as_ref()
            .and_then(|v| v.get("code").and_then(|c| c.as_str()))
            .map(ToOwned::to_owned);
        let request_id = parsed
            .as_ref()
            .and_then(|v| v.get("request_id").and_then(|r| r.as_str()))
            .map(ToOwned::to_owned);

        match status {
            401 => Self::Unauthorized { message, request_id },
            402 => Self::BillingUnfunded { message, request_id },
            403 => Self::Forbidden { message, request_id },
            404 => Self::NotFound { message, request_id },
            429 => Self::RateLimited { message, request_id },
            _ => Self::Api {
                status,
                code,
                message,
                request_id,
            },
        }
    }
}
