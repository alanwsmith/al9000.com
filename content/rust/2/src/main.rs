use anyhow::Result;
use serde::Serialize;
use std::fs;

#[derive(Debug, Serialize)]
pub struct Widget {
  #[serde(flatten)]
  payload: Payload,
}

#[derive(Debug, Serialize)]
#[serde(rename_all = "lowercase")]
pub enum Payload {
  Alfa(String),
  Bravo(String),
}

fn main() -> Result<()> {
  let widget = Widget {
    payload: Payload::Alfa("output".to_string()),
  };
  let json = serde_json::to_string(&widget)?;
  fs::write("output.json", json)?;
  Ok(())
}
