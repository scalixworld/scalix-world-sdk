//! Official Rust SDK for **[Scalix Cloud](https://scalix.world)**.
//!
//! One client, one API key, one platform:
//! - **Database (`client.db()`):** ScalixNova serverless PostgreSQL (`POST /api/v1/sql`, `/v1/databases`)
//! - **AI Inference (`client.ai()`):** OpenAI-compatible chat completions, embeddings, and model catalog (`/v1/ai/*`)
//! - **Scalix Run & Build (`client.run()`, `client.build()`):** Container deploys, scaling, rollbacks, and Git/Dockerfile builds
//! - **Functions (`client.functions()`):** Serverless Node/Python functions
//! - **KV Store (`client.kv()`):** Low-latency key-value storage with TTLs
//! - **Object Storage (`client.storage()`):** Buckets and presigned URLs
//! - **Domains (`client.domains()`):** Custom domains and automatic TLS
//!
//! # Quick Start
//! ```no_run
//! use scalix_sdk::{ChatMessage, ScalixClient};
//!
//! # async fn run() -> Result<(), scalix_sdk::ScalixError> {
//! // Reads SCALIX_API_KEY (or SCALIX_TOKEN) from environment
//! let client = ScalixClient::from_env()?;
//!
//! let me = client.me().await?;
//! println!("Authenticated: {me}");
//!
//! let reply = client
//!     .ai()
//!     .chat("scalix-auto/free", vec![ChatMessage::user("Hello from Rust!")])
//!     .await?;
//! println!("AI reply: {}", reply.first_text().unwrap_or_default());
//! # Ok(())
//! # }
//! ```

pub mod client;
pub mod error;
pub mod services;

pub use client::{ClientConfig, ScalixClient, DEFAULT_BASE_URL};
pub use error::{Result, ScalixError};
pub use services::{
    ai::{AiClient, ChatCompletionRequest, ChatCompletionResponse, ChatMessage, EmbeddingRequest},
    build::{BuildClient, CreateBuildRequest},
    computers::ComputersClient,
    cron::CronClient,
    db::{CreateDatabaseRequest, DbClient},
    domains::DomainsClient,
    events::EventsClient,
    functions::FunctionsClient,
    integrations::{CreateIntegrationRequest, IntegrationsClient},
    kv::KvClient,
    run::{DeployServiceRequest, RunClient},
    sandboxes::SandboxesClient,
    storage::StorageClient,
};
