//! The native v0.1c kernel (spec/versions/v0.1c.md section 13): bytes in, verdicts out.
//!
//! A port of kernel/v0.1c/kernel/kernel01c.py. Nothing here reads names or text: an identity is its
//! Register index, its kind is a Register index stated at birth or its role's default, and quantities
//! are whole steps. Guards and effects run in the reference kernel's order with its codes; a refused
//! single-fact entry keeps whatever the reference kernel would have kept, and compound entries and
//! all-or-nothing batches run on a copy.
// implements: v01c-native-kernel v01c-kernel-identities v01c-kernel-derivation v01c-kernel-births v01c-kernel-laws v01c-kernel-links v01c-kernel-guards v01c-kernel-authority v01c-kernel-effects v01c-kernel-pipeline v01c-kernel-genesis v01c-anchor-authority v01c-anchor-limits v01c-grant-amendment v01c-deference v01c-batches v01c-bookkeeping-entries v01c-grant-unit v01c-issuer v01c-several-roots v01c-anchor-reversal v01c-move-record

use crate::wire::{self, Act, Entry, Fact, Ident, Item as WireItem, LinkKind, Phase, Register, Valid, Value, WireError};
use std::collections::{BTreeMap, BTreeSet, HashMap};

pub const PRINCIPAL: u64 = 0;
pub const BOUNDARY: u64 = 1;
pub const KIND: u64 = 2;
pub const BOOK: u64 = 4;
pub const THING: u64 = 5;
pub const UNIT: u64 = 6;
pub const ITEM: u64 = 7;
pub const TIME: u64 = 8;
pub const PACKPROP: u64 = 9;
pub const PEER: u64 = 10;
pub const OUTSIDE: u64 = 11;
pub const ISSUER: u64 = 12;
/// No identity (the reference kernel's None).
pub const NONE: u64 = u64::MAX;
const CONTINUATION_BITS: u8 = 0b0011001;
pub const POLICIES: [&str; 13] = [
    "births.objects", "births.books", "births.kinds", "births.units", "births.principals", "class.inference",
    "ownership.for-without-grant", "resource.second-place", "issuer", "wire.type", "time.unit", "verbose-genesis",
    "step.limit",
];
const IN: usize = 0;
const IS: usize = 1;
const MAY: usize = 2;
const TO: usize = 3;

#[derive(Debug, Clone, PartialEq, Eq)]
pub struct Refusal {
    pub code: u32,
    pub reason: String,
}

fn no<T>(code: u32, reason: &str) -> Result<T, Refusal> {
    Err(Refusal { code, reason: reason.to_string() })
}

#[derive(Debug, Clone, PartialEq, Eq)]
pub struct Verdict {
    pub pos: u64,
    pub accepted: bool,
    pub code: u32,
    pub reason: String,
    pub warnings: Vec<u32>,
}

#[derive(Debug, Clone, PartialEq, Eq)]
pub enum Owner {
    Kernel,
    One(u64),
    Roots(Vec<u64>),
    Unset,
}

#[derive(Debug, Clone)]
pub struct Sym {
    pub kind: u64,
    pub owner: Owner,
    pub principal: bool,
    pub resource: bool,
}

/// The unit a limit counts in: the log's time unit, or a unit's Register index.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum LimitUnit {
    Time,
    Unit(u64),
}

pub type Limit = Option<(LimitUnit, i64)>;

#[derive(Debug, Clone)]
pub struct Grant {
    pub pos: u64,
    pub holder: u64,
    pub over: u64,
    pub actions: Vec<Act>,
    pub limit: Limit,
    pub uses: Option<i64>,
    pub valid: Option<Valid>,
    pub granter: u64,
    pub parent: Option<u64>,
    pub live: bool,
    pub delegated: bool,
}

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum ItemKind {
    Genesis,
    Context,
    Bookkeeping,
    Amend,
    Retire,
    Pending,
    InProgress,
    Reading,
    Establishment,
}

impl ItemKind {
    pub fn name(self) -> &'static str {
        match self {
            ItemKind::Genesis => "genesis",
            ItemKind::Context => "context",
            ItemKind::Bookkeeping => "bookkeeping",
            ItemKind::Amend => "amend",
            ItemKind::Retire => "retire",
            ItemKind::Pending => "pending",
            ItemKind::InProgress => "inprogress",
            ItemKind::Reading => "reading",
            ItemKind::Establishment => "establishment",
        }
    }
}

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum LinkState {
    End,
    Settle,
    Undo,
    SameAct,
    OtherSide,
    Retire,
}

#[derive(Debug, Clone)]
pub struct Item {
    pub pos: u64,
    pub c: u8,
    pub phase: Phase,
    pub actor: u64,
    pub rec: u64,
    pub fact: Fact,
    pub slots: BTreeMap<char, u64>,
    pub kind: ItemKind,
    pub state: &'static str,
    pub link: Option<LinkState>,
    pub target: Option<u64>,
    /// A time anchor: the time it set.
    pub anchor: Option<i64>,
    /// A time anchor: the grant it was made under, if any.
    pub grant: Option<u64>,
}

impl Item {
    fn new(pos: u64, c: u8, phase: Phase, actor: u64, rec: u64, fact: &Fact, slots: BTreeMap<char, u64>, kind: ItemKind) -> Item {
        Item { pos, c, phase, actor, rec, fact: fact.clone(), slots, kind, state: "live", link: None, target: None, anchor: None, grant: None }
    }
    fn slot(&self, r: char) -> u64 {
        self.slots.get(&r).copied().unwrap_or(NONE)
    }
    fn m_steps(&self) -> Option<u64> {
        self.fact.slots.get(&'m').and_then(Value::steps)
    }
}

/// A use of an evidence link that may happen once.
#[derive(Debug, Clone, PartialEq, Eq, PartialOrd, Ord)]
pub enum Used {
    Records(u64, u64),
    Actuates(u64),
    Acknowledges(u64),
}

#[derive(Clone, Copy, PartialEq, Eq)]
enum Hold {
    Ok,
    Exceeds,
    None,
}

type Births = BTreeMap<u64, Sym>;

/// Resolves a policy pack's hash (hex) to its policies.
pub type PolicyResolver = dyn Fn(&str) -> Option<HashMap<String, String>>;

#[derive(Clone)]
pub struct Kernel {
    pub kernel_hash: Option<String>,
    pub sym: BTreeMap<u64, Sym>,
    pub roots: Vec<u64>,
    pub log: u64,
    pub policy: HashMap<String, String>,
    pub time: Option<i64>,
    /// [auth, obs]: (book, unit) -> steps
    pub books: [BTreeMap<(u64, u64), i64>; 2],
    pub reserved: BTreeMap<(u64, u64), i64>,
    /// [auth, obs]: thing -> boundary -> position
    pub members: [BTreeMap<u64, BTreeMap<u64, u64>>; 2],
    /// [auth, obs]: (subject, object) -> whether a value stands
    pub reg: [BTreeMap<(u64, u64), bool>; 2],
    pub items: BTreeMap<u64, Item>,
    pub grants: Vec<Grant>,
    pub used: BTreeSet<Used>,
    pub steps: BTreeMap<u64, u8>,
    pub verdicts: BTreeMap<u64, Verdict>,
    pub warnings: BTreeMap<u64, Vec<u32>>,
    pub packs: usize,
    pub peers: usize,
    pub issuers: BTreeSet<u64>,
    pub register: Option<std::rc::Rc<Register>>,
    pos: u64,
    under: Option<u64>,
}

