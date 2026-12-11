use std::fs;
use std::panic::{catch_unwind, AssertUnwindSafe};
use std::path::{Path, PathBuf};

use stream_kernel::{preamble, Time};
use stream_log::{Genesis, Log};

fn fresh_dir(label: &str) -> PathBuf {
    let path = std::env::temp_dir().join(format!(
        "stream-genesis-runtime-probe-{}-{label}",
        std::process::id()
    ));
    let _ = fs::remove_dir_all(&path);
    fs::create_dir_all(&path).unwrap();
    path
}

fn write_segment(dir: &Path, body: &str) {
    fs::write(
        dir.join("seg-000001.log"),
        format!("{}\n{}", preamble(), body),
    )
    .unwrap();
}

fn main() {
    let missing_genesis = fresh_dir("missing-genesis");
    write_segment(
        &missing_genesis,
        "1752300001 NOTE x {\"rec\":\"actor:root\",\"text\":\"first\"}\n",
    );
    let missing = Log::open(&missing_genesis).expect("v1 should open the crafted log");
    assert_eq!(missing.id(), "");
    assert!(missing.roots().is_empty());
    assert!(missing.verify().is_empty());
    println!(
        "missing_genesis=opened id={:?} roots={} verify_problems=0",
        missing.id(),
        missing.roots().len()
    );

    let replaced_genesis = fresh_dir("replaced-genesis");
    write_segment(
        &replaced_genesis,
        concat!(
            "1752300000 OPEN log:first {\"clock\":\"ntp\",\"kind\":\"genesis\",\"log\":\"first\",\"rec\":\"actor:first\",\"root\":[\"actor:first\"],\"tz\":\"UTC\"}\n",
            "1752300001 OPEN log:later {\"clock\":\"ntp\",\"kind\":\"genesis\",\"log\":\"later\",\"rec\":\"actor:later\",\"root\":[\"actor:later\"],\"tz\":\"UTC\"}\n"
        ),
    );
    let replaced = Log::open(&replaced_genesis).expect("v1 should replay both Genesis entries");
    assert_eq!(replaced.id(), "later");
    assert_eq!(replaced.roots(), &["actor:later".to_string()]);
    assert!(replaced.verify().is_empty());
    println!(
        "repeated_genesis=opened final_id={:?} final_root={:?} verify_problems=0",
        replaced.id(),
        replaced.roots()
    );

    let empty_roots = fresh_dir("empty-roots");
    let result = catch_unwind(AssertUnwindSafe(|| {
        Log::init(
            &empty_roots,
            Genesis {
                log: "empty-roots",
                roots: &[],
                clock: "ntp",
                tz: "UTC",
                time: Time::secs(1),
            },
        )
    }));
    assert!(result.is_err(), "empty roots should currently panic before validation");
    assert!(!empty_roots.join("seg-000001.log").exists());
    println!("empty_roots_constructor=panicked_before_segment_write");

    fs::remove_dir_all(missing_genesis).unwrap();
    fs::remove_dir_all(replaced_genesis).unwrap();
    fs::remove_dir_all(empty_roots).unwrap();
}
