use scalix_sdk::{
    ChatMessage, ClientConfig, CreateBuildRequest, DeployServiceRequest, ScalixClient, ScalixError,
};
use serde_json::json;
use tokio::io::{AsyncReadExt, AsyncWriteExt};
use tokio::net::TcpListener;

async fn spawn_mock_server(
    status: &'static str,
    body: &'static str,
) -> (String, tokio::task::JoinHandle<String>) {
    let listener = TcpListener::bind("127.0.0.1:0").await.unwrap();
    let addr = listener.local_addr().unwrap();
    let handle = tokio::spawn(async move {
        let (mut socket, _) = listener.accept().await.unwrap();
        let mut buf = vec![0u8; 4096];
        let n = socket.read(&mut buf).await.unwrap();
        let req = String::from_utf8_lossy(&buf[..n]).to_string();
        let resp = format!(
            "HTTP/1.1 {status}\r\nContent-Type: application/json\r\nContent-Length: {}\r\nConnection: close\r\n\r\n{body}",
            body.len()
        );
        socket.write_all(resp.as_bytes()).await.unwrap();
        req
    });
    (format!("http://{addr}"), handle)
}

#[test]
fn rejects_empty_api_key_and_bad_url() {
    assert!(matches!(ScalixClient::new("   "), Err(ScalixError::MissingApiKey)));
    let bad = ClientConfig::new("scalix_at_test").with_base_url("ftp://example.com");
    assert!(matches!(
        ScalixClient::with_config(bad),
        Err(ScalixError::InvalidBaseUrl(_))
    ));
}

#[tokio::test]
async fn me_sends_bearer_token_and_parses_json() {
    let (base, handle) = spawn_mock_server("200 OK", r#"{"org_id":"org_1","scopes":["*"]}"#).await;
    let client = ScalixClient::with_config(ClientConfig::new("scalix_at_test123").with_base_url(base))
        .unwrap();
    let me = client.me().await.unwrap();
    assert_eq!(me["org_id"], "org_1");
    let raw_req = handle.await.unwrap();
    assert!(raw_req.starts_with("GET /v1/me HTTP/1.1"));
    assert!(raw_req.to_lowercase().contains("authorization: bearer scalix_at_test123"));
}

#[tokio::test]
async fn ai_chat_returns_first_text() {
    let body = r#"{"id":"chatcmpl-1","model":"scalix-auto/free","choices":[{"index":0,"message":{"role":"assistant","content":"Hello from Scalix!"},"finish_reason":"stop"}]}"#;
    let (base, handle) = spawn_mock_server("200 OK", body).await;
    let client = ScalixClient::with_config(ClientConfig::new("scalix_at_test").with_base_url(base))
        .unwrap();
    let resp = client
        .ai()
        .chat("scalix-auto/free", vec![ChatMessage::user("Hi")])
        .await
        .unwrap();
    assert_eq!(resp.first_text(), Some("Hello from Scalix!"));
    let raw_req = handle.await.unwrap();
    assert!(raw_req.starts_with("POST /v1/ai/chat/completions HTTP/1.1"));
}

#[tokio::test]
async fn db_query_and_kv_and_run_and_build_paths() {
    let (base, handle) = spawn_mock_server("200 OK", r#"{"rows":[{"ok":1}]}"#).await;
    let client = ScalixClient::with_config(ClientConfig::new("scalix_at_test").with_base_url(base))
        .unwrap();
    let res = client.db().query("SELECT 1 AS ok", None).await.unwrap();
    assert_eq!(res["rows"][0]["ok"], 1);
    assert!(handle.await.unwrap().starts_with("POST /api/v1/sql HTTP/1.1"));

    let (base, handle) = spawn_mock_server("200 OK", r#"{"ok":true}"#).await;
    let client = ScalixClient::with_config(ClientConfig::new("scalix_at_test").with_base_url(base))
        .unwrap();
    client.kv().set("k1", json!("v1"), Some(60)).await.unwrap();
    assert!(handle.await.unwrap().starts_with("POST /v1/kv/set HTTP/1.1"));

    let (base, handle) = spawn_mock_server("201 Created", r#"{"id":"bld_1","status":"pending"}"#).await;
    let client = ScalixClient::with_config(ClientConfig::new("scalix_at_test").with_base_url(base))
        .unwrap();
    let build = client
        .build()
        .create(&CreateBuildRequest {
            source_type: "git".into(),
            source_url: "https://github.com/scalixworld/examples".into(),
            source_ref: Some("main".into()),
            dockerfile_path: None,
            image_tag: Some("api:v1".into()),
            build_args: None,
            timeout_seconds: None,
        })
        .await
        .unwrap();
    assert_eq!(build["id"], "bld_1");
    assert!(handle.await.unwrap().starts_with("POST /v1/build HTTP/1.1"));

    let (base, handle) = spawn_mock_server("201 Created", r#"{"id":"svc_1"}"#).await;
    let client = ScalixClient::with_config(ClientConfig::new("scalix_at_test").with_base_url(base))
        .unwrap();
    let svc = client
        .run()
        .deploy(&DeployServiceRequest {
            name: "api".into(),
            image: "registry.scalix.world/proj/api:v1".into(),
            port: Some(8080),
            min_instances: Some(0),
            max_instances: Some(5),
            env: None,
            region: None,
        })
        .await
        .unwrap();
    assert_eq!(svc["id"], "svc_1");
    assert!(handle.await.unwrap().starts_with("POST /v1/run/services HTTP/1.1"));

    let (base, handle) = spawn_mock_server("200 OK", r#"{"integrations":[]}"#).await;
    let client = ScalixClient::with_config(ClientConfig::new("scalix_at_test").with_base_url(base))
        .unwrap();
    client.integrations().list().await.unwrap();
    assert!(handle.await.unwrap().starts_with("GET /v1/integrations HTTP/1.1"));

    let (base, handle) = spawn_mock_server("200 OK", r#"{"computers":[]}"#).await;
    let client = ScalixClient::with_config(ClientConfig::new("scalix_at_test").with_base_url(base))
        .unwrap();
    client.computers().list().await.unwrap();
    assert!(handle.await.unwrap().starts_with("GET /v1/computers HTTP/1.1"));
}

#[tokio::test]
async fn maps_401_and_402_and_429_errors_cleanly() {
    let (base, _) =
        spawn_mock_server("401 Unauthorized", r#"{"error":"invalid key","request_id":"req_1"}"#)
            .await;
    let client = ScalixClient::with_config(ClientConfig::new("bad").with_base_url(base)).unwrap();
    assert!(matches!(client.me().await, Err(ScalixError::Unauthorized { .. })));

    let (base, _) = spawn_mock_server(
        "402 Payment Required",
        r#"{"code":"BILLING_UNFUNDED","error":"Account in read-only mode"}"#,
    )
    .await;
    let client = ScalixClient::with_config(ClientConfig::new("ok").with_base_url(base)).unwrap();
    assert!(matches!(client.me().await, Err(ScalixError::BillingUnfunded { .. })));

    let (base, _) =
        spawn_mock_server("429 Too Many Requests", r#"{"error":"slow down"}"#).await;
    let client = ScalixClient::with_config(ClientConfig::new("ok").with_base_url(base)).unwrap();
    assert!(matches!(client.me().await, Err(ScalixError::RateLimited { .. })));
}