fn same(a: &[Act], b: &[Act]) -> bool {
    a.iter().all(|x| b.contains(x))
}

fn within(amount: Limit, lim: Limit) -> bool {
    match (amount, lim) {
        (_, None) => true,
        (None, _) => false,
        (Some((ua, a)), Some((ul, l))) => ua == ul && a <= l,
    }
}

fn min_limit(a: Limit, b: Limit) -> Limit {
    match (a, b) {
        (None, b) => b,
        (a, None) => a,
        (Some((ua, x)), Some((ub, y))) => Some(if ua == ub { (ua, x.min(y)) } else { (ua, -1) }),
    }
}

fn id_of(v: Option<&Value>) -> u64 {
    match v {
        Some(Value::Ident(i)) => i.reg.unwrap_or(NONE),
        _ => NONE,
    }
}

fn ident_reg(i: &Ident) -> u64 {
    i.reg.unwrap_or(NONE)
}

fn valid_nonempty(v: &Option<Valid>) -> Option<&Valid> {
    v.as_ref().filter(|v| v.from.is_some() || v.until.is_some())
}

fn truthy(s: &Option<String>) -> bool {
    s.as_ref().map_or(false, |s| !s.is_empty())
}

impl Kernel {
    pub fn new() -> Kernel {
        let mut sym = BTreeMap::new();
        for i in [PRINCIPAL, BOUNDARY, KIND, 3, BOOK, THING, UNIT, ITEM, OUTSIDE] {
            sym.insert(i, Sym { kind: KIND, owner: Owner::Kernel, principal: false, resource: i == ITEM });
        }
        Kernel {
            kernel_hash: None, sym, roots: Vec::new(), log: NONE, policy: HashMap::new(), time: None,
            books: [BTreeMap::new(), BTreeMap::new()], reserved: BTreeMap::new(),
            members: [BTreeMap::new(), BTreeMap::new()], reg: [BTreeMap::new(), BTreeMap::new()],
            items: BTreeMap::new(), grants: Vec::new(), used: BTreeSet::new(), steps: BTreeMap::new(),
            verdicts: BTreeMap::new(), warnings: BTreeMap::new(), packs: 0, peers: 0, issuers: BTreeSet::new(),
            register: None, pos: 0, under: None,
        }
    }

    // ------------------------------------------------------------ the log
    /// Run a whole log. The wire stage refuses with a WireError; the kernel gives a verdict per entry.
    pub fn run(&mut self, data: &[u8], resolve: &PolicyResolver) -> Result<&BTreeMap<u64, Verdict>, WireError> {
        let log = wire::read_log(data)?;
        if self.kernel_hash.is_none() {
            if let Some(WireItem::Preamble { kernel }) = log.items.first() {
                self.kernel_hash = Some(kernel.clone());
            }
        }
        self.register = Some(std::rc::Rc::new(log.register));
        let by_pos: HashMap<u64, &Entry> = log.entries.iter().map(|e| (e.pos, e)).collect();
        let mut batch: Option<(u8, Vec<u64>)> = None;
        for it in &log.items {
            match it {
                WireItem::Batch { mode } => batch = Some((*mode, Vec::new())),
                WireItem::Close => {
                    if let Some((mode, ps)) = batch.take() {
                        let es: Vec<&Entry> = ps.iter().map(|p| by_pos[p]).collect();
                        self.batch(mode, &es, resolve);
                    }
                }
                WireItem::Entry { pos } => {
                    if let Some((_, ps)) = batch.as_mut() {
                        ps.push(*pos);
                    } else {
                        let v = self.submit(by_pos[pos], resolve);
                        self.verdicts.insert(*pos, v);
                    }
                }
                _ => {}
            }
        }
        Ok(&self.verdicts)
    }

    fn batch(&mut self, mode: u8, entries: &[&Entry], resolve: &PolicyResolver) {
        if mode == 1 {
            for e in entries {
                let v = self.submit(e, resolve);
                self.verdicts.insert(e.pos, v);
            }
            return;
        }
        let mut work = self.clone();
        let results: Vec<Verdict> = entries.iter().map(|e| work.submit(e, resolve)).collect();
        match results.iter().find(|r| !r.accepted) {
            None => {
                *self = work;
                for r in results {
                    self.verdicts.insert(r.pos, r);
                }
            }
            Some(bad) => {
                let (code, reason) = (bad.code, format!("batch refused: entry {} ({})", bad.pos, bad.reason));
                for e in entries {
                    self.verdicts.insert(e.pos, Verdict { pos: e.pos, accepted: false, code, reason: reason.clone(), warnings: vec![] });
                }
            }
        }
    }

    /// Judge one entry. A compound entry runs on a copy and is kept only if every fact is accepted.
    pub fn submit(&mut self, entry: &Entry, resolve: &PolicyResolver) -> Verdict {
        let pos = entry.pos;
        self.pos = pos;
        let result = if entry.facts.len() > 1 {
            let mut work = self.clone();
            let r = work.judge(pos, &entry.facts, resolve);
            if r.is_ok() {
                *self = work;
            }
            r
        } else {
            self.judge(pos, &entry.facts, resolve)
        };
        match result {
            Err(r) => Verdict { pos, accepted: false, code: r.code, reason: r.reason, warnings: vec![] },
            Ok(()) => Verdict {
                pos, accepted: true, code: 0, reason: String::new(),
                warnings: self.warnings.get(&pos).cloned().unwrap_or_default(),
            },
        }
    }

    fn judge(&mut self, pos: u64, facts: &[Fact], resolve: &PolicyResolver) -> Result<(), Refusal> {
        if facts[0].extras.genesis.is_some() {
            return self.genesis(pos, facts, resolve);
        }
        for f in facts {
            self.fact(pos, f, resolve)?;
        }
        Ok(())
    }

    // ------------------------------------------------------------ helpers
    fn register(&self) -> &Register {
        self.register.as_ref().expect("run sets the register")
    }

    fn pol(&self, k: &str) -> Option<&str> {
        self.policy.get(k).map(String::as_str)
    }

    fn step_limit(&self) -> u64 {
        self.pol("step.limit").and_then(|s| s.parse().ok()).unwrap_or(100000)
    }

    fn born_here(i: &Ident, pos: u64) -> bool {
        i.id.starts_with(&format!("{pos}."))
    }

    /// A new identity: kind as stated or the role default; owner per section 13.3.
    fn birth(&self, x: Option<&Value>, pos: u64, default_kind: u64, actor: u64, births: &mut Births, principal: bool) -> Result<u64, Refusal> {
        let ident = x.and_then(Value::ident);
        self.birth_ident(ident, pos, default_kind, actor, births, principal)
    }

