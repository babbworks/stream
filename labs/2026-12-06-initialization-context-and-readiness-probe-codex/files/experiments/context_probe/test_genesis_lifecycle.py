import unittest

from genesis_lifecycle import (
    GenesisFact,
    GenesisStatus,
    WorkingLogState,
    append_genesis,
    append_ordinary_entry,
)


SEED = "sha256:" + "a" * 64
POLICY = "sha256:" + "b" * 64


def valid_genesis(**overrides):
    fact = GenesisFact(
        address=(1, 1),
        segment0=False,
        log_id="log:research",
        roots=("actor:root",),
        recorder="actor:root",
        clock="ntp",
        timezone="UTC",
        seed_hash=SEED,
        policy_hash=POLICY,
    )
    return GenesisFact(**(fact.__dict__ | overrides))


def open_log(state=None, fact=None, **overrides):
    return append_genesis(
        state or WorkingLogState(),
        fact or valid_genesis(),
        expected_seed_hash=SEED,
        available_policy_hashes=frozenset({POLICY}),
        **overrides,
    )


class GenesisLifecycleTests(unittest.TestCase):
    def test_valid_genesis_initializes_at_first_working_log_address(self):
        result = open_log()
        self.assertEqual(result.status, GenesisStatus.ACCEPTED)
        self.assertEqual(result.state.genesis, valid_genesis())
        self.assertEqual(result.state.last_address, (1, 1))

    def test_genesis_is_not_allowed_in_segment_zero(self):
        state = WorkingLogState()
        result = open_log(state, valid_genesis(segment0=True))
        self.assertEqual(result.status, GenesisStatus.UNSUPPORTED)
        self.assertEqual(result.state, state)

    def test_genesis_must_be_at_first_log_address(self):
        state = WorkingLogState()
        result = open_log(state, valid_genesis(address=(1, 2)))
        self.assertEqual(result.status, GenesisStatus.INVALID)
        self.assertEqual(result.state, state)

    def test_genesis_rejects_boolean_address_parts(self):
        state = WorkingLogState()
        result = open_log(state, valid_genesis(address=(True, 1)))
        self.assertEqual(result.status, GenesisStatus.INVALID)
        self.assertEqual(result.state, state)

    def test_non_genesis_entry_cannot_precede_genesis(self):
        state = WorkingLogState()
        result = append_ordinary_entry(state, address=(1, 1), kind="note")
        self.assertEqual(result.status, GenesisStatus.REFUSED)
        self.assertEqual(result.state, state)

    def test_later_genesis_cannot_replace_roots(self):
        first = open_log().state
        after_entry = append_ordinary_entry(first, address=(1, 2), kind="note")
        self.assertEqual(after_entry.status, GenesisStatus.ACCEPTED)
        result = append_ordinary_entry(after_entry.state, address=(1, 3), kind="genesis")
        self.assertEqual(result.status, GenesisStatus.REFUSED)
        self.assertEqual(result.state, after_entry.state)
        self.assertEqual(result.state.genesis.roots, ("actor:root",))

    def test_empty_roots_returns_invalid_without_constructor_panic(self):
        state = WorkingLogState()
        result = open_log(state, valid_genesis(roots=(), recorder="actor:root"))
        self.assertEqual(result.status, GenesisStatus.INVALID)
        self.assertEqual(result.state, state)

    def test_recorder_must_be_declared_root(self):
        state = WorkingLogState()
        result = open_log(state, valid_genesis(recorder="actor:other"))
        self.assertEqual(result.status, GenesisStatus.REFUSED)
        self.assertEqual(result.state, state)

    def test_multi_root_policy_remains_unsupported(self):
        state = WorkingLogState()
        result = open_log(state, valid_genesis(
            roots=("actor:root", "actor:co-root"), recorder="actor:root"
        ))
        self.assertEqual(result.status, GenesisStatus.UNSUPPORTED)
        self.assertEqual(result.state, state)

    def test_seed_must_match_the_reader_identity(self):
        state = WorkingLogState()
        mismatch = open_log(state, valid_genesis(seed_hash="sha256:" + "c" * 64))
        self.assertEqual(mismatch.status, GenesisStatus.REFUSED)
        malformed = open_log(state, valid_genesis(seed_hash="not-a-hash"))
        self.assertEqual(malformed.status, GenesisStatus.INVALID)
        self.assertEqual(mismatch.state, state)
        self.assertEqual(malformed.state, state)

    def test_policy_hash_must_be_well_formed_and_available(self):
        state = WorkingLogState()
        missing = open_log(state, valid_genesis(policy_hash="sha256:" + "c" * 64))
        malformed = open_log(state, valid_genesis(policy_hash="bad"))
        self.assertEqual(missing.status, GenesisStatus.REFUSED)
        self.assertEqual(malformed.status, GenesisStatus.INVALID)
        self.assertEqual(missing.state, state)
        self.assertEqual(malformed.state, state)

    def test_initialized_log_rejects_a_second_genesis_without_mutation(self):
        first = open_log().state
        result = open_log(first)
        self.assertEqual(result.status, GenesisStatus.REFUSED)
        self.assertEqual(result.state, first)

    def test_working_log_addresses_must_increase(self):
        state = open_log().state
        accepted = append_ordinary_entry(state, address=(2, 1), kind="segment")
        self.assertEqual(accepted.status, GenesisStatus.ACCEPTED)
        stale = append_ordinary_entry(accepted.state, address=(1, 9), kind="note")
        self.assertEqual(stale.status, GenesisStatus.INVALID)
        self.assertEqual(stale.state, accepted.state)


if __name__ == "__main__":
    unittest.main()
