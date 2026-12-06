#!/usr/bin/env node
// Independent JavaScript implementation of the candidate Genero Pack vectors.
// It does not exercise Stream's current Pack runtime or conditional rules.
import { createHash } from "node:crypto";
import { readFile, writeFile } from "node:fs/promises";
import { createRequire } from "node:module";
import path from "node:path";
import { fileURLToPath } from "node:url";
const require = createRequire(import.meta.url);
const Ajv = require("ajv");

const here = path.dirname(fileURLToPath(import.meta.url));
const outDir = path.join(here, "genero-pack-rule-replay-001");
const packDir = path.join(here, "..", "packs");
const history = JSON.parse(await readFile(path.join(outDir, "history.json"), "utf8"));
const vectors = JSON.parse(await readFile(path.join(outDir, "vectors.json"), "utf8"));
const positionsText = await readFile(path.join(here, "positions-128.csv"), "utf8");
const packSchema = JSON.parse(await readFile(path.join(packDir, "genero-pack-rules-1.schema.json"), "utf8"));
const ajv = new Ajv({ allErrors: true, schemaId: "auto" });
const validatePack = ajv.compile(packSchema);
const positionRows = new Map(positionsText.trim().split("\n").slice(1).map(line => {
  const fields = line.split(",");
  return [Number(fields[0]), fields.slice(2, 8)];
}));

const digest = bytes => `sha256:${createHash("sha256").update(bytes).digest("hex")}`;
const packFiles = new Map();
const packs = new Map();
for (const name of ["genero-system-admission-v1.json", "genero-system-admission-v2.json"]) {
  const bytes = await readFile(path.join(packDir, name));
  const hash = digest(bytes);
  const definition = JSON.parse(bytes.toString("utf8"));
  if (!validatePack(definition)) throw new Error(`${name}: ${JSON.stringify(validatePack.errors)}`);
  if (definition.format !== "GENERO-PACK-RULES/1" || definition.evaluator !== "genero-rule-evaluator/1")
    throw new Error(`unsupported Pack declaration: ${name}`);
  packs.set(hash, definition);
  packFiles.set(path.join("packs", name), hash);
}
const v1Definition = [...packs.values()].find(pack => pack.version === 1);
const invalidPack = { ...v1Definition, unknown_policy_field: true };
if (validatePack(invalidPack)) throw new Error("schema accepted an unknown Pack field");

const events = [];
for (const event of history.events) {
  if (event.kind !== "bind") {
    events.push({ ...event });
    continue;
  }
  const packPath = path.resolve(outDir, event.pack_file);
  events.push({ ...event, pack_hash: digest(await readFile(packPath)) });
}

function activePack(log, position) {
  const candidates = log.filter(event => event.kind === "bind" && event.position <= position)
    .sort((a, b) => a.position - b.position);
  if (!candidates.length) return null;
  let current = null;
  for (const bind of candidates) {
    const candidate = packs.get(bind.pack_hash);
    if (!candidate) throw new Error(`unknown Pack hash at BIND ${bind.position}`);
    if (current && candidate.name === current.definition.name) {
      const expected = { name: current.definition.name, version: current.definition.version };
      if (JSON.stringify(candidate.supersedes) !== JSON.stringify(expected))
        throw new Error("Pack version replacement must explicitly supersede the active version");
    } else if (current && candidate.supersedes) {
      throw new Error("Pack declares a superseded version that is not active");
    }
    current = { definition: candidate, bind };
  }
  return current;
}

function hasApprovalRequirement(pack) {
  return pack.rules.some(rule => rule.predicates.some(
    predicate => predicate.id === "prior-exact-release-approval"));
}

function evaluate(entry, log) {
  const selected = activePack(log, entry.position);
  if (!selected) return { verdict: "unavailable", reason: "no-pack-bound" };
  const { definition: pack, bind } = selected;
  const prefix = log.filter(event => event.position < entry.position);
  const byPosition = new Map(prefix.map(event => [event.position, event]));
  const result = (verdict, reason, evidence = []) => ({ verdict, reason,
    pack_hash: bind.pack_hash, bind_position: bind.position,
    evidence_positions: evidence });
  if (entry.coordinate !== 8) return result("not-an-admission", "");

  const invite = byPosition.get(entry.invite_position);
  if (!invite || invite.coordinate !== 24 || invite.release !== entry.release ||
      invite.collaboration !== entry.collaboration) {
    return result("refuse", "prior-matching-invite-required");
  }
  const grant = byPosition.get(entry.grant_position);
  if (!grant || grant.coordinate !== 12 || grant.holder !== entry.operator ||
      grant.scope !== entry.collaboration || grant.action !== 8) {
    return result("refuse", "prior-scoped-grant-required");
  }
  let approval = null;
  if (hasApprovalRequirement(pack)) {
    approval = prefix.find(event => event.coordinate === 10 &&
      event.release === entry.release && event.collaboration === entry.collaboration &&
      event.owner === "collaboration-owner");
    if (!approval) return result("refuse", "prior-exact-release-approval-required");
  }
  const identity = prefix.find(event => event.coordinate === 2 &&
    event.release === entry.release && event.manifest_sha256 === entry.manifest_sha256);
  if (!identity) return result("refuse", "prior-matching-release-identity-required");
  return result("accept", "all-pack-predicates-pass", [entry.invite_position,
    entry.grant_position, ...(approval ? [approval.position] : []), identity.position]);
}

