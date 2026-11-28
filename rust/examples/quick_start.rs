use crawlora_mlb::{Client, MlbDiscoveryParams, ModelMlbDiscoveryResponseDoc};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .mlb
        .discovery(Default::default())
        .await?;
    let data: ModelMlbDiscoveryResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
