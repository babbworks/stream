#!/usr/bin/env node
// Independent candidate evaluator for the two-Pack c8 composition fixture.
import { createHash } from "node:crypto";
import { readFile, writeFile } from "node:fs/promises";
import { createRequire } from "node:module";
import path from "node:path";
import { fileURLToPath } from "node:url";
const require = createRequire(import.meta.url);
const Ajv = require("ajv");
const here = path.dirname(fileURLToPath(import.meta.url));
const out = path.join(here, "genero-pack-set-composition-001");
const packsDir = path.join(here, "..", "packs");
const readJson = async file => JSON.parse(await readFile(file, "utf8"));
const hash = bytes => `sha256:${createHash("sha256").update(bytes).digest("hex")}`;
const schema = await readJson(path.join(packsDir, "genero-pack-rules-1.schema.json"));
const validate = new Ajv({ allErrors: true, schemaId: "auto" }).compile(schema);
const profile = await readJson(path.join(packsDir, "genero-system-admission-profile-v1.json"));
const profileV2 = await readJson(path.join(packsDir, "genero-system-admission-profile-v2.json"));
const table = (await readFile(path.join(here, "positions-128.csv"), "utf8")).trim().split("\n");
const columns = table[0].split(",");
const positions = new Map(table.slice(1).map(line => {
  const fields = line.split(",");
  return [Number(fields[0]), Object.fromEntries(columns.slice(2, 8)
    .map((key, i) => [key, fields[i + 2]]))];
}));
const nature = coordinate => ["frame_world", "sign_substance", "fact_possible", "self_other", "relation", "direction"]
  .map(key => positions.get(coordinate)?.[key]);
const expectedNatures = new Map([[2, "frame/sign/fact/self/is/into"],
  [8, "frame/sign/fact/other/in/into"], [10, "frame/sign/fact/other/is/into"],
  [12, "frame/sign/fact/other/may/into"], [24, "frame/sign/possible/other/in/into"]]);
for (const [coordinate, expected] of expectedNatures) {
  if (nature(coordinate).join("/") !== expected)
    throw new Error(`coordinate ${coordinate} changed fixed table nature`);
}
if ((24 ^ 8) !== 16 || (2 ^ 10) !== 8)
  throw new Error("XOR relationships no longer identify the table-axis differences");
const definitions = new Map();
for (const file of ["genero-system-admission-core-v1.json", "genero-release-integrity-v1.json",
  "genero-release-integrity-v2.json"]) {
  const bytes = await readFile(path.join(packsDir, file));
  const pack = JSON.parse(bytes.toString("utf8"));
  if (!validate(pack)) throw new Error(`${file}: ${JSON.stringify(validate.errors)}`);
  definitions.set(hash(bytes), pack);
}
const history = await readJson(path.join(out, "history.json"));
const events = [];
for (const source of history.events) {
  const event = { ...source };
  if (event.kind === "bind") {
    const file = path.resolve(out, event.pack_file);
    const bytes = await readFile(file);
    event.pack_hash = hash(bytes);
    event.pack_name = JSON.parse(bytes.toString("utf8")).name;
    delete event.pack_file;
  }
  events.push(event);
}

function activePackSet(log, position) {
  const active = new Map();
  for (const bind of log.filter(e => e.kind === "bind" && e.position < position)
      .sort((a, b) => a.position - b.position)) {
    const candidate = definitions.get(bind.pack_hash);
    if (!candidate) throw new Error("unknown-pack-hash");
    const current = active.get(bind.pack_name);
    if (current && current.hash === bind.pack_hash) continue;
    if (current) {
      if (candidate.version <= current.pack.version)
        throw new Error("same-name-pack-version-must-increase");
      const expected = { name: current.pack.name, version: current.pack.version };
      if (JSON.stringify(candidate.supersedes) !== JSON.stringify(expected))
        throw new Error("same-name-pack-replacement-requires-explicit-supersedes");
    } else if (candidate.supersedes) throw new Error("superseded-pack-is-not-active");
    active.set(bind.pack_name, { hash: bind.pack_hash, pack: candidate,
      bind_position: bind.position });
  }
  return active;
}

