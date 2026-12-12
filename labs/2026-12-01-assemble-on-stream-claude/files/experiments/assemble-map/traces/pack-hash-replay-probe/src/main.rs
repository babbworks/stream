use std::fs;
use std::path::PathBuf;

use stream_kernel::json::Object;
use stream_kernel::{sha256_hex, Time};
use stream_log::{Genesis, Log};

fn main() -> Result<(), Box<dyn std::error::Error>> {
    let dir = PathBuf::from(std::env::temp_dir()).join(format!(
        "stream-pack-hash-replay-probe-{}",
        std::process::id()
    ));
    if dir.exists() {
        fs::remove_dir_all(&dir)?;
    }
    let original = b"PACK/1 name=probe@1\n0 CREATE unit:kg {\"dimension\":\"mass\",\"kind\":\"unit\",\"rec\":\"pack:probe@1\"}\n";
    let substituted = b"PACK/1 name=probe@1\n0 CREATE unit:kg {\"dimension\":\"length\",\"kind\":\"unit\",\"rec\":\"pack:probe@1\"}\n";

    let mut log = Log::init(
        &dir,
        Genesis {
            log: "probe",
            roots: &["actor:root"],
            clock: "test",
            tz: "UTC",
            time: Time::secs(1_700_000_000),
        },
    )?;
    assert!(log.adopt("actor:root", original, Object::new(), Time::secs(1_700_000_001))?.is_accepted());
    assert_eq!(log.register().get("unit", "unit:kg").unwrap().payload.get("dimension").and_then(|v| v.as_str()), Some("mass"));

    let blob = fs::read_dir(dir.join("blobs"))?.next().unwrap()?.path();
    let stored_name = blob.file_name().unwrap().to_str().unwrap();
    assert_eq!(stored_name, sha256_hex(original));
    assert_ne!(stored_name, sha256_hex(substituted));
    fs::write(&blob, substituted)?;

    let reopened = Log::open(&dir)?;
    let replayed_dimension = reopened
        .register()
        .get("unit", "unit:kg")
        .unwrap()
        .payload
        .get("dimension")
        .and_then(|v| v.as_str());
    let verification = reopened.verify();
    println!("replayed dimension: {replayed_dimension:?}");
    println!("BIND blob name matches substituted bytes: {}", stored_name == sha256_hex(substituted));
    println!("segment verification: {verification:?}");

    assert_eq!(replayed_dimension, Some("length"));
    assert!(verification.is_empty());
    fs::remove_dir_all(dir)?;
    Ok(())
}
