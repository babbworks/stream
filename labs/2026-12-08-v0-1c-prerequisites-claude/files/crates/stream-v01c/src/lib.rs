//! STREAM v0.1c in Rust: the wire decoder (`wire`) and the native kernel (`kernel`).
//!
//! A second implementation of kernel/v0.1c: it conforms when, given the same bytes and policy packs,
//! it gives the reference kernel's verdicts and end state (kernel/v0.1c/vectors/native-v0.1c.jsonl,
//! written by kernel/v0.1c/bridge/export_native.py; tests/native.rs runs them).
#![forbid(unsafe_code)]

pub mod kernel;
pub mod wire;
