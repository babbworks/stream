//! The Rust decoder against the wire vectors (kernel/v0.1c/vectors/wire-v0.1c.jsonl): every log
//! vector decodes with the same chain, entry digests and Register size; every error vector is refused
//! with its code.
// implements: v01c-control-records v01c-seal-chain

use serde_json::Value as J;
use stream_v01c::wire::{hex_of, read_log, Item};

const VECTORS: &str = include_str!("../../../kernel/v0.1c/vectors/wire-v0.1c.jsonl");

fn unhex(s: &str) -> Vec<u8> {
    (0..s.len()).step_by(2).map(|i| u8::from_str_radix(&s[i..i + 2], 16).unwrap()).collect()
}

#[test]
fn every_wire_vector() {
    let (mut ok, mut refused) = (0, 0);
    for line in VECTORS.lines() {
        let v: J = serde_json::from_str(line).unwrap();
        let id = v["id"].as_str().unwrap();
        let data = unhex(v["hex"].as_str().unwrap());
        let got = read_log(&data);
        if let Some(code) = v["expect"].get("code") {
            let e = got.err().unwrap_or_else(|| panic!("{id}: decoded, but should be refused"));
            assert_eq!(e.code as u64, code.as_u64().unwrap(), "{id}: {e}");
            refused += 1;
            continue;
        }
        let log = got.unwrap_or_else(|e| panic!("{id}: {e}"));
        let chain = log.items.iter().rev().find_map(|i| match i { Item::Seal { chain } => Some(hex_of(chain)), _ => None });
        assert_eq!(chain.as_deref(), v["chain"].as_str(), "{id}: chain");
        let want: Vec<&str> = v["entries"].as_array().unwrap().iter().map(|e| e["digest"].as_str().unwrap()).collect();
        let have: Vec<String> = log.entries.iter().map(|e| hex_of(&e.digest)).collect();
        assert_eq!(have, want, "{id}: entry digests");
        assert_eq!(log.register.len() as u64, v["register_size"].as_u64().unwrap(), "{id}: Register size");
        ok += 1;
    }
    assert_eq!((ok, refused), (13, 14));
}
