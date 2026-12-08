//! The v0.1c wire format, decoding side: bytes to resolved facts (spec/versions/v0.1c.md sections 2
//! and 3). A port of `read_log` in kernel/v0.1c/wire/stream_wire.py; it refuses with the same codes,
//! in the same order.
// implements: v01c-control-records v01c-lead-byte v01c-seal-chain v01c-batches v01c-refs v01c-register v01c-context-entry v01c-default-mask

use sha2::{Digest, Sha256};
use std::collections::{BTreeMap, HashMap, HashSet};
use std::fmt;

pub const MAGIC: &[u8; 4] = b"STRM";
pub const WIRE_VERSION: u8 = 1;
pub const F_H: u8 = 0x40;
pub const F_V: u8 = 0x20;
pub const F_T: u8 = 0x10;
pub const F_L: u8 = 0x08;
pub const F_X: u8 = 0x04;
pub const F_M: u8 = 0x02;
pub const F_C: u8 = 0x01;
/// The roles s, o, k, m in their wire order; a role mask has s as bit 3 and m as bit 0.
pub const ROLES: [char; 4] = ['s', 'o', 'k', 'm'];
pub const ACTION_WORDS: [&str; 5] = ["record", "bind", "anchor", "pull", "grant"];
pub const SEED_REGISTER: [&str; 13] = [
    "seed:principal", "seed:boundary", "seed:kind", "seed:pack", "seed:book", "seed:thing", "seed:unit",
    "seed:item", "kernel:time", "kernel:pack", "kernel:peer", "seed:outside", "kernel:issuer",
];
pub const SEED_KINDS: [u64; 9] = [0, 1, 2, 3, 4, 5, 6, 7, 11];

/// A refusal at the byte stage.
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct WireError {
    pub code: u32,
    pub msg: String,
}

impl fmt::Display for WireError {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        write!(f, "{}: {}", self.code, self.msg)
    }
}

fn err<T>(code: u32, msg: &str) -> Result<T, WireError> {
    Err(WireError { code, msg: msg.to_string() })
}

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Phase {
    Sample,
    Begin,
    End,
    Instant,
}

impl Phase {
    fn from_bits(b: u8) -> Phase {
        match b {
            0b00 => Phase::Sample,
            0b10 => Phase::Begin,
            0b01 => Phase::End,
            _ => Phase::Instant,
        }
    }
}

/// An action in a grant: an action word, or a cell.
#[derive(Debug, Clone, Copy, PartialEq, Eq, PartialOrd, Ord, Hash)]
pub enum Act {
    Word(u8),
    Cell(u64),
}

impl Act {
    pub const RECORD: Act = Act::Word(0);
    pub const BIND: Act = Act::Word(1);
    pub const ANCHOR: Act = Act::Word(2);
    pub const PULL: Act = Act::Word(3);
    pub const GRANT: Act = Act::Word(4);
}

/// A resolved identity. `reg` is None for a pack item; `kind` None means the role's default.
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct Ident {
    pub id: String,
    pub reg: Option<u64>,
    pub kind: Option<u64>,
}

#[derive(Debug, Clone, PartialEq, Eq)]
pub enum Value {
    Ident(Ident),
    Actions(Vec<Act>),
    Steps(u64),
    Str(String),
    Int(i64),
    Dec(i64, u8),
    Ref(Ident),
    Hash([u8; 32]),
    Hash2([u8; 32], [u8; 32]),
}

impl Value {
    pub fn ident(&self) -> Option<&Ident> {
        match self {
            Value::Ident(i) => Some(i),
            _ => None,
        }
    }
    pub fn steps(&self) -> Option<u64> {
        match self {
            Value::Steps(n) => Some(*n),
            _ => None,
        }
    }
}

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum LinkKind {
    Cites,
    Records,
    Actuates,
    Anticipates,
    Realises,
    Under,
    Acknowledges,
    Retire,
    Peer,
}

const LINK_KINDS: [LinkKind; 9] = [
    LinkKind::Cites, LinkKind::Records, LinkKind::Actuates, LinkKind::Anticipates, LinkKind::Realises,
    LinkKind::Under, LinkKind::Acknowledges, LinkKind::Retire, LinkKind::Peer,
];