function nature(coordinate) {
  return positionRows.get(coordinate);
}

if (history.format !== "GENERO-PACK-REPLAY-HISTORY/1" ||
    vectors.format !== "GENERO-PACK-CONFORMANCE-VECTORS/1") {
  throw new Error("unsupported history/vector format");
}
if (nature(24).join("/") !== "frame/sign/possible/other/in/into" ||
    nature(8).join("/") !== "frame/sign/fact/other/in/into" ||
    (24 ^ 8) !== 16 ||
    nature(2).join("/") !== "frame/sign/fact/self/is/into" ||
    nature(10).join("/") !== "frame/sign/fact/other/is/into" ||
    (2 ^ 10) !== 8) {
  throw new Error("candidate positions do not match their bit-defined table nature");
}
for (const pack of packs.values()) {
  for (const rule of pack.rules) {
    if (rule.applies_to.coordinate !== 8 ||
        nature(rule.applies_to.coordinate).join("/") !== "frame/sign/fact/other/in/into") {
      throw new Error(`${pack.name}: target coordinate has wrong fixed nature`);
    }
    for (const predicate of rule.predicates) {
      const expected = { "prior-invitation": 24, "prior-action-grant": 12,
        "prior-release-identity": 2, "prior-exact-release-approval": 10 }[predicate.id];
      if (expected !== undefined && (predicate.coordinate !== expected || !nature(expected)))
        throw new Error(`${predicate.id}: coordinate mismatch`);
    }
  }
}

const admissions = events.filter(event => event.coordinate === 8);
if (admissions.length !== vectors.vectors.length) throw new Error("vector count mismatch");
const outcomes = [];
for (let i = 0; i < admissions.length; i += 1) {
  const entry = admissions[i];
  const vector = vectors.vectors[i];
  const expected = vector.expected;
  const verdict = evaluate(entry, events);
  const replay = evaluate(entry, JSON.parse(JSON.stringify(events)));
  const packRelative = path.relative(path.dirname(path.join(outDir, "history.json")),
    path.resolve(outDir, vector.active_pack));
  const packKey = path.join("packs", path.basename(packRelative));
  if (entry.position !== vector.position || verdict.pack_hash !== packFiles.get(packKey)) {
    throw new Error(`${vector.id}: wrong position or active Pack hash`);
  }
  if (verdict.verdict !== expected.verdict || verdict.reason !== expected.reason ||
      JSON.stringify(verdict.evidence_positions) !== JSON.stringify(expected.evidence_positions) ||
      replay.verdict !== expected.replay_verdict) {
    throw new Error(`${vector.id}: expected ${JSON.stringify(expected)}, got ${JSON.stringify(verdict)}`);
  }
  const projectionDelta = verdict.verdict === "accept" ? "member-added" : "no-change";
  if (projectionDelta !== expected.projection_delta) throw new Error(`${vector.id}: projection mismatch`);
  outcomes.push({ id: vector.id, position: entry.position,
    pack_hash: verdict.pack_hash, ...verdict, projection_delta: projectionDelta,
    replay_verdict: replay.verdict });
}

const mutationOutcomes = [];
for (const vector of vectors.mutation_vectors ?? []) {
  const target = admissions.find(event => event.position === vector.target_position);
  const mutatedEntry = { ...target };
  const mutatedHistory = JSON.parse(JSON.stringify(events));
  const mutation = vector.mutation;
  if (mutation.scope === "entry") {
    mutatedEntry[mutation.field] = mutation.value;
  } else {
    const source = mutatedHistory.find(event => event.position === mutation.position);
    source[mutation.field] = mutation.value;
  }
  const actual = evaluate(mutatedEntry, mutatedHistory);
  if (actual.verdict !== vector.expected.verdict ||
      actual.reason !== vector.expected.reason) {
    throw new Error(`${vector.id}: expected ${JSON.stringify(vector.expected)}, got ${JSON.stringify(actual)}`);
  }
  mutationOutcomes.push({ id: vector.id, verdict: actual.verdict, reason: actual.reason });
}

const auditHistory = events.filter(event => event.position < 5).map(event =>
  event.kind === "bind" ? { ...event, pack_hash: packFiles.get("packs/genero-system-admission-v2.json") } : event);
const retrospective = evaluate({ ...admissions[0], position: 5 }, auditHistory);
if (retrospective.verdict !== "refuse" || outcomes[0].verdict !== "accept") {
  throw new Error("retrospective Lens must not rewrite historical verdict");
}

const result = {
  implementation: "javascript-candidate-evaluator/1",
  status: "independent implementation over shared synthetic vectors; not Stream Pack enforcement",
  pack_schema_validation: "all definitions valid; unknown fields rejected",
  pack_hashes: Object.fromEntries(packFiles),
  outcomes,
  mutation_outcomes: mutationOutcomes,
  retrospective_lens: retrospective,
  historical_verdict_rewritten: false,
  matches_expected_vectors: true,
};
await writeFile(path.join(outDir, "cross-language-results.json"),
  `${JSON.stringify(result, null, 2)}\n`);
console.log(JSON.stringify({
  implementation: result.implementation,
  verdicts: outcomes.map(item => item.verdict),
  pack_hashes_match_vectors: result.matches_expected_vectors,
  retrospective_lens_refuses_without_rewriting_history: !result.historical_verdict_rewritten,
}, null, 2));