    fn birth_ident(&self, ident: Option<&Ident>, pos: u64, default_kind: u64, actor: u64, births: &mut Births, principal: bool) -> Result<u64, Refusal> {
        let reg = ident.map_or(NONE, ident_reg);
        if self.sym.contains_key(&reg) || births.contains_key(&reg) {
            return Ok(reg);
        }
        let here = ident.map_or(false, |i| Self::born_here(i, pos));
        if !here && (reg == NONE || reg as usize >= self.register().len()) {
            return no(400, &format!("Register {reg} is not known"));
        }
        // Born here, or born by an entry that was refused: its index stays taken (P9), and the identity
        // is born where it is next used, with the kind its first birth stated (P14).
        let kind = if here {
            ident.and_then(|i| i.kind).unwrap_or(default_kind)
        } else {
            self.register().kinds[reg as usize].unwrap_or(default_kind)
        };
        if !self.sym.contains_key(&kind) && !births.contains_key(&kind) {
            if self.pol("births.kinds") != Some("allow") {
                return no(401, "kind births are not allowed (births.kinds)");
            }
            births.insert(kind, Sym { kind: KIND, owner: Owner::Roots(self.roots.clone()), principal: false, resource: false });
        }
        let owner = if kind == OUTSIDE {
            Owner::Roots(self.roots.clone())
        } else if principal {
            Owner::One(reg)
        } else if actor == NONE {
            Owner::Unset
        } else {
            Owner::One(actor)
        };
        let pol = if principal {
            "births.principals"
        } else if kind == UNIT {
            "births.units"
        } else if kind == BOOK || kind == OUTSIDE {
            "births.books"
        } else {
            "births.objects"
        };
        if self.pol(pol) != Some("allow") {
            return no(401, &format!("Register {reg} has not been declared ({pol})"));
        }
        births.insert(reg, Sym { kind, owner, principal, resource: false });
        Ok(reg)
    }

    fn look<'a>(&'a self, reg: u64, births: &'a Births) -> Option<&'a Sym> {
        births.get(&reg).or_else(|| self.sym.get(&reg))
    }

    fn owns(&self, who: u64, reg: u64, births: &Births) -> bool {
        match self.look(reg, births) {
            None => false,
            Some(s) => match &s.owner {
                Owner::One(o) => *o == who,
                Owner::Roots(rs) => rs.contains(&who),
                Owner::Unset => who == NONE,
                Owner::Kernel => false,
            },
        }
    }

    fn root(&self, who: u64) -> bool {
        self.roots.contains(&who)
    }

    fn resource(&self, reg: u64, births: &Births) -> bool {
        self.look(reg, births).and_then(|s| self.look(s.kind, births)).map_or(false, |k| k.resource)
    }

    fn is_issuer(&self, book: u64, unit: u64, births: &Births) -> bool {
        if self.look(book, births).map_or(false, |s| s.kind == OUTSIDE) {
            return true;
        }
        self.issuers.contains(&book) && !self.resource(unit, births)
    }

    /// A grant's limit counts steps of the unit it names; an anchoring grant counts the time unit;
    /// a limit with neither is refused (412). d-089.
    fn grant_limit(&self, f: &Fact, actions: &[Act]) -> Result<Limit, Refusal> {
        let m = match f.slots.get(&'m').and_then(Value::steps) {
            None if !f.slots.contains_key(&'m') => return Ok(None),
            m => m.unwrap_or(0) as i64,
        };
        if let Some(u) = &f.extras.unit {
            return Ok(Some((LimitUnit::Unit(ident_reg(u)), m)));
        }
        if actions.contains(&Act::ANCHOR) {
            return Ok(Some((LimitUnit::Time, m)));
        }
        no(412, "a grant's limit names no unit")
    }

    // ------------------------------------------------------------ authority
    fn grant_at(&self, pos: u64) -> Option<usize> {
        self.grants.iter().position(|g| g.pos == pos)
    }

    fn grant_live(&self, gi: usize, depth: u64) -> Result<bool, Refusal> {
        let g = &self.grants[gi];
        if !g.live || g.uses == Some(0) {
            return Ok(false);
        }
        if let Some(v) = valid_nonempty(&g.valid) {
            match self.time {
                None => return Ok(false),
                Some(t) => {
                    if v.from.map_or(false, |f| t < f as i64) || v.until.map_or(false, |u| t > u as i64) {
                        return Ok(false);
                    }
                }
            }
        }
        let parent = match g.parent {
            None => return Ok(true),
            Some(p) => p,
        };
        if depth > self.step_limit() {
            return no(708, "step limit reached while tracing authority");
        }
        match self.grant_at(parent) {
            None => Ok(false),
            Some(pi) => self.grant_live(pi, depth + 1),
        }
    }

    fn effective(&self, gi: usize, depth: u64) -> (Vec<Act>, Limit) {
        let g = &self.grants[gi];
        let (acts, lim) = (g.actions.clone(), g.limit);
        let parent = match g.parent {
            Some(p) if depth <= self.step_limit() => p,
            _ => return (acts, lim),
        };
        match self.grant_at(parent) {
            None => (Vec::new(), lim),
            Some(pi) => {
                let (pa, pl) = self.effective(pi, depth + 1);
                (acts.into_iter().filter(|a| pa.contains(a)).collect(), min_limit(lim, pl))
            }
        }
    }

    fn holds(&self, actor: u64, over: u64, actions: &[Act], limit: Limit, births: &Births, clip: bool) -> Result<(Hold, Option<usize>), Refusal> {
        if self.root(actor) || self.owns(actor, over, births) {
            return Ok((Hold::Ok, None));
        }
        let mut found = false;
        for gi in 0..self.grants.len() {
            let g = &self.grants[gi];
            if g.holder != actor || g.over != over || !self.grant_live(gi, 0)? {
                continue;
            }
            if let Some(u) = self.under {
                if g.pos != u {
                    continue;
                }
            }
            found = true;
            let (acts, lim) = if clip { self.effective(gi, 0) } else { (g.actions.clone(), g.limit) };
            if same(actions, &acts) && within(limit, lim) {
                return Ok((Hold::Ok, Some(gi)));
            }
        }
        Ok((if found { Hold::Exceeds } else { Hold::None }, None))
    }

    fn guard_rights(&mut self, rec: u64, actor: u64, births: &Births) -> Result<(), Refusal> {
        let under = self.under.take();
        let r = (|| {
            if !self.root(rec) && self.holds(rec, self.log, &[Act::RECORD], None, births, true)?.0 != Hold::Ok {
                return no(709, "the recorder holds no right to write to this log");
            }
            if rec != actor && self.holds(rec, actor, &[Act::RECORD], None, births, true)?.0 != Hold::Ok {
                return no(706, "the recorder holds no grant to record for the actor");
            }
            Ok(())
        })();
        self.under = under;
        r
    }

    // ------------------------------------------------------------ one fact
    fn fact(&mut self, pos: u64, f: &Fact, resolve: &PolicyResolver) -> Result<(), Refusal> {
        let x = &f.extras;
        self.under = None;
        if x.genesis.is_some() {
            return self.genesis(pos, std::slice::from_ref(f), resolve);
        }
        if self.roots.is_empty() {
            return no(210, "the first entry must be GENESIS");
        }
        if x.rec.is_none() && f.rec_from_context.is_none() {
            return no(403, "every entry names its recorder (rec)");
        }
        let rel = wire::rel_of(f.c);
        if rel == IS {
            if let Some(Value::Ident(k)) = f.slots.get(&'k') {
                if matches!(k.reg, Some(TIME | PACKPROP | PEER | ISSUER)) {
                    return self.bookkeeping(pos, f);
                }
            }
        }
        if x.context.is_some() {
            let (rec, actor) = self.actor(f, &mut Births::new())?;
            self.items.insert(pos, Item::new(pos, f.c, f.phase, actor, rec, f, BTreeMap::new(), ItemKind::Context));
            return Ok(());
        }
        if rel == MAY && x.adjust && f.links.iter().any(|l| l.kind == LinkKind::Cites) {
            self.amend(pos, f)?;
        } else {
            self.entry(pos, f, rel)?;
        }
        self.deference(pos, f);
        Ok(())
    }

