# `scalix-sdk` — Official Rust SDK for Scalix Cloud

Official async Rust SDK for **[Scalix Cloud](https://scalix.world)** — one client and one API key for **ScalixNova PostgreSQL**, **Scalix Run** containers, **Scalix Build**, **Scalix AI** inference, **Functions**, **KV**, **Object Storage**, and **Custom Domains**.

Built with `reqwest` (`rustls-tls`, zero OpenSSL system dependency) and `serde`.

## Installation

```toml
[dependencies]
scalix-sdk = "0.1"
tokio = { version = "1", features = ["macros", "rt-multi-thread"] }
```

## Quick Start

```rust
use scalix_sdk::{ChatMessage, ScalixClient};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    // Reads SCALIX_API_KEY (or SCALIX_TOKEN) from environment
    let client = ScalixClient::from_env()?;

    // 1. Verify credentials
    let me = client.me().await?;
    println!("Connected: {me}");

    // 2. Query ScalixNova Postgres
    let rows = client.db().query("SELECT 1 AS ok", None).await?;
    println!("DB: {rows}");

    // 3. Run AI inference (OpenAI-compatible)
    let reply = client
        .ai()
        .chat("scalix-auto/free", vec![ChatMessage::user("Hello from Rust!")])
        .await?;
    println!("AI: {}", reply.first_text().unwrap_or_default());

    // 4. KV store
    client.kv().set("greeting", "hello", Some(300)).await?;
    let val = client.kv().get("greeting").await?;
    println!("KV: {val}");

    Ok(())
}
```

## Services Covered
- `client.me()` — capability discovery (`GET /v1/me`)
- `client.db()` — ScalixNova SQL queries and database lifecycle (`/api/v1/sql`, `/v1/databases`)
- `client.ai()` — Chat completions, embeddings, and model catalog (`/v1/ai/*`)
- `client.run()` — Container deploys, listing, revisions, rollbacks, and deletes (`/v1/run/services`)
- `client.build()` — Container image builds from Git, status, logs, and cancel (`/v1/build`)
- `client.integrations()` — Automated Git-triggered CI/CD webhooks & GitHub App repos (`/v1/integrations`)
- `client.functions()` — Serverless Node/Python functions (`/v1/functions`)
- `client.computers()` — Persistent Linux machines (`start`, `stop`, `exec`, `/v1/computers`)
- `client.sandboxes()` — Isolated microVM sandboxes (`/v1/sandboxes`)
- `client.kv()` — Key-value store with TTLs (`/v1/kv/*`)
- `client.storage()` — Object storage buckets and presigned URLs (`/v1/storage/*`)
- `client.events()` — Event topics and pub/sub (`/v1/events/*`)
- `client.cron()` — Scheduled cron jobs (`/v1/cron/schedules`)
- `client.domains()` — Custom domains and automatic TLS (`/v1/domains`)

## Links
- [Scalix Cloud Documentation](https://docs.scalix.world)
- [Scalix SDKs Repo](https://github.com/scalixworld/scalix-world-sdk)
- [MIT License](./LICENSE)