function predicatePasses(predicate, entry, prefix) {
  const find = pos => prefix.find(e => e.position === pos);
  if (predicate.id === "prior-invitation") {
    const linked = find(entry.invite_position);
    return Boolean(linked && linked.coordinate === 24 &&
      predicate.same_fields.every(key => linked[key] === entry[key]));
  }
  if (predicate.id === "prior-action-grant") {
    const grant = find(entry.grant_position);
    return Boolean(grant && grant.coordinate === 12 && grant.holder === entry.operator &&
      grant.scope === entry.collaboration && grant.action === predicate.action);
  }
  if (predicate.id === "prior-release-identity") return prefix.some(e => e.coordinate === 2 &&
    predicate.same_fields.every(key => e[key] === entry[key]));
  if (predicate.id === "prior-exact-release-approval") return prefix.some(e => e.coordinate === 10 &&
    e.owner === predicate.owner && predicate.same_fields.every(key => e[key] === entry[key]));
  throw new Error(`unsupported-predicate:${predicate.id}`);
}

const duplicateRuleIds = pack => new Set(pack.rules.map(rule => rule.id)).size !== pack.rules.length;

function evaluate(entry, log, activeProfile = profile) {
  const active = activePackSet(log, entry.position);
  for (const needed of activeProfile.required_packs) {
    const selected = active.get(needed.name);
    if (!selected || selected.hash !== needed.sha256 || selected.pack.version !== needed.version)
      return { verdict: "refuse", reason: "required-pack-not-bound", missing_pack: needed.name };
  }
  const prefix = log.filter(e => e.position < entry.position);
  const perPack = [];
  const ruleIds = new Set();
  for (const [name, selected] of [...active].sort(([a], [b]) => a.localeCompare(b))) {
    if (selected.pack.system !== activeProfile.system) return { verdict: "refuse", reason: "pack-system-mismatch" };
    if (duplicateRuleIds(selected.pack)) return { verdict: "refuse", reason: "duplicate-rule-id", pack: name };
    for (const rule of selected.pack.rules) {
      const id = `${name}\0${rule.id}`;
      if (ruleIds.has(id)) return { verdict: "refuse", reason: "duplicate-rule-id", pack: name };
      ruleIds.add(id);
      if (rule.applies_to.coordinate !== entry.coordinate) continue;
      const failed = rule.predicates.filter(p => !predicatePasses(p, entry, prefix)).map(p => p.id);
      perPack.push({ pack: name, hash: selected.hash, bind_position: selected.bind_position,
        rule: rule.id, verdict: failed.length ? "refuse" : "accept", failed });
    }
  }
  const refused = perPack.some(item => item.verdict === "refuse");
  return { verdict: refused ? "refuse" : "accept",
    reason: refused ? "one-or-more-pack-rules-refused" : "all-active-pack-rules-passed",
    per_pack: perPack, projection_delta: refused ? "no-change" : "member-added" };
}

const target = events.find(e => e.coordinate === 8);
const accepted = evaluate(target, events);
if (accepted.verdict !== "accept" || accepted.per_pack.length !== 2)
  throw new Error("both independent Packs must constrain the admission");
const altered = structuredClone(events);
altered.find(e => e.position === 6).owner = "unrecognized-owner";
const approvalRefusal = evaluate(target, altered);
if (approvalRefusal.verdict !== "refuse" ||
    approvalRefusal.per_pack.find(p => p.pack === "system-admission-core").verdict !== "accept" ||
    approvalRefusal.per_pack.find(p => p.pack === "release-integrity").verdict !== "refuse")
  throw new Error("release-integrity refusal must block the otherwise passing admission");
const incomplete = events.filter(e => !(e.kind === "bind" && e.pack_name === "release-integrity"));
const missing = evaluate(target, incomplete);
if (missing.verdict !== "refuse" || missing.reason !== "required-pack-not-bound")
  throw new Error("an incomplete system Pack set must refuse");
const reordered = structuredClone(events);
const binds = reordered.filter(e => e.kind === "bind");
[binds[0].position, binds[1].position] = [binds[1].position, binds[0].position];
if (evaluate(target, reordered).verdict !== accepted.verdict)
  throw new Error("distinct-Pack bind order changed the decision");
const fork = structuredClone([...definitions.values()].find(p => p.name === "system-admission-core"));
fork.rules[0].id = "system.admission.fork";
const forkHash = hash(Buffer.from(JSON.stringify(fork)));
definitions.set(forkHash, fork);
const forkEvents = structuredClone(events);
const forkTarget = structuredClone(target);
for (const event of forkEvents) {
  if (event.position >= 2) {
    event.position += 1;
    if (event.coordinate === 8) {
      event.invite_position += 1;
      event.grant_position += 1;
    }
  }
}
forkTarget.position += 1;
forkEvents.push({ kind: "bind", position: 2, pack_name: "system-admission-core", pack_hash: forkHash });
let forkReason = "";
try { activePackSet(forkEvents, forkTarget.position); }
catch (error) { forkReason = error.message; }
if (forkReason !== "same-name-pack-version-must-increase")
  throw new Error(`same-name version fork was not refused: ${forkReason}`);