    fn actor(&self, f: &Fact, births: &mut Births) -> Result<(u64, u64), Refusal> {
        let rec_x = f.extras.rec.as_ref().or(f.rec_from_context.as_ref());
        let rec = self.birth_ident(rec_x, self.pos, PRINCIPAL, NONE, births, true)?;
        let actor = match &f.extras.for_ {
            Some(fx) => self.birth_ident(Some(fx), self.pos, PRINCIPAL, rec, births, true)?,
            None => rec,
        };
        for who in [rec, actor] {
            if self.look(who, births).is_none() {
                return no(403, "the recorder or actor is not known to this log");
            }
        }
        Ok((rec, actor))
    }

    fn genesis(&mut self, pos: u64, facts: &[Fact], resolve: &PolicyResolver) -> Result<(), Refusal> {
        let f = &facts[0];
        if !self.roots.is_empty() {
            return no(211, "a log has one GENESIS");
        }
        if pos != 1 {
            return no(210, "GENESIS must be the first entry");
        }
        let g = f.extras.genesis.as_ref().expect("a GENESIS fact");
        if g.roots.is_empty() {
            return no(212, "GENESIS must name at least one root");
        }
        if Some(&g.seed) != self.kernel_hash.as_ref() {
            return no(200, "GENESIS seed is not this kernel");
        }
        let policy = match resolve(&g.policy) {
            Some(p) if !p.is_empty() && POLICIES.iter().all(|k| p.contains_key(*k)) => p,
            _ => return no(213, "the policy pack is missing or does not state every policy"),
        };
        self.policy = policy;
        let rec_i = f.extras.rec.as_ref();
        let rec = rec_i.map_or(NONE, ident_reg);
        self.roots = vec![rec];
        let mut births = Births::new();
        let kind = rec_i.and_then(|i| i.kind).unwrap_or(PRINCIPAL);
        if !self.sym.contains_key(&kind) {
            births.insert(kind, Sym { kind: KIND, owner: Owner::Roots(self.roots.clone()), principal: false, resource: false });
        }
        births.insert(rec, Sym { kind, owner: Owner::One(rec), principal: true, resource: false });
        let log_i = f.slots.get(&'s').and_then(Value::ident);
        self.log = log_i.map_or(NONE, ident_reg);
        let lk = log_i.and_then(|i| i.kind).unwrap_or(BOUNDARY);
        if !self.sym.contains_key(&lk) && !births.contains_key(&lk) {
            births.insert(lk, Sym { kind: KIND, owner: Owner::Roots(self.roots.clone()), principal: false, resource: false });
        }
        births.insert(self.log, Sym { kind: lk, owner: Owner::Roots(self.roots.clone()), principal: false, resource: false });
        // Further facts each birth a principal into the log; each is a root (d-091).
        for ff in &facts[1..] {
            let s = ff.slots.get(&'s').and_then(Value::ident);
            let ok = wire::rel_of(ff.c) == IN
                && s.is_some()
                && id_of(ff.slots.get(&'o')) == self.log
                && s.map_or(false, |s| Self::born_here(s, pos));
            if !ok {
                return no(212, "a further GENESIS fact births a root into the log");
            }
            let s = s.expect("checked");
            let r = ident_reg(s);
            let k = s.kind.unwrap_or(PRINCIPAL);
            if !self.sym.contains_key(&k) && !births.contains_key(&k) {
                births.insert(k, Sym { kind: KIND, owner: Owner::Unset, principal: false, resource: false });
            }
            births.insert(r, Sym { kind: k, owner: Owner::One(r), principal: true, resource: false });
            self.roots.push(r);
        }
        for s in births.values_mut() {
            if s.kind == KIND && s.owner == Owner::Unset {
                s.owner = Owner::Roots(self.roots.clone());
            }
        }
        self.sym.extend(births);
        for r in self.roots.clone() {
            self.members[0].entry(r).or_default().insert(self.log, 1);
        }
        self.items.insert(pos, Item::new(pos, 0, Phase::Instant, rec, rec, f, BTreeMap::new(), ItemKind::Genesis));
        Ok(())
    }

    /// The position a fact continues: the entry a move record cites (its fact 0, section 2.11), else its
    /// cites link.
    fn cited(pos: u64, f: &Fact) -> Option<u64> {
        if let Some((_, back)) = f.moves {
            return Some(pos - back);
        }
        f.links.iter().find(|l| l.kind == LinkKind::Cites).map(|l| l.pos)
    }

    /// mu on a time anchor (section 6): the clock returns to the previous live anchor. Only a time anchor
    /// can be continued; any other move or citation of a bookkeeping entry is refused.
    fn reverse_anchor(&mut self, pos: u64, f: &Fact, rec: u64, actor: u64, prop: u64, cited: Option<u64>) -> Result<(), Refusal> {
        let cited = match cited {
            None => return no(600, "an undo cites the entry it undoes"),
            Some(c) => c,
        };
        let t = match self.items.get(&cited) {
            Some(t) if t.kind != ItemKind::Genesis => t.clone(),
            _ => return no(600, "cites: no such entry"),
        };
        if prop != TIME || t.anchor.is_none() || f.c ^ t.c != 1 {
            return no(601, "of bookkeeping entries, only a time anchor can be continued, and only by undoing it");
        }
        if t.state != "live" {
            return no(602, "the anchor is already undone");
        }
        let granter = t.grant.and_then(|gp| self.grants.iter().find(|g| g.pos == gp)).map(|g| g.granter);
        if !(self.root(actor) || granter == Some(actor)) {
            return no(705, "only a root or the granter of the anchor's grant may reverse it");
        }
        self.items.get_mut(&cited).expect("present").state = "undone";
        self.time = self.items.values().filter(|i| i.anchor.is_some() && i.state == "live").max_by_key(|i| i.pos).and_then(|i| i.anchor);
        let mut it = Item::new(pos, f.c, f.phase, actor, rec, f, BTreeMap::new(), ItemKind::Bookkeeping);
        it.link = Some(LinkState::Undo);
        it.target = Some(t.pos);
        self.items.insert(pos, it);
        Ok(())
    }

