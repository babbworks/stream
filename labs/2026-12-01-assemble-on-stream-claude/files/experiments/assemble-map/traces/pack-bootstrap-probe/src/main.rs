use stream_log::Pack;

fn main() {
    let declarations = b"PACK/1 name=genero-identities@1\n\
0 CREATE actor:make-writer {\"class\":\"service\",\"kind\":\"actor\",\"name\":\"MAKE writer\",\"rec\":\"pack:genero-identities@1\"}\n";
    let parsed = Pack::parse(declarations).expect("CREATE declarations form a valid Pack");
    assert_eq!(parsed.name, "genero-identities@1");
    assert_eq!(parsed.decls.len(), 1);

    let attempted_grant = b"PACK/1 name=genero-authority@1\n\
0 GRANT host:build-01 {\"for\":\"agent:*\",\"may\":\"record\",\"rec\":\"pack:genero-authority@1\",\"to\":\"host:build-01\"}\n";
    let refusal = Pack::parse(attempted_grant)
        .expect_err("a Pack must not carry GRANT authority")
        .to_string();
    assert!(refusal.contains("packs hold CREATE entries only"), "{refusal}");

    println!("PASS: identity declaration parses; authority GRANT is refused as a Pack row");
}