const duplicate = structuredClone([...definitions.values()].find(p => p.name === "system-admission-core"));
duplicate.rules.push(structuredClone(duplicate.rules[0]));
if (!duplicateRuleIds(duplicate)) throw new Error("duplicate rule IDs were accepted");
const laterAdmission = events.find(e => e.coordinate === 8 && e.position === 12);
const upgrade = evaluate(laterAdmission, events, profileV2);
const integrityUpgrade = upgrade.per_pack.find(p => p.pack === "release-integrity");
if (upgrade.verdict !== "accept" || integrityUpgrade.hash !== profileV2.required_packs[1].sha256 ||
    integrityUpgrade.bind_position !== 8)
  throw new Error("valid v1-to-v2 supersession did not select the pinned v2 Pack");
const mutatedUpgrade = structuredClone(events);
mutatedUpgrade.find(e => e.position === 10).manifest_sha256 = "sha256:manifest-wrong";
const upgradeMutation = evaluate(laterAdmission, mutatedUpgrade, profileV2);
if (upgradeMutation.verdict !== "refuse" ||
    JSON.stringify(upgradeMutation.per_pack.find(p => p.pack === "release-integrity").failed) !==
      JSON.stringify(["prior-exact-release-approval"]))
  throw new Error("v2 approval must bind the exact manifest hash");
if (evaluate(target, events, profile).verdict !== "accept")
  throw new Error("later Pack version rewrote the earlier admission");
const multipleFailures = structuredClone(events);
multipleFailures.find(e => e.position === 4).action = 9;
multipleFailures.find(e => e.position === 6).owner = "unrecognized-owner";
const multipleRefusal = evaluate(target, multipleFailures, profile);
const expectedFailureOrder = [
  { pack: "release-integrity", failed: ["prior-exact-release-approval"] },
  { pack: "system-admission-core", failed: ["prior-action-grant"] },
];
if (multipleRefusal.verdict !== "refuse" ||
    JSON.stringify(multipleRefusal.per_pack.map(({ pack, failed }) => ({ pack, failed }))) !==
      JSON.stringify(expectedFailureOrder) ||
    JSON.stringify(evaluate(target, [...multipleFailures].reverse(), profile)) !==
      JSON.stringify(multipleRefusal))
  throw new Error("multi-Pack failure ordering is not deterministic");
const result = { implementation: "javascript-candidate-pack-set-evaluator/1",
  status: "independent candidate implementation; not Stream Pack enforcement",
  accepted, approval_operand_mutation: approvalRefusal, missing_required_pack: missing,
  bind_order_invariant: true,
  same_name_version_fork: `refuse:${forkReason}`,
  duplicate_rule_id: "refuse:duplicate-rule-id",
  valid_version_upgrade: upgrade,
  upgrade_approval_manifest_mutation: upgradeMutation,
  deterministic_multi_pack_refusal: multipleRefusal,
  schema_validation: "both Pack declarations valid" };
const pythonResult = await readJson(path.join(out, "results.json"));
const stable = value => Array.isArray(value) ? value.map(stable) :
  value && typeof value === "object" ? Object.fromEntries(Object.keys(value).sort()
    .map(key => [key, stable(value[key])])) : value;
for (const key of ["accepted", "approval_operand_mutation", "missing_required_pack",
  "bind_order_invariant", "same_name_version_fork", "duplicate_rule_id",
  "valid_version_upgrade", "upgrade_approval_manifest_mutation",
  "deterministic_multi_pack_refusal"]) {
  const pythonKey = key === "accepted" ? "accept_all_active_packs" : key;
  if (JSON.stringify(stable(result[key])) !== JSON.stringify(stable(pythonResult[pythonKey])))
    throw new Error(`Python/JavaScript mismatch in ${key}`);
}
result.matches_python_evaluator = true;
await writeFile(path.join(out, "cross-language-results.json"), `${JSON.stringify(result, null, 2)}\n`);
console.log(JSON.stringify({ both_packs_apply: accepted.per_pack.length === 2,
  approval_mutation_refuses: approvalRefusal.verdict === "refuse",
  missing_required_pack_refuses: missing.verdict === "refuse",
  bind_order_invariant: true, same_name_version_fork_refuses: Boolean(forkReason),
  duplicate_rule_id_refuses: duplicateRuleIds(duplicate),
  valid_version_upgrade: upgrade.verdict === "accept",
  upgrade_manifest_mutation_refuses: upgradeMutation.verdict === "refuse",
  multi_pack_failure_order_stable: true,
  matches_python_evaluator: result.matches_python_evaluator }, null, 2));