    fn bookkeeping(&mut self, pos: u64, f: &Fact) -> Result<(), Refusal> {
        let (rec, actor) = self.actor(f, &mut Births::new())?;
        let prop = id_of(f.slots.get(&'k'));
        let m = f.slots.get(&'m');
        let none = Births::new();
        let cited = Self::cited(pos, f);
        if f.c & 1 == 1 || cited.is_some() {
            return self.reverse_anchor(pos, f, rec, actor, prop, cited);
        }
        if prop == ISSUER {
            if !self.root(actor) {
                return no(705, "only a root may declare an issuer");
            }
            let book = id_of(f.slots.get(&'s'));
            if !self.sym.contains_key(&book) {
                return no(400, "the book is not known");
            }
            if matches!(m, Some(Value::Int(n)) if *n != 0) {
                self.issuers.insert(book);
            } else {
                self.issuers.remove(&book);
            }
            let slots = BTreeMap::from([('s', book)]);
            self.items.insert(pos, Item::new(pos, f.c, f.phase, actor, rec, f, slots, ItemKind::Bookkeeping));
            return Ok(());
        }
        if prop == PACKPROP || prop == PEER {
            let (action, name) = if prop == PACKPROP { (Act::BIND, "bind") } else { (Act::RECORD, "record") };
            if !self.root(actor) && self.holds(actor, self.log, &[action], None, &none, true)?.0 != Hold::Ok {
                return no(705, &format!("no authority to {name} in this log"));
            }
            if prop == PACKPROP {
                self.packs += 1;
            } else {
                self.peers += 1;
            }
        } else {
            let t = match m {
                Some(Value::Int(t)) => *t,
                _ => return no(102, "time anchor not readable"),
            };
            if self.time.map_or(false, |now| t < now) {
                return no(203, "time anchor goes backwards");
            }
            let mut used = None;
            if !self.root(actor) {
                if self.holds(actor, self.log, &[Act::ANCHOR], Some((LimitUnit::Time, 0)), &none, true)?.0 != Hold::Ok {
                    return no(705, "no authority to anchor time in this log");
                }
                let advance = Some((LimitUnit::Time, t - self.time.unwrap_or(t)));
                let (verdict, g) = self.holds(actor, self.log, &[Act::ANCHOR], advance, &none, true)?;
                if verdict != Hold::Ok {
                    return no(715, "the anchor advances the clock past its grant's limit");
                }
                if let Some(gi) = g {
                    used = Some(self.grants[gi].pos);
                    if let Some(u) = self.grants[gi].uses.as_mut() {
                        *u -= 1;
                    }
                }
            }
            self.time = Some(t);
            let mut it = Item::new(pos, f.c, f.phase, actor, rec, f, BTreeMap::new(), ItemKind::Bookkeeping);
            it.anchor = Some(t);
            it.grant = used;
            self.items.insert(pos, it);
            return Ok(());
        }
        self.items.insert(pos, Item::new(pos, f.c, f.phase, actor, rec, f, BTreeMap::new(), ItemKind::Bookkeeping));
        Ok(())
    }

    fn amend(&mut self, pos: u64, f: &Fact) -> Result<(), Refusal> {
        let (rec, actor) = self.actor(f, &mut Births::new())?;
        let cited = f.links.iter().find(|l| l.kind == LinkKind::Cites).map(|l| l.pos).expect("a cites link");
        let gi = match self.grant_at(cited) {
            Some(gi) if self.grants[gi].live => gi,
            _ => return no(601, "adjust must cite a live grant"),
        };
        let g = self.grants[gi].clone();
        if id_of(f.slots.get(&'s')) != g.holder {
            return no(601, "an amendment names the same holder as its grant");
        }
        let acts = match f.slots.get(&'k') {
            Some(Value::Actions(a)) => a.clone(),
            _ => g.actions.clone(),
        };
        let lim = if f.slots.contains_key(&'m') && f.extras.unit.is_none() && g.limit.is_some() {
            let m = f.slots.get(&'m').and_then(Value::steps).unwrap_or(0) as i64;
            Some((g.limit.expect("some").0, m)) // an amendment keeps the grant's unit
        } else if f.slots.contains_key(&'m') {
            self.grant_limit(f, &acts)?
        } else {
            g.limit
        };
        let uses = f.extras.uses.map(|u| u as i64).or(g.uses);
        let le = |a: Option<i64>, b: Option<i64>| b.is_none() || (a.is_some() && a <= b);
        let none = Births::new();
        if same(&acts, &g.actions) && within(lim, g.limit) && le(uses, g.uses) {
            if !(actor == g.granter || actor == g.holder || self.root(actor) || self.owns(actor, g.over, &none)) {
                return no(705, "no standing to amend this grant");
            }
        } else if self.holds(actor, g.over, &acts, lim, &none, false)?.0 != Hold::Ok || (actor == g.holder && !self.root(actor)) {
            return no(707, "a widened grant exceeds what the amender holds");
        }
        let gm = &mut self.grants[gi];
        gm.actions = acts;
        gm.limit = lim;
        gm.uses = uses;
        let mut slots = BTreeMap::new();
        if g.over != NONE {
            slots.insert('o', g.over);
        }
        self.items.insert(pos, Item::new(pos, f.c, f.phase, actor, rec, f, slots, ItemKind::Amend));
        Ok(())
    }

    fn deference(&mut self, pos: u64, f: &Fact) {
        let it = match self.items.get(&pos) {
            Some(it) if !matches!(it.kind, ItemKind::Genesis | ItemKind::Context | ItemKind::Bookkeeping) => it,
            _ => return,
        };
        let touched: BTreeSet<u64> = it.slots.values().copied().filter(|v| *v != NONE).collect();
        let actor = it.actor;
        let mut out = Vec::new();
        for g in &self.grants {
            if !(g.delegated && g.live && touched.contains(&g.over) && actor != g.holder) {
                continue;
            }
            let mut above = BTreeSet::from([g.granter]);
            let mut p = Some(g);
            while let Some(pg) = p {
                let Some(parent) = pg.parent else { break };
                p = self.grants.iter().find(|y| y.pos == parent);
                if let Some(pp) = p {
                    above.insert(pp.granter);
                }
            }
            if self.root(actor) || above.contains(&actor) {
                out.push(950);
                let level = self.pol("deference").unwrap_or("warn");
                if level == "reason" && f.extras.reason.is_none() {
                    out.push(951);
                }
                if level == "acknowledge" {
                    out.push(952);
                }
            }
        }
        if !out.is_empty() {
            self.warnings.insert(pos, out);
        }
    }

