use scalix_sdk::{ChatMessage, ScalixClient};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let client = ScalixClient::from_env()?;

    let me = client.me().await?;
    println!("Identity: {me}");

    let reply = client
        .ai()
        .chat("scalix-auto/free", vec![ChatMessage::user("Say hello from Scalix Cloud in one sentence.")])
        .await?;
    println!("AI: {}", reply.first_text().unwrap_or("(empty)"));

    Ok(())
}
