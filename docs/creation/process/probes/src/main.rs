use stream_kernel::{preamble, Entry, Object, Phase, Time, Type, Value, Verb};
use stream_log::{Log, MemStore, Store};

fn main() {
    let mut store = MemStore::default();
    let mut payload = Object::new();
    payload.insert("rec".into(), Value::str("root:probe"));
    payload.insert("kind".into(), Value::str("ordinary"));
    let ordinary = Entry::new(Time::secs(1), Type::new(Phase::Instant, Verb::CREATE), "item:1", payload);
    store.append(1, format!("{}\n{}\n", preamble(), ordinary.to_line()).as_bytes()).unwrap();

    match Log::open_store(Box::new(store)) {
        Ok(log) => println!("open-without-genesis: ACCEPTED entries={} log_id={:?} roots={:?}", log.entries().len(), log.id(), log.roots()),
        Err(error) => println!("open-without-genesis: REFUSED {error}"),
    }
}