    // ------------------------------------------------------------ ordinary entries
    fn entry(&mut self, pos: u64, f: &Fact, rel: usize) -> Result<(), Refusal> {
        let (c, phase, sl, x) = (f.c, f.phase, &f.slots, &f.extras);
        let (ff, s_, m_, o_, d_) = (c >> 6 & 1, c >> 5 & 1, c >> 4 & 1, c >> 3 & 1, c & 1);
        let mut births = Births::new();
        let (rec, actor) = self.actor(f, &mut births)?;
        let links = &f.links;
        let cites = Self::cited(pos, f); // a move record's citation or a cites link (d-070, 13.5)

        // identities and births (13.3) ------------------------------------------
        let mut slots: BTreeMap<char, u64> = BTreeMap::new();
        let located = sl.contains_key(&'m');
        if rel == TO {
            for (r, d) in [('s', BOOK), ('o', BOOK), ('k', UNIT)] {
                if sl.contains_key(&r) {
                    let v = self.birth(sl.get(&r), pos, d, actor, &mut births, false)?;
                    slots.insert(r, v);
                }
            }
            if let (Some(&k), Some(step)) = (slots.get(&'k'), x.step) {
                if births.contains_key(&k) {
                    self.steps.insert(k, step);
                }
            }
        } else if rel == IN {
            let mut member_default = THING;
            if sl.contains_key(&'k') {
                let kreg = id_of(sl.get(&'k'));
                if !self.sym.contains_key(&kreg) && !births.contains_key(&kreg) {
                    if self.pol("births.kinds") != Some("allow") {
                        return no(401, "kind births are not allowed (births.kinds)");
                    }
                    births.insert(kreg, Sym { kind: KIND, owner: Owner::Roots(self.roots.clone()), principal: false, resource: located });
                }
                member_default = kreg;
                slots.insert('k', kreg);
            } else if located {
                member_default = ITEM;
            }
            if sl.contains_key(&'s') {
                let v = self.birth(sl.get(&'s'), pos, member_default, actor, &mut births, false)?;
                slots.insert('s', v);
            }
            if sl.contains_key(&'o') {
                let v = self.birth(sl.get(&'o'), pos, BOUNDARY, actor, &mut births, false)?;
                slots.insert('o', v);
            }
            if sl.contains_key(&'m') {
                let v = self.birth(sl.get(&'m'), pos, THING, actor, &mut births, false)?;
                slots.insert('m', v);
            }
        } else if rel == IS {
            for r in ['s', 'o'] {
                if sl.contains_key(&r) {
                    let v = self.birth(sl.get(&r), pos, THING, actor, &mut births, false)?;
                    slots.insert(r, v);
                }
            }
            if sl.contains_key(&'k') {
                let kreg = id_of(sl.get(&'k'));
                if !self.sym.contains_key(&kreg) && !births.contains_key(&kreg) {
                    births.insert(kreg, Sym { kind: KIND, owner: Owner::Roots(self.roots.clone()), principal: false, resource: false });
                }
                slots.insert('k', kreg);
            }
        } else {
            if sl.contains_key(&'s') {
                let v = self.birth(sl.get(&'s'), pos, PRINCIPAL, actor, &mut births, true)?;
                slots.insert('s', v);
            }
            if sl.contains_key(&'o') {
                let d = if id_of(sl.get(&'o')) == self.log { BOUNDARY } else { THING };
                let v = self.birth(sl.get(&'o'), pos, d, actor, &mut births, false)?;
                slots.insert('o', v);
            }
            if let Some(u) = &x.unit {
                let u = self.birth_ident(Some(u), pos, UNIT, actor, &mut births, false)?;
                if let Some(step) = x.step {
                    if births.contains_key(&u) {
                        self.steps.insert(u, step);
                    }
                }
            }
        }
        if let Some(src) = &x.src {
            let v = self.birth_ident(Some(src), pos, PRINCIPAL, actor, &mut births, true)?;
            slots.insert('S', v); // src: kept with the item, read by deference
        }

        // derivation (13.2) ---------------------------------------------------------
        if ff == 1 && x.src.is_none() {
            return no(701, "a reported entry must name its source (src)");
        }
        let s = match slots.get(&'s') {
            Some(&s) => s,
            None => return no(501, "the subject is absent, so O cannot be derived"),
        };
        let d_f = u8::from(x.src.is_some());
        let d_s = u8::from(self.resource(s, &births));
        let d_o = u8::from(!self.owns(actor, s, &births));
        if (d_f, d_s, d_o) != (ff, s_, o_) {
            return no(500, &format!("stored F={ff} S={s_} O={o_} but the log gives F={d_f} S={d_s} O={d_o}"));
        }
        let part = ff as usize;
        let get = |slots: &BTreeMap<char, u64>, r: char| slots.get(&r).copied().unwrap_or(NONE);
        let o_or_s = |slots: &BTreeMap<char, u64>| match slots.get(&'o') {
            Some(&o) if o != 0 => o,
            _ => slots[&'s'],
        };

        // retire --------------------------------------------------------------------
        if let Some(retire) = links.iter().find(|l| l.kind == LinkKind::Retire).map(|l| l.pos) {
            let t = match self.items.get(&retire) {
                None => return no(600, "retire: no such entry"),
                Some(t) => t.clone(),
            };
            if !matches!(t.kind, ItemKind::Pending | ItemKind::InProgress) || t.state != "live" {
                return no(602, "retire: not an open pending or in-progress item");
            }
            if t.c != c || get(&slots, 's') != t.slot('s') {
                return no(601, "retire: the same position and subject as the item it closes");
            }
            if !(actor == t.actor || self.root(actor) || self.owns(actor, t.slot('s'), &Births::new())) {
                return no(705, "retire: no authority to close this item");
            }
            self.guard_rights(rec, actor, &births)?;
            self.sym.extend(births);
            self.items.get_mut(&retire).expect("present").state = "retired";
            if t.kind == ItemKind::Pending && wire::rel_of(t.c) == TO {
                if let Some(m) = t.m_steps() {
                    *self.reserved.entry((t.slot('s'), t.slot('k'))).or_insert(0) -= m as i64;
                }
            }
            let mut it = Item::new(pos, c, phase, actor, rec, f, slots, ItemKind::Retire);
            it.link = Some(LinkState::Retire);
            it.target = Some(t.pos);
            self.items.insert(pos, it);
            return Ok(());
        }

        // continuation links (13.5) ---------------------------------------------------
        let mut target: Option<Item> = None;
        let mut link: Option<LinkState> = None;
        if phase == Phase::End {
            match cites.and_then(|p| self.items.get(&p)) {
                Some(t) if t.kind == ItemKind::InProgress && t.state == "live" && t.c == c => {
                    target = Some(t.clone());
                    link = Some(LinkState::End);
                }
                _ => return no(603, "an end cites an open begin with the same position"),
            }
        } else if let Some(cp) = cites {
            let t = match self.items.get(&cp) {
                Some(t) if t.kind != ItemKind::Genesis => t.clone(),
                _ => return no(600, "cites: no such entry"),
            };
            let d = c ^ t.c;
            if d & !CONTINUATION_BITS != 0 {
                return no(601, "the cells differ in bits a continuation can't change");
            }
            if d & 16 != 0 && !(t.c & 16 != 0 && c & 16 == 0) {
                return no(601, "settling goes from pending to committed");
            }
            if d & 16 != 0 && ((d & 8) != 0) != (actor != t.actor) {
                return no(601, "a settlement flips O exactly when the other party records it");
            }
            for key in ['s', 'o', 'k'] {
                if t.slots.contains_key(&key) && slots.get(&key) != t.slots.get(&key) {
                    return no(601, "a continuation names the same subject, object and unit as what it cites");
                }
            }
            if d & 16 != 0 {
                if t.kind != ItemKind::Pending || t.state != "live" {
                    return no(602, "the cited entry is not an open pending item");
                }
                if rel == TO && t.fact.slots.contains_key(&'m') && sl.get(&'m') != t.fact.slots.get(&'m') && !(x.adjust && truthy(&x.reason)) {
                    return no(601, "settling posts the pending amount, unless it adjusts with a reason (d-086)");
                }
                link = Some(LinkState::Settle);
            } else if d & 1 != 0 && d_ == 1 {
                if t.kind != ItemKind::Establishment || t.state != "live" {
                    return no(602, "the cited entry is not live, or is already undone");
                }
                link = Some(LinkState::Undo);
            } else {
                link = Some(if d == 0 { LinkState::SameAct } else { LinkState::OtherSide });
            }
            target = Some(t);
        } else if d_ == 1 {
            return no(600, "an undo cites the entry it undoes");
        }

        // evidence links ----------------------------------------------------------------
        let mut under = None;
        self.under = None;
        for ln in links {
            if matches!(ln.kind, LinkKind::Cites | LinkKind::Retire | LinkKind::Peer) {
                continue;
            }
            let p = ln.pos;
            let t = match self.items.get(&p) {
                Some(t) if t.kind != ItemKind::Genesis => t.clone(),
                _ => return no(610, "the link does not point to an entry"),
            };
            let (t_f, t_s, t_m, t_r) = (t.c >> 6 & 1, t.c >> 5 & 1, t.c >> 4 & 1, wire::rel_of(t.c));
            match ln.kind {
                LinkKind::Records => {
                    if !(t_f == 1 && ff == 0 && t_r == rel && t_s == s_) {
                        return no(610, "records: turns a reported entry into an enacted one of the same relation and class");
                    }
                    if rel == TO && sl.contains_key(&'m') && t.fact.slots.get(&'m') != sl.get(&'m') && !x.adjust {
                        return no(610, "records: the amount differs, so set adjust and give a reason");
                    }
                    if x.adjust && !truthy(&x.reason) {
                        return no(610, "records: an adjustment needs a reason");
                    }
                    if self.used.contains(&Used::Records(p, o_or_s(&slots))) {
                        return no(611, "already recorded into this book");
                    }
                }
                LinkKind::Actuates => {
                    if !(t_f == 0 && (t_m == 1 || t.phase == Phase::Begin) && ff == 1 && t_r == rel) {
                        return no(610, "actuates: links an intent to its reported outcome");
                    }
                    if x.outcome.is_none() {
                        return no(610, "actuates: give the outcome");
                    }
                    if self.used.contains(&Used::Actuates(p)) {
                        return no(611, "already has a reported outcome");
                    }
                }
                LinkKind::Anticipates => {
                    if !(t_m == 0 && m_ == 1) {
                        return no(610, "anticipates: a forecast built from committed entries");
                    }
                    if x.model.is_none() || x.horizon.is_none() {
                        return no(610, "anticipates: give the model and the horizon");
                    }
                }
                LinkKind::Realises => {
                    if !(t_f == 1 && link == Some(LinkState::Settle)) {
                        return no(610, "realises: an observation, cited by an entry that settles a pending item");
                    }
                }
                LinkKind::Under => {
                    if t_r != MAY || t.state != "live" {
                        return no(610, "under: cites a live grant");
                    }
                    under = Some(t.pos);
                }
                LinkKind::Acknowledges => {
                    if t.state != "live" {
                        return no(610, "acknowledges: cites a live entry");
                    }
                    let none = Births::new();
                    let mut party = actor == t.actor;
                    if !party {
                        for r in ['s', 'o'] {
                            if self.holds(actor, t.slot(r), &[], None, &none, true)?.0 != Hold::None {
                                party = true;
                                break;
                            }
                        }
                    }
                    if !party {
                        return no(610, "acknowledges: not a party to the entry");
                    }
                    if self.used.contains(&Used::Acknowledges(p)) {
                        return no(611, "already acknowledged");
                    }
                }
                _ => {}
            }
        }
        self.under = under;
        if rel == TO && m_ == 0 && matches!(phase, Phase::Instant | Phase::End)
            && !(slots.contains_key(&'o') && slots.contains_key(&'k') && sl.contains_key(&'m'))
        {
            return no(704, "a transfer that posts needs from, to, unit and quantity");
        }

        // quantities -----------------------------------------------------------------------
        let q: Option<i64> = if rel == TO { sl.get(&'m').and_then(Value::steps).map(|n| n as i64) } else { None };
        if q.map_or(false, |q| q <= 0) {
            return no(710, "quantity must be greater than zero");
        }
        let may_actions: Vec<Act> = match sl.get(&'k') {
            Some(Value::Actions(a)) => a.clone(),
            _ => Vec::new(),
        };
        let limit = if rel == MAY && sl.contains_key(&'m') { self.grant_limit(f, &may_actions)? } else { None };

        // guards (13.6) ------------------------------------------------------------------
        let establishing = matches!(phase, Phase::Instant | Phase::End) && m_ == 0;
        let t_m = |t: &Option<Item>| t.as_ref().and_then(Item::m_steps).map(|n| n as i64).unwrap_or(0);
        if rel == IN && d_ == 0 && s_ == 1 && establishing {
            if let Some(where_) = self.members[part].get(&s) {
                let o = get(&slots, 'o');
                if where_.keys().any(|bd| *bd != o) {
                    return no(702, "a resource is already in another place");
                }
            }
        }
        if rel == TO && q.is_some() && slots.contains_key(&'k') && slots.contains_key(&'o') && part == 0 {
            let (k, o) = (slots[&'k'], slots[&'o']);
            let (kf, kt) = ((s, k), (o, k));
            if d_ == 1 {
                let tq = t_m(&target);
                if self.books[part].get(&kt).copied().unwrap_or(0) < tq && !self.is_issuer(o, k, &births) {
                    return no(703, "reversing would take the book below zero");
                }
            } else if phase != Phase::Sample {
                let mut avail = self.books[part].get(&kf).copied().unwrap_or(0) - self.reserved.get(&kf).copied().unwrap_or(0);
                if link == Some(LinkState::Settle) {
                    avail += t_m(&target);
                }
                if avail < q.expect("some") && !self.is_issuer(s, k, &births) {
                    return no(703, "not enough available");
                }
            }
        }
        if d_ == 1 && link == Some(LinkState::Undo) {
            let o = get(&slots, 'o');
            if rel == IN && !self.members[part].get(&s).map_or(false, |w| w.contains_key(&o)) {
                return no(704, "not in that boundary");
            }
            if rel == IS && !self.reg[part].contains_key(&(s, o)) {
                return no(704, "nothing to withdraw");
            }
        }
        if rel == TO && matches!(link, Some(LinkState::Undo | LinkState::Settle))
            && target.as_ref().map_or(NONE, |t| t.slot('k')) != get(&slots, 'k')
        {
            return no(704, "unit differs from the cited entry");
        }
        let mut used_grant: Option<usize> = None;
        let committed = !(m_ == 1 && link.is_none());
        if rel == MAY && committed && d_ == 0 {
            let uses = x.uses.map(|u| u as i64);
            let valid = x.valid.clone().unwrap_or_default();
            let (res, g) = self.holds(actor, get(&slots, 'o'), &may_actions, limit, &births, true)?;
            used_grant = g;
            if res == Hold::None {
                return no(705, "no authority over what is granted over");
            }
            if res == Hold::Exceeds {
                return no(707, "this exceeds what the granter holds");
            }
            if let Some(gi) = used_grant {
                let ug = &self.grants[gi];
                if !ug.actions.contains(&Act::Cell(12)) && !ug.actions.contains(&Act::GRANT) {
                    return no(707, "re-granting needs the grant action");
                }
                if let Some(gu) = ug.uses {
                    if uses.map_or(true, |u| u > gu) {
                        return no(707, "uses may not exceed the granter's remaining uses");
                    }
                }
                let pv = ug.valid.clone().unwrap_or_default();
                if let Some(pu) = pv.until {
                    if valid.until.map_or(true, |u| u > pu) {
                        return no(707, "validity may not outlast the granter's");
                    }
                }
                if let Some(pf) = pv.from {
                    if valid.from.unwrap_or(pf) < pf {
                        return no(707, "validity may not start before the granter's");
                    }
                }
            }
        }
        if rel == MAY && d_ == 1 && link == Some(LinkState::Undo) {
            let t = target.as_ref().expect("an undo has a target");
            if !(self.root(actor) || t.actor == actor || self.owns(actor, t.slot('o'), &Births::new())) {
                return no(705, "only the granter, the owner or a root may revoke");
            }
        }
        let mut debit_grant = None;
        if rel == TO && d_ == 1 && link == Some(LinkState::Undo) {
            let t = target.as_ref().expect("an undo has a target");
            let debited = t.slot('o');
            if !(self.root(actor) || self.owns(actor, debited, &Births::new())) {
                let amount = Some((LimitUnit::Unit(get(&slots, 'k')), t_m(&target)));
                let (res, g) = self.holds(actor, debited, &[Act::PULL], amount, &Births::new(), true)?;
                if res != Hold::Ok {
                    return no(705, "reversing takes from a book that needs its owner's authority");
                }
                debit_grant = g;
            }
        }
        if rel == IN && committed && d_ == 0 && slots.contains_key(&'o') && !self.root(actor) && !self.owns(actor, slots[&'o'], &births) {
            let (res, g) = self.holds(actor, slots[&'o'], &[Act::Cell(c as u64)], None, &births, true)?;
            if res != Hold::Ok {
                return no(705, "no authority over the boundary");
            }
            used_grant = used_grant.or(g);
        }
        if o_ == 1 && committed && rel != MAY {
            let res;
            if rel == TO {
                let qd = q.map(|q| (LimitUnit::Unit(get(&slots, 'k')), q));
                let (r1, g1) = self.holds(actor, s, &[Act::Cell(c as u64)], qd, &births, true)?;
                let (r2, g2) = if r1 != Hold::Ok { self.holds(actor, s, &[Act::PULL], qd, &births, true)? } else { (r1, g1) };
                used_grant = g2;
                res = if r2 == Hold::Exceeds { Hold::None } else { r2 };
            } else if rel == IN {
                if self.root(actor) || (slots.contains_key(&'o') && self.owns(actor, slots[&'o'], &births)) {
                    res = Hold::Ok;
                } else {
                    let (r, g) = self.holds(actor, get(&slots, 'o'), &[Act::Cell(c as u64)], None, &births, true)?;
                    used_grant = g;
                    res = r;
                }
            } else if self.root(actor) || ff == 1 {
                res = Hold::Ok;
            } else {
                res = self.holds(actor, s, &[Act::Cell(c as u64)], None, &births, true)?.0;
            }
            if res == Hold::None {
                return no(705, "no authority over the subject");
            }
            if res == Hold::Exceeds {
                return no(707, "this exceeds what the granter holds");
            }
        }
        if debit_grant.is_some() {
            used_grant = debit_grant;
        }
        if let Some(u) = under {
            match self.grant_at(u) {
                Some(gi) if self.grants[gi].holder == actor && self.grant_live(gi, 0)? => used_grant = Some(gi),
                _ => return no(610, "under: the grant is not held by the actor, or is not live"),
            }
        }
        self.guard_rights(rec, actor, &births)?;

        // effects (13.8) -------------------------------------------------------------------
        self.sym.extend(births);
        let kind = if m_ == 1 {
            ItemKind::Pending
        } else if phase == Phase::Begin {
            ItemKind::InProgress
        } else if phase == Phase::Sample {
            ItemKind::Reading
        } else {
            ItemKind::Establishment
        };
        let mut item = Item::new(pos, c, phase, actor, rec, f, slots.clone(), kind);
        item.link = link;
        item.target = target.as_ref().map(|t| t.pos);
        if let Some(t) = &target {
            let st = match link {
                Some(LinkState::End) => Some("done"),
                Some(LinkState::Settle) => Some("settled"),
                Some(LinkState::Undo) => Some("undone"),
                _ => None,
            };
            if let Some(st) = st {
                self.items.get_mut(&t.pos).expect("present").state = st;
            }
        }
        for ln in links {
            match ln.kind {
                LinkKind::Records => {
                    self.used.insert(Used::Records(ln.pos, o_or_s(&slots)));
                }
                LinkKind::Actuates => {
                    self.used.insert(Used::Actuates(ln.pos));
                }
                LinkKind::Acknowledges => {
                    self.used.insert(Used::Acknowledges(ln.pos));
                }
                _ => {}
            }
        }
        if let Some(gi) = used_grant {
            if let Some(u) = self.grants[gi].uses.as_mut() {
                if rel == MAY && d_ == 0 && m_ == 0 && matches!(phase, Phase::Instant | Phase::End) {
                    *u -= x.uses.unwrap_or(0) as i64;
                } else {
                    *u -= 1;
                }
            }
        }
        if phase == Phase::Sample || (m_ == 0 && phase == Phase::Begin) {
        } else if m_ == 1 {
            if let (true, Some(q)) = (rel == TO, q) {
                *self.reserved.entry((s, get(&slots, 'k'))).or_insert(0) += q;
            }
        } else {
            self.apply(rel, d_, part, &slots, f, q, limit, target.as_ref(), link, actor, used_grant, pos);
        }
        self.items.insert(pos, item);
        Ok(())
    }

