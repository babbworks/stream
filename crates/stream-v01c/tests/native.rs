//! The Rust kernel against the reference kernel: for every fixture in
//! kernel/v0.1c/vectors/native-v0.1c.jsonl, the same bytes give the same verdicts (accepted, code,
//! warnings) and the same end state, by Register index, in whole steps.
// implements: v01c-native-fixtures

use serde_json::{json, Value as J};
use std::collections::HashMap;
use stream_v01c::kernel::{Kernel, LimitUnit, Owner, Used, NONE};
use stream_v01c::wire::{Act, ACTION_WORDS};

const FIXTURES: &str = include_str!("../../../kernel/v0.1c/vectors/native-v0.1c.jsonl");

fn n(x: u64) -> J {
    if x == NONE { J::Null } else { json!(x) }
}

fn act(a: &Act) -> String {
    match a {
        Act::Word(w) => format!("w:{}", ACTION_WORDS[*w as usize]),
        Act::Cell(c) => format!("c:{c}"),
    }
}

fn state(k: &Kernel) -> J {
    let parts = ["auth", "obs"];
    let mut books = vec![];
    let mut members = vec![];
    let mut registry = vec![];
    for (p, name) in parts.iter().enumerate() {
        for ((b, u), v) in &k.books[p] {
            if *v != 0 {
                books.push(json!([name, n(*b), n(*u), v]));
            }
        }
        for (t, w) in &k.members[p] {
            for (bd, at) in w {
                members.push(json!([name, n(*t), n(*bd), at]));
            }
        }
        for ((s, o), v) in &k.reg[p] {
            registry.push(json!([name, n(*s), n(*o), v]));
        }
    }
    let reserved: Vec<J> = k.reserved.iter().filter(|(_, v)| **v != 0).map(|((b, u), v)| json!([n(*b), n(*u), v])).collect();
    let items: Vec<J> = k.items.values().map(|it| json!([it.pos, it.kind.name(), it.state])).collect();
    let grants: Vec<J> = k.grants.iter().map(|g| {
        let limit = match g.limit {
            None => J::Null,
            Some((LimitUnit::Time, m)) => json!(["time", m]),
            Some((LimitUnit::Unit(u), m)) => json!([n(u), m]),
        };
        json!([g.pos, n(g.holder), n(g.over), g.actions.iter().map(act).collect::<Vec<_>>(), limit, g.uses, g.live,
               g.parent, n(g.granter), g.delegated])
    }).collect();
    let used: Vec<J> = k.used.iter().map(|u| match u {
        Used::Records(p, b) => json!(["records", p, n(*b)]),
        Used::Actuates(p) => json!(["actuates", p]),
        Used::Acknowledges(p) => json!(["acknowledges", p]),
    }).collect();
    let sym: Vec<J> = k.sym.iter().map(|(r, s)| {
        let owner = match &s.owner {
            Owner::Kernel => json!("kernel"),
            Owner::One(o) => n(*o),
            Owner::Roots(rs) => json!(rs),
            Owner::Unset => J::Null,
        };
        json!([n(*r), s.kind, owner, s.principal, if s.resource { "resource" } else { "record" }])
    }).collect();
    json!({
        "roots": k.roots, "log": n(k.log), "time": k.time, "books": books, "reserved": reserved, "members": members,
        "registry": registry, "items": items, "grants": grants, "used": used,
        "steps": k.steps.iter().map(|(u, p)| json!([u, p])).collect::<Vec<_>>(),
        "issuers": k.issuers.iter().collect::<Vec<_>>(), "sym": sym, "packs": k.packs, "peers": k.peers,
    })
}

/// Lists the reference kernel sorts are compared as sets; grants keep their order.
fn canon(mut v: J) -> J {
    for key in ["books", "reserved", "members", "registry", "items", "used", "steps", "issuers", "sym"] {
        if let Some(J::Array(a)) = v.get_mut(key) {
            a.sort_by_key(|x| x.to_string());
        }
    }
    v
}

fn unhex(s: &str) -> Vec<u8> {
    (0..s.len()).step_by(2).map(|i| u8::from_str_radix(&s[i..i + 2], 16).unwrap()).collect()
}

#[test]
fn every_fixture_matches_the_reference_kernel() {
    let mut lines = FIXTURES.lines();
    let head: J = serde_json::from_str(lines.next().unwrap()).unwrap();
    let packs: HashMap<String, HashMap<String, String>> = serde_json::from_value(head["packs"].clone()).unwrap();
    let resolve = move |h: &str| packs.get(h).cloned();
    let (mut count, mut failures) = (0, vec![]);
    for line in lines {
        let fx: J = serde_json::from_str(line).unwrap();
        let id = fx["id"].as_str().unwrap();
        let mut k = Kernel::new();
        let verdicts = k.run(&unhex(fx["hex"].as_str().unwrap()), &resolve).unwrap_or_else(|e| panic!("{id}: {e}"));
        let got: serde_json::Map<String, J> = verdicts.iter()
            .map(|(p, v)| (p.to_string(), json!([v.accepted, v.code, v.warnings]))).collect();
        if J::Object(got.clone()) != fx["verdicts"] {
            failures.push(format!("{id}: verdicts\n  want {}\n  got  {}", fx["verdicts"], J::Object(got)));
        }
        let (want, have) = (canon(fx["state"].clone()), canon(state(&k)));
        if want != have {
            for key in want.as_object().unwrap().keys() {
                if want[key] != have[key] {
                    failures.push(format!("{id}: state {key}\n  want {}\n  got  {}", want[key], have[key]));
                }
            }
        }
        count += 1;
    }
    assert!(failures.is_empty(), "{} of {count} fixtures differ:\n{}", failures.len(), failures.join("\n"));
    assert_eq!(count, 49);
}