#[derive(Debug, Clone, PartialEq, Eq)]
pub struct Link {
    pub kind: LinkKind,
    /// The target entry's position (for a peer link: the position in the peer's log).
    pub pos: u64,
    pub fact: u64,
    pub peer: Option<u64>,
}

#[derive(Debug, Clone, PartialEq, Eq)]
pub struct Genesis {
    pub clock: String,
    pub log: String,
    pub policy: String,
    pub seed: String,
    pub roots: Vec<String>,
    pub time_unit: String,
    pub tz: String,
}

#[derive(Debug, Clone, Default, PartialEq, Eq)]
pub struct Valid {
    pub from: Option<u64>,
    pub until: Option<u64>,
}

#[derive(Debug, Clone, Default, PartialEq, Eq)]
pub struct Extras {
    pub present: bool,
    pub rec: Option<Ident>,
    pub for_: Option<Ident>,
    pub src: Option<Ident>,
    pub valid: Option<Valid>,
    pub uses: Option<u64>,
    pub adjust: bool,
    pub reason: Option<String>,
    pub outcome: Option<u8>,
    pub model: Option<String>,
    pub horizon: Option<String>,
    pub reach: Option<u8>,
    pub genesis: Option<Genesis>,
    pub step: Option<u8>,
    /// A context entry: (role mask, cadence).
    pub context: Option<(u8, u64)>,
    pub delegated: bool,
    pub unit: Option<Ident>,
}

/// One fact, resolved: its effective header, its slots and what it carries.
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct Fact {
    pub c: u8,
    pub phase: Phase,
    pub est: bool,
    /// Role mask: s = 8, o = 4, k = 2, m = 1.
    pub roles: u8,
    pub via_header: bool,
    pub context: Option<usize>,
    /// For a move record: the moves (mu = 1, nu = 2, sigma = 4) and the cited position.
    pub moves: Option<(u8, u64)>,
    pub slots: BTreeMap<char, Value>,
    pub t: u64,
    pub links: Vec<Link>,
    pub extras: Extras,
    pub rec_from_context: Option<Ident>,
}

#[derive(Debug, Clone)]
pub struct Entry {
    pub pos: u64,
    pub size: usize,
    pub digest: [u8; 32],
    pub facts: Vec<Fact>,
}

#[derive(Debug, Clone, PartialEq, Eq)]
pub enum Item {
    Preamble { kernel: String },
    Segment,
    Seal { chain: [u8; 32] },
    Refusal { pos: u64, code: u64 },
    Batch { mode: u8 },
    Close,
    Entry { pos: u64 },
}

/// Identities in birth order, each with its kind (None: its role's default).
#[derive(Debug, Clone)]
pub struct Register {
    pub paths: Vec<String>,
    pub kinds: Vec<Option<u64>>,
    pub kind_set: HashSet<u64>,
}

impl Register {
    fn seed() -> Register {
        Register {
            paths: SEED_REGISTER.iter().map(|s| s.to_string()).collect(),
            kinds: vec![Some(2); SEED_REGISTER.len()],
            kind_set: SEED_KINDS.iter().copied().collect(),
        }
    }
    fn add(&mut self, path: String, kind: Option<u64>) -> u64 {
        self.paths.push(path);
        self.kinds.push(kind);
        let i = (self.paths.len() - 1) as u64;
        if kind == Some(2) {
            self.kind_set.insert(i);
        }
        i
    }
    pub fn len(&self) -> usize {
        self.paths.len()
    }
    pub fn is_empty(&self) -> bool {
        self.paths.is_empty()
    }
}

pub struct Log {
    pub items: Vec<Item>,
    pub entries: Vec<Entry>,
    pub register: Register,
}

// ---- primitives ---------------------------------------------------------------

fn uvarint_len(mut n: u128) -> usize {
    let mut len = 1;
    while n >= 0x80 {
        n >>= 7;
        len += 1;
    }
    len
}

struct Reader<'a> {
    b: &'a [u8],
    i: usize,
}