    #[allow(clippy::too_many_arguments)]
    fn apply(&mut self, rel: usize, d_: u8, part: usize, slots: &BTreeMap<char, u64>, f: &Fact, q: Option<i64>, limit: Limit,
             target: Option<&Item>, link: Option<LinkState>, actor: u64, used_grant: Option<usize>, pos: u64) {
        let get = |r: char| slots.get(&r).copied().unwrap_or(NONE);
        if rel == TO {
            let unit = get('k');
            let tq = target.and_then(Item::m_steps).map(|n| n as i64).unwrap_or(0);
            if link == Some(LinkState::Settle) {
                let t = target.expect("a settlement has a target");
                *self.reserved.entry((t.slot('s'), unit)).or_insert(0) -= tq;
            }
            let (src, dst, q) = if d_ == 1 {
                let t = target.expect("an undo has a target");
                (t.slot('o'), t.slot('s'), tq)
            } else {
                (get('s'), get('o'), q.unwrap_or(0))
            };
            *self.books[part].entry((src, unit)).or_insert(0) -= q;
            *self.books[part].entry((dst, unit)).or_insert(0) += q;
        } else if rel == IS {
            let v = d_ == 0 && f.slots.contains_key(&'m');
            self.reg[part].insert((get('s'), get('o')), v);
        } else if rel == IN {
            let where_ = self.members[part].entry(get('s')).or_default();
            if d_ == 1 {
                where_.remove(&get('o'));
            } else {
                where_.insert(get('o'), pos);
            }
        } else if d_ == 1 {
            if let Some(t) = target {
                for g in self.grants.iter_mut().filter(|g| g.pos == t.pos) {
                    g.live = false;
                }
            }
        } else {
            let o = get('o');
            let parent = if self.root(actor) || self.owns(actor, o, &Births::new()) {
                None
            } else {
                used_grant.map(|gi| self.grants[gi].pos)
            };
            let actions = match f.slots.get(&'k') {
                Some(Value::Actions(a)) => a.clone(),
                _ => Vec::new(),
            };
            self.grants.push(Grant {
                pos, holder: get('s'), over: o, actions, limit, uses: f.extras.uses.map(|u| u as i64),
                valid: f.extras.valid.clone(), granter: actor, parent, live: true, delegated: f.extras.delegated,
            });
        }
    }

    // ------------------------------------------------------------ views
    /// A book's balance in whole steps of the unit.
    pub fn balance(&self, book: u64, unit: u64, observed: bool) -> i64 {
        self.books[usize::from(observed)].get(&(book, unit)).copied().unwrap_or(0)
    }
}

impl Default for Kernel {
    fn default() -> Self {
        Kernel::new()
    }
}
