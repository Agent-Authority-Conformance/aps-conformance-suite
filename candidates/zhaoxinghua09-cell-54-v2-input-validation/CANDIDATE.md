# Candidate — input validation of an `aps-action-ref-v2` object (§4.1, REQ-4.1-3)

Submitted by: Xinghua Zhao (`zhaoxinghua09-cell`).

Specification targeted: `draft-pidlisnyi-aps-04`, Section 4.1, `REQ-4.1-3` (line 813 in the
spec tree at `b0bf645c`). Related rows are `REQ-4.1-1`, `REQ-4.1-2`, `REQ-4.1-4` and
`REQ-4.1-9`, which are covered elsewhere and are not claimed here.

Normative text used: `https://www.ietf.org/archive/id/draft-pidlisnyi-aps-04.txt`, retrieved
2026-11-29, 720,711 bytes, sha256
`6912754a92ae82790568ca2169b9b74ab0a24e6aef485b3f0366eb7d1f2a1eb3` after UTF-8 re-encoding
(the archive copy is served with CRLF line endings; the hash is of the re-encoded text, and the
line numbers below are the archive copy's own). The sentence this directory rests on is quoted
verbatim in "What this measures" below; every expected value is read off that sentence, not off
any implementation.

Repository and commit: `zhaoxinghua09-cell/lgd-passport`, commit `7a02f29ca14988a79879bc0ef337c82c614cb925` — the two
runners under `zc/v2_candidates/` and the vector file under `zc/vectors/`. That commit is the
pinned source; the files are also copied into this directory so it runs without network access.

License: Apache 2.0, the same license as this repository and as the submitter's repository.

## What this measures

`REQ-4.1-3` is one sentence with six rejection duties:

> A verifier MUST reject an object with an unknown or duplicate member, a non-I-JSON value,
> a non-canonical scope array, an invalid timestamp, or an invalid hexadecimal field.

Your `docs/ID-COVERAGE.md` records this row as PARTIAL, and its note is specific: the only
asserted duplicate rejection in the tree is on the historical draft-01 four-field object
`{agentId, actionType, scopeRequired, timestamp}`, and per clause — unknown member, duplicate
member, non-I-JSON value, non-canonical scope array, invalid timestamp, invalid hexadecimal
field — no reachable test presents any of the six on an `aps-action-ref-v2` object.

This directory presents all six on that object, and on the eight members your own note lists
for the 48 v2 input objects in the corpus (`agent_id`, `action_type`, `target`, `payload_ref`,
`issued_at`, `nonce`, `scope_required`, `profile`).

| case | clause exercised | expected |
|---|---|---|
| `v2-object-well-formed` | control | ACCEPT |
| `unknown-member`, `unknown-member-typo` | unknown member | REJECT |
| `duplicate-member-raw` | duplicate member, raw text | REJECT |
| `non-ijson-int` | non-I-JSON value | REJECT |
| `timestamp-lowercase-z`, `-lowercase-t`, `-offset`, `-second-precision`, `-six-fraction` | invalid timestamp | REJECT |
| `hex-payload-uppercase`, `hex-payload-short`, `hex-nonce-uppercase`, `hex-nonce-nonhex` | invalid hexadecimal field | REJECT |
| `scope-not-array`, `scope-non-string`, `scope-unsorted`, `scope-duplicate`, `scope-not-nfc` | non-canonical scope array | REJECT |
| `scope-astral-sorted`, `scope-two-sorted` | controls | ACCEPT |
| `not-json` | parse floor | REJECT |

Two of the cases exist because they are where loose implementations differ from strict ones,
and a refusal assertion alone cannot tell them apart:

- `duplicate-member-raw` carries two `agent_id` members in the text. A parser that converts to
  an ordinary map first cannot see this at all, so the case is decided before conversion —
  which is what `REQ-4.1-4` asks of the parser and what `REQ-4.1-3` asks of the verifier.
- `scope-astral-sorted` is a **positive** control. An implementation that refuses anything
  unusual in a scope array passes all five scope refusals and fails here: `😀` sorts after
  ASCII by UTF-8 bytes and is a legitimate scope element. Without this case a blanket refusal
  would look like conformance.

## How to run

```sh
python runners/v2validate_check.py            # Python side, 22 cases
node   runners/v2validate_check.mjs           # Node side, 22 cases
python runners/parity_check.py                # both sides, per case, plus negative control
python runners/mutants_check.py               # six broken copies; each must be caught
```

The two implementations share no code and no helper library. The Python side detects duplicate
names through `object_pairs_hook` and unsafe integers through `parse_int`; the Node side scans
the raw text for member names and for integer literals, because `JSON.parse` silently keeps the
last of two duplicate names and rounds integers past 2^53-1. Both then check the same six
duties over the parsed object with character-class predicates and `NFC` normalization.

`parity_check.py` runs each case on both sides, compares the computed result, the reason string
and (where present) the layer name, then reruns with every `expect` replaced by a sentinel that
matches nothing — both sides must go red, so a comparator that always prints `ok` is visible.

`mutants_check.py` tests the cases themselves rather than the comparator. It loads the Python
side six times and breaks one duty in each copy — duplicate names accepted, timestamp unchecked,
hex unchecked, scope unchecked, member list widened, NFC comparison dropped — then requires that
the cases catch each break. A mutant that survives means the cases for that duty are written but
not load-bearing.

## Evidence

Recorded run of this directory, on the machine that produced it:

```text
python  TOTAL 22  pass=22 fail=0
node    TOTAL 22  pass=22 fail=0
parity  PASS  py 22/22  js 22/22  same verdict 22/22  same reason 22/22  negative control caught
mutants PASS  baseline all-pass  survivors=0 of 6
            M1-duplicate-accepted   killed  pass=21/22  first fail=duplicate-member-raw
            M2-timestamp-unchecked  killed  pass=17/22  first fail=timestamp-lowercase-z
            M3-hex-unchecked        killed  pass=18/22  first fail=hex-payload-uppercase
            M4-scope-unchecked      killed  pass=17/22  first fail=scope-not-array
            M5-members-too-wide     killed  pass=19/22  first fail=v2-object-well-formed
            M6-nfc-unchecked        killed  pass=21/22  first fail=scope-not-nfc
```

M6 is the one worth reading: dropping the NFC comparison loses exactly one case, so without the
`scope-not-nfc` vector a real permissiveness would have gone unnoticed — that is what a mutant
run is for, and it is also why a single control per duty is not enough.

The parity comparison covers the thirteen pairs in the submitter's set (187 cases in total);
this directory carries the one pair it is about, and `parity_check.py` runs whichever pairs are
present. The negative control found a real defect while this was being written: the Node runner
used to fall back to its default vector file when given a positional path it did not recognize,
so the tampered run silently re-read the untampered file and reported success. The positional
path is now honored; the control fails as it should.

`CHECKSUMS.sha256` covers every file in this directory except itself.

## Limits

Stated plainly, because a candidate that overstates itself is worse than a small one:

1. **This is not evidence that your implementation rejects these.** It is evidence that two
   independent implementations of ours do, on the object and members your coverage note
   describes. Whether your parser refuses a duplicate member, or refuses an uppercase
   `payload_ref`, is something your runners would have to present; nothing here asserts it.
2. **The order in which the six duties are applied is our declaration, not the draft's.** The
   runner applies duplicate → unknown → non-I-JSON → timestamp → hex → scope, and records it in
   `ORDER`. Two objects that violate different duties in different positions will produce
   different reason strings depending on order, and a reference implementation may legitimately
   choose another order. The reason strings are ours; the refusals are what the clause requires.
3. **`non-ijson-int` is one shape of the non-I-JSON duty, not the whole of it.** It presents an
   integer past 2^53-1. NaN and Infinity have no JSON literal, so they cannot appear in the
   input text at all; re-encoding a parsed object is a different surface and is not covered here.
4. **`scope-not-nfc` covers one normalization direction.** An NFD element is refused. Whether a
   conforming implementation should also refuse other normalization forms, or accept and
   normalize them, is not settled by the clause text and is not asserted.
5. **Only Section 4.1 objects.** No receipt, no delegation, no dispatch: the enforcement
   boundary that would consume such an object is out of scope, and so is any claim about
   `REQ-4.1-7`/`-8` recomputation.
6. **One platform caveat.** On Windows, Node 22.23.2 exits with `-1073740791` when its working
   directory path contains non-ASCII characters; the runs above were made in an ASCII path. The
   same limitation is recorded in the submitter's other candidate.
7. **The mutant run breaks only the Python side.** Six mutants, one duty each, all caught; that
   says this vector set is load-bearing against a permissive Python implementation. It says
   nothing about the Node implementation, which is not mutated — parity covers it, mutants do not.