impl<'a> Reader<'a> {
    fn done(&self) -> bool {
        self.i >= self.b.len()
    }
    fn byte(&mut self) -> Result<u8, WireError> {
        if self.i >= self.b.len() {
            return err(120, "truncated");
        }
        let v = self.b[self.i];
        self.i += 1;
        Ok(v)
    }
    fn take(&mut self, n: usize) -> Result<&'a [u8], WireError> {
        if self.i + n > self.b.len() {
            return err(120, "truncated");
        }
        let v = &self.b[self.i..self.i + n];
        self.i += n;
        Ok(v)
    }
    fn take32(&mut self) -> Result<[u8; 32], WireError> {
        let mut out = [0u8; 32];
        out.copy_from_slice(self.take(32)?);
        Ok(out)
    }
    fn uvarint(&mut self) -> Result<u64, WireError> {
        let start = self.i;
        let (mut shift, mut n) = (0u32, 0u128);
        loop {
            let b = self.byte()?;
            n |= ((b & 0x7F) as u128) << shift;
            shift += 7;
            if b & 0x80 == 0 {
                break;
            }
            if shift > 63 {
                return err(120, "varint too long");
            }
        }
        if self.i - start != uvarint_len(n) {
            return err(120, "non-minimal varint");
        }
        if n > u64::MAX as u128 {
            return err(120, "varint above 64 bits");
        }
        Ok(n as u64)
    }
    fn text(&mut self) -> Result<String, WireError> {
        let n = self.uvarint()? as usize;
        let raw = self.take(n)?;
        let s = match std::str::from_utf8(raw) {
            Ok(s) => s,
            Err(_) => return err(120, "invalid UTF-8"),
        };
        if unicode_normalization::is_nfc(s) {
            Ok(s.to_string())
        } else {
            err(120, "text not NFC")
        }
    }
}

fn unzigzag(n: u64) -> i64 {
    ((n >> 1) as i64) ^ -((n & 1) as i64)
}

fn hex(b: &[u8]) -> String {
    b.iter().map(|x| format!("{x:02x}")).collect()
}

fn sha256(parts: &[&[u8]]) -> [u8; 32] {
    let mut h = Sha256::new();
    for p in parts {
        h.update(p);
    }
    h.finalize().into()
}

pub fn rel_of(c: u8) -> usize {
    ((c >> 1) & 3) as usize
}

pub const REL: [&str; 4] = ["in", "is", "may", "to"];

fn role_bit(r: char) -> u8 {
    match r {
        's' => 8,
        'o' => 4,
        'k' => 2,
        _ => 1,
    }
}

fn role_code_name(code: u8) -> &'static str {
    ["s", "o", "k", "m", "rec", "for", "src"][code as usize]
}

// ---- refs and values ------------------------------------------------------------

