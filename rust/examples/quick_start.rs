use crawlora_openf1::{serde_json, Client, Openf1MeetingsParams};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .openf1
        .meetings(Openf1MeetingsParams {
            year: Some(2025),
            country_name: Some("Japan".to_owned()),
            ..Default::default()
        })
        .await?;
    let data: serde_json::Value = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