enum RawRef {
    Reg(u64),
    /// Born here: 0 the role's default kind, 1 a new kind, n >= 2 the kind at Register n - 2.
    New(u64),
    Pack { pack: u64, item: u64 },
    Back { back: u64, fact: u64, role: &'static str },
}

fn dec_ref(rd: &mut Reader) -> Result<RawRef, WireError> {
    let v = rd.uvarint()?;
    let (tag, n) = (v & 3, v >> 2);
    Ok(match tag {
        0 => RawRef::Reg(n),
        1 => RawRef::New(n),
        2 => RawRef::Pack { pack: rd.uvarint()?, item: n },
        _ => {
            let fb = rd.byte()?;
            if fb & 7 == 7 {
                return err(122, "reserved role code");
            }
            RawRef::Back { back: n, fact: (fb >> 3) as u64, role: role_code_name(fb & 7) }
        }
    })
}

enum RawValue {
    Ref(RawRef),
    Plain(Value),
    TypedRef(RawRef),
}

fn is_ref_role(rel: usize, role: char) -> bool {
    role == 's' || role == 'o' || (role == 'k' && rel != 2) || (role == 'm' && rel == 0)
}

fn dec_value(rd: &mut Reader, rel: usize, role: char) -> Result<RawValue, WireError> {
    if is_ref_role(rel, role) {
        return Ok(RawValue::Ref(dec_ref(rd)?));
    }
    if role == 'k' {
        let n = rd.uvarint()?;
        let mut acts = Vec::new();
        for _ in 0..n {
            let a = rd.uvarint()?;
            if a & 1 == 1 {
                if (a >> 1) as usize >= ACTION_WORDS.len() {
                    return err(122, "unknown action word");
                }
                acts.push(Act::Word((a >> 1) as u8));
            } else {
                acts.push(Act::Cell(a >> 1));
            }
        }
        return Ok(RawValue::Plain(Value::Actions(acts)));
    }
    if rel == 3 || rel == 2 {
        let steps = rd.uvarint()?;
        if rel == 3 && steps == 0 {
            return err(710, "zero quantity");
        }
        return Ok(RawValue::Plain(Value::Steps(steps)));
    }
    Ok(match rd.byte()? {
        0 => RawValue::Plain(Value::Str(rd.text()?)),
        1 => RawValue::Plain(Value::Int(unzigzag(rd.uvarint()?))),
        2 => {
            let v = unzigzag(rd.uvarint()?);
            RawValue::Plain(Value::Dec(v, rd.byte()?))
        }
        3 => RawValue::TypedRef(dec_ref(rd)?),
        4 => RawValue::Plain(Value::Hash(rd.take32()?)),
        5 => {
            let a = rd.take32()?;
            RawValue::Plain(Value::Hash2(a, rd.take32()?))
        }
        _ => return err(122, "unknown value tag"),
    })
}

// ---- the resolver state ----------------------------------------------------------

#[derive(Clone)]
struct Ctx {
    c: u8,
    phase: Phase,
    est: bool,
    roles: u8,
    slots: BTreeMap<char, Value>,
    mask: u8,
    cadence: u64,
    rec: Option<Ident>,
}

struct Batch {
    first: u64,
}

struct State {
    register: Register,
    born: HashMap<String, u64>,
    cells: HashMap<u64, Fact>,
    contexts: Vec<Ctx>,
    batch: Option<Batch>,
}

impl State {
    fn identity(&mut self, r: RawRef, pos: u64, fi: u64, role: &str) -> Result<Ident, WireError> {
        match r {
            RawRef::New(n) => {
                let path = format!("{pos}.{fi}.{role}");
                let kind = match n {
                    0 => None,
                    1 => {
                        let k = self.register.add(format!("{path}~kind"), Some(2));
                        self.born.insert(format!("{path}~kind"), k);
                        Some(k)
                    }
                    n => {
                        let k = n - 2;
                        if !self.register.kind_set.contains(&k) {
                            return err(400, "a birth names a kind that is not a kind");
                        }
                        Some(k)
                    }
                };
                let reg = self.register.add(path.clone(), kind);
                self.born.insert(path.clone(), reg);
                Ok(Ident { id: path, reg: Some(reg), kind })
            }
            RawRef::Reg(n) => {
                if n as usize >= self.register.len() {
                    return err(400, "unknown Register index");
                }
                Ok(Ident {
                    id: self.register.paths[n as usize].clone(),
                    reg: Some(n),
                    kind: self.register.kinds[n as usize],
                })
            }
            RawRef::Pack { pack, item } => Ok(Ident { id: format!("pack{pack}#{item}"), reg: None, kind: None }),
            RawRef::Back { back, fact, role } => {
                if back == 0 {
                    if fact >= fi {
                        return err(125, "reference to the current or a later fact");
                    }
                } else {
                    match &self.batch {
                        Some(b) if pos.checked_sub(back).map_or(false, |p| p >= b.first) => {}
                        _ => return err(125, "back-reference outside the batch"),
                    }
                }
                let path = format!("{}.{fact}.{role}", pos - back);
                match self.born.get(&path) {
                    Some(&reg) => Ok(Ident { id: path, reg: Some(reg), kind: self.register.kinds[reg as usize] }),
                    None => err(125, "back-reference names nothing born there"),
                }
            }
        }
    }

    fn value(&mut self, v: RawValue, pos: u64, fi: u64, role: &str) -> Result<Value, WireError> {
        Ok(match v {
            RawValue::Ref(r) => Value::Ident(self.identity(r, pos, fi, role)?),
            RawValue::TypedRef(r) => Value::Ref(self.identity(r, pos, fi, role)?),
            RawValue::Plain(v) => v,
        })
    }
}

fn apply_moves(mut c: u8, m: u8) -> Result<u8, WireError> {
    // the order of the names in the codec: mu, nu, sigma
    if m & 1 != 0 {
        c ^= 1;
    }
    if m & 2 != 0 {
        c ^= 8;
    }
    if m & 4 != 0 {
        if c & 16 == 0 {
            return err(602, "settle cites a committed entry");
        }
        c &= !16;
    }
    Ok(c)
}

fn default_roles(roles: u8, rel: usize, ctx: Option<&Ctx>) -> u8 {
    if let Some(ctx) = ctx {
        return roles & ctx.mask;
    }
    let d = if rel == 0 { 8 } else { 1 }; // in: s; to, is, may: m (d-065)
    roles & d
}

fn dec_extras(rd: &mut Reader) -> Result<RawExtras, WireError> {
    let mask = rd.uvarint()?;
    if mask >> 16 != 0 {
        return err(122, "reserved extras bit");
    }
    let mut x = RawExtras { x: Extras { present: true, ..Default::default() }, refs: Vec::new() };
    for i in 0..16 {
        if mask & (1 << i) == 0 {
            continue;
        }
        match i {
            0 | 1 | 2 | 15 => x.refs.push((i, dec_ref(rd)?)),
            3 => {
                let flags = rd.byte()?;
                if flags & !3 != 0 {
                    return err(122, "reserved valid bits");
                }
                let mut v = Valid::default();
                if flags & 1 != 0 {
                    v.from = Some(rd.uvarint()?);
                }
                if flags & 2 != 0 {
                    v.until = Some(rd.uvarint()?);
                }
                x.x.valid = Some(v);
            }
            4 => x.x.uses = Some(rd.uvarint()?),
            5 => x.x.adjust = true,
            6 => x.x.reason = Some(rd.text()?),
            7 => {
                let b = rd.byte()?;
                if b > 1 {
                    return err(122, "unknown outcome");
                }
                x.x.outcome = Some(b);
            }
            8 => x.x.model = Some(rd.text()?),
            9 => x.x.horizon = Some(rd.text()?),
            10 => {
                let b = rd.byte()?;
                if b > 2 {
                    return err(122, "unknown reach");
                }
                x.x.reach = Some(b);
            }
            11 => {
                let clock = rd.text()?;
                let log = rd.text()?;
                let policy = hex(rd.take(32)?);
                let seed = hex(rd.take(32)?);
                let n = rd.uvarint()?;
                let mut roots = Vec::new();
                for _ in 0..n {
                    roots.push(rd.text()?);
                }
                let time_unit = rd.text()?;
                let tz = rd.text()?;
                x.x.genesis = Some(Genesis { clock, log, policy, seed, roots, time_unit, tz });
            }
            12 => {
                let b = rd.byte()?;
                if b > 18 {
                    return err(710, "step above 18 places");
                }
                x.x.step = Some(b);
            }
            13 => {
                let m = rd.byte()?;
                if m & 0xF0 != 0 {
                    return err(122, "reserved context mask bits");
                }
                x.x.context = Some((m, rd.uvarint()?));
            }
            _ => x.x.delegated = true, // 14
        }
    }
    Ok(x)
}

struct RawExtras {
    x: Extras,
    refs: Vec<(u32, RawRef)>,
}

#[allow(clippy::too_many_arguments)]
fn read_fact(
    rd: &mut Reader, lead: u8, pos: u64, facts: &[Fact], mut ctx: Option<Ctx>, st: &mut State,
) -> Result<(Fact, Option<Ctx>), WireError> {
    let fi = facts.len() as u64;
    if lead & F_H != 0 && lead & F_M != 0 {
        return err(124, "a move record carries no header");
    }
    let mut header: Option<(u8, Phase, bool, u8)> = None;
    let mut context = None;
    if lead & F_H != 0 {
        let (c, hb2) = (rd.byte()?, rd.byte()?);
        if c & 0x80 != 0 || hb2 & 0x01 != 0 {
            return err(122, "reserved header bit");
        }
        header = Some((c, Phase::from_bits(hb2 >> 6), hb2 & 0x20 != 0, (hb2 >> 1) & 0x0F));
    } else if fi == 0 && lead & F_M == 0 {
        let n = rd.uvarint()? as usize;
        if n >= st.contexts.len() {
            return err(128, "context number not assigned in this segment");
        }
        ctx = Some(st.contexts[n].clone());
        context = Some(n);
    }
    let mut moves = None;
    if lead & F_M != 0 {
        let m = rd.byte()?;
        if m == 0 || m & !7 != 0 {
            return err(122, "bad move code");
        }
        let cites = rd.uvarint()?;
        if cites == 0 {
            return err(125, "a move must cite an earlier entry");
        }
        moves = Some((m, cites));
    }
    // the effective header
    let (c, phase, est, roles) = if let Some(h) = header {
        h
    } else if let Some((m, cites)) = moves {
        let cited = pos.checked_sub(cites).and_then(|t| st.cells.get(&t));
        match cited {
            None => return err(125, "move cites an unknown position"),
            Some(cf) => (apply_moves(cf.c, m)?, cf.phase, cf.est, cf.roles),
        }
    } else if let Some(p) = facts.last() {
        (p.c, p.phase, p.est, p.roles)
    } else if let Some(cx) = &ctx {
        (cx.c, cx.phase, cx.est, cx.roles)
    } else {
        return err(123, "no header and no context");
    };
    let rel = rel_of(c);
    let carried: u8 = if lead & F_V != 0 {
        let mask = rd.byte()?;
        if mask & 0xF0 != 0 {
            return err(122, "reserved mask bits");
        }
        mask
    } else if moves.is_some() {
        0
    } else {
        default_roles(roles, rel, ctx.as_ref())
    };
    let mut slots: BTreeMap<char, Value> = BTreeMap::new();
    if let Some((_, cites)) = moves {
        slots = st.cells[&(pos - cites)].slots.clone();
    }
    for r in ROLES {
        if carried & role_bit(r) == 0 {
            continue;
        }
        if roles & role_bit(r) == 0 {
            return err(123, "value carried for an absent role");
        }
        let raw = dec_value(rd, rel, r)?;
        let v = st.value(raw, pos, fi, &r.to_string())?;
        slots.insert(r, v);
    }
    let mut missing = false;
    for r in ROLES {
        if roles & role_bit(r) == 0 || slots.contains_key(&r) {
            continue;
        }
        if let Some(v) = facts.last().and_then(|p| p.slots.get(&r)) {
            slots.insert(r, v.clone());
        } else if let Some(v) = ctx.as_ref().and_then(|cx| cx.slots.get(&r)) {
            slots.insert(r, v.clone());
        } else {
            missing = true;
        }
    }
    let t = if lead & F_T != 0 { rd.uvarint()? } else { ctx.as_ref().map_or(0, |cx| cx.cadence) };
    let mut links = Vec::new();
    if lead & F_L != 0 {
        let n = rd.uvarint()?;
        for _ in 0..n {
            let lb = rd.byte()?;
            let kind = (lb >> 4) as usize;
            if kind >= LINK_KINDS.len() {
                return err(122, "unknown link kind");
            }
            if LINK_KINDS[kind] == LinkKind::Peer {
                if lb & 0x0F != 0 {
                    return err(122, "reserved peer link bits");
                }
                let peer = rd.uvarint()?;
                let ppos = rd.uvarint()?;
                links.push(Link { kind: LinkKind::Peer, pos: ppos, fact: 0, peer: Some(peer) });
                continue;
            }
            let back = rd.uvarint()?;
            if back == 0 || back >= pos {
                return err(125, "a link must point back to an existing entry");
            }
            let mut tf = (lb & 0x0F) as u64;
            if tf == 15 {
                tf = rd.uvarint()?;
                if tf < 15 {
                    return err(122, "escaped fact index below 15");
                }
            }
            links.push(Link { kind: LINK_KINDS[kind], pos: pos - back, fact: tf, peer: None });
        }
    }
    let mut extras = Extras::default();
    if lead & F_X != 0 {
        let raw = dec_extras(rd)?;
        extras = raw.x;
        for (i, r) in raw.refs {
            let role = match i {
                0 => "rec",
                1 => "for",
                2 => "src",
                _ => "unit",
            };
            let id = st.identity(r, pos, fi, role)?;
            match i {
                0 => extras.rec = Some(id),
                1 => extras.for_ = Some(id),
                2 => extras.src = Some(id),
                _ => extras.unit = Some(id),
            }
        }
    }
    if missing && !(fi == 0 && extras.context.is_some()) {
        return err(123, "a role has no value and no context");
    }
    let rec_from_context = match &ctx {
        Some(cx) if cx.rec.is_some() && extras.rec.is_none() => cx.rec.clone(),
        _ => None,
    };
    let fact = Fact {
        c, phase, est, roles, via_header: header.is_some(), context, moves, slots, t, links, extras,
        rec_from_context,
    };
    Ok((fact, ctx))
}

/// Decode and resolve a whole log: verify the preamble, segments, seals and chain; resolve
/// headers, values, links and identities. Refuses with the codec's codes.
pub fn read_log(data: &[u8]) -> Result<Log, WireError> {
    let mut rd = Reader { b: data, i: 0 };
    let mut items = Vec::new();
    let mut entries = Vec::new();
    let (mut seg_start, mut prev) = (0usize, [0u8; 32]);
    let mut pos = 0u64;
    let mut first_segment = true;
    let mut st = State {
        register: Register::seed(), born: HashMap::new(), cells: HashMap::new(), contexts: Vec::new(), batch: None,
    };
    let mut first = true;
    while !rd.done() {
        let start = rd.i;
        let mut lead = rd.byte()?;
        if first && lead != 0x01 {
            return err(110, "the log must open with the preamble");
        }
        first = false;
        if lead & 0x80 != 0 {
            pos += 1;
            let mut facts: Vec<Fact> = Vec::new();
            let mut ctx = None;
            loop {
                let (f, c) = read_fact(&mut rd, lead, pos, &facts, ctx, &mut st)?;
                ctx = c;
                facts.push(f);
                if lead & F_C == 0 {
                    break;
                }
                lead = rd.byte()?;
                if lead & 0x80 == 0 {
                    return err(126, "a compound continuation must be a fact");
                }
            }
            st.cells.insert(pos, facts[0].clone());
            let raw = &data[start..rd.i];
            let f0 = &facts[0];
            if let Some((mask, cadence)) = f0.extras.context {
                if !f0.via_header {
                    return err(123, "a context entry states its own header");
                }
                st.contexts.push(Ctx {
                    c: f0.c, phase: f0.phase, est: f0.est, roles: f0.roles, slots: f0.slots.clone(), mask, cadence,
                    rec: f0.extras.rec.clone(),
                });
            }
            entries.push(Entry { pos, size: raw.len(), digest: sha256(&[raw]), facts });
            items.push(Item::Entry { pos });
            continue;
        }
        match lead {
            0x01 => {
                if start != 0 {
                    return err(110, "second preamble");
                }
                if rd.take(4)? != MAGIC || rd.byte()? != WIRE_VERSION {
                    return err(110, "bad magic or wire version");
                }
                items.push(Item::Preamble { kernel: hex(rd.take(32)?) });
            }
            0x02 => {
                seg_start = if first_segment { 0 } else { start };
                first_segment = false;
                if rd.take32()? != prev {
                    return err(201, "segment does not cite the previous chain");
                }
                st.contexts.clear();
                items.push(Item::Segment);
            }
            0x03 => {
                if st.batch.is_some() {
                    return err(127, "a batch is open at a seal");
                }
                let h = sha256(&[&data[seg_start..start]]);
                let (got_h, got_c) = (rd.take32()?, rd.take32()?);
                let chain = sha256(&[&prev, &h]);
                if got_h != h || got_c != chain {
                    return err(202, "seal or chain mismatch");
                }
                prev = chain;
                seg_start = rd.i;
                items.push(Item::Seal { chain });
            }
            0x06 => {
                let p = rd.uvarint()?;
                rd.take(32)?;
                let code = rd.uvarint()?;
                items.push(Item::Refusal { pos: p, code });
            }
            0x07 => {
                if st.batch.is_some() {
                    return err(127, "batches do not nest");
                }
                let mode = rd.byte()?;
                if mode > 1 {
                    return err(122, "unknown batch mode");
                }
                st.batch = Some(Batch { first: pos + 1 });
                items.push(Item::Batch { mode });
            }
            0x08 => {
                if st.batch.is_none() {
                    return err(127, "close without a batch");
                }
                st.batch = None;
                items.push(Item::Close);
            }
            other => return err(121, &format!("unknown control code {other:#04x}")),
        }
    }
    if st.batch.is_some() {
        return err(127, "the log ends inside a batch");
    }
    Ok(Log { items, entries, register: st.register })
}

pub fn hex_of(b: &[u8]) -> String {
    hex(b)
}
