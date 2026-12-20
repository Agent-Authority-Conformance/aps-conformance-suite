# VAID A2A vectors at `sig_version` 4, twenty vectors on VAID main at e79dee2, original and corrected clean-room verifier

## Purpose

A record of two runs of this lab maintainer's clean-room verifier over the twenty vectors on VAID's main branch at `e79dee2`. One run uses the verifier exactly as published in `interop/vaid-a2a-main-abe1448-cleanroom-fa652557`. The other uses a corrected copy. The record shows where the two differ and why. It records what each verifier reported. It is not a conformance verdict on VAID or on `vaid-a2a`, and it admits no external family and adds no vocabulary.

The two earlier records, `interop/vaid-a2a-0.1.1-cleanroom-ca6077a2` and `interop/vaid-a2a-main-abe1448-cleanroom-fa652557`, are unchanged. The second of them still describes the verifier at `fa652557` and its run at `abe1448` correctly.

## Targets

- Repository: https://github.com/solara-associates/vaid at e79dee21ba11cfc119cfccc769df4a5934abdd39 (merge of solara-associates/vaid#212), `docs/a2a/v1/vectors/`, twenty vectors, each pinned in `vectors-main-e79dee2.sha256`. Vectors 01 to 18 have the same digests as at `abe1448`. Vector 19 was added in solara-associates/vaid#206 and vector 20 in solara-associates/vaid#212.
- Regression input: the twelve `sig_version` 3 vectors of `vaid-a2a` 0.1.1, pinned in `vectors-vaid-a2a-0.1.1.sha256`, the same manifest the earlier records use. The bytes were taken from VAID at b63e764fb74915d2c73373866aa1427d37ff7066 and match it.

## The verifiers

- `fa652557`: `vaid_cr.py` from `interop/vaid-a2a-main-abe1448-cleanroom-fa652557`, SHA-256 fa652557b5997eeaf83a10211c3400be86fed265ba5dfa487254ba29b9450445. Not copied here. Run R1 uses it unchanged from that directory, with that directory's `run_vectors.py`.
- `14ec8164`: `vaid_cr.py` in this directory, SHA-256 14ec8164e41dcbed3b1ed5c1de4e31b65ec383357a30482cfc80cf54ffc3ab43. It is `fa652557` with one change, shown in full in `vaid_cr.fa652557-to-14ec8164.diff`. The change was made by aeoess on 2026-12-19, after VAID answered the second question in solara-associates/vaid#177 and clarified `docs/a2a/v1/extension.md` section 5 in solara-associates/vaid#206.

The change moves one check. `fa652557` checked that every presented `scope_boundary` is readable (`unknown_scope_kind`) in one pass at step 2a, the leaf and every `/vaidChain` document together, before step 3 authenticated any ancestor. `14ec8164` checks only the leaf at step 2a and checks each ancestor at step 3a, after that ancestor's own signature and expiry. Step 3a reaches only documents in the leaf's lineage, walked by signed `parent_vaid` links. This is the order `extension.md` section 5 states at `e79dee2`.

`run_vectors.py`, `self_test.sh` and `v4_checks.py` are byte-identical to the copies in `interop/vaid-a2a-main-abe1448-cleanroom-fa652557`. `r2_checks.py` is new.

## Readings the prose leaves open

The earlier record named three readings. Their status at `e79dee2`:

- An empty `chain` list in a vector is read as no `/vaidChain` key. VAID confirmed in solara-associates/vaid#177 that vector 17 is correct as written. Vector 19 now covers a present, non-empty `/vaidChain` with no `/vaid`, which both verifiers refuse with `unparseable`.
- The position of the `unknown_scope_kind` check for chain documents. `fa652557` read it as before step 3. VAID's text now places it per ancestor at step 3a, and vector 20 tests it. This is where R1 and R2 differ.
- With `requireVaid` true and no VAID, both verifiers return `fail` with `no_vaid`. `extension.md` now names that code for this case.

## Authorship of the inputs

Vectors 01 to 18 are as described in the earlier record. Vector 19 is VAID's answer to the third of the five questions aeoess asked in solara-associates/vaid#177, and vector 20 is VAID's answer to the second of the two follow-up questions in the same thread. VAID wrote and generated both.

## Runs recorded

Runner for every run: aeoess, 2026-12-20, macOS 27.2.1 arm64, Python 3.14.6, `cryptography` 49.0.0.

### R1. Twenty vectors on VAID main at e79dee2, verifier fa652557

- Result: 19 of 20, exit 1. Vectors 01 to 19 give each vector's expected pair. Vector 20 expects `fail` with `inauthentic` and `fa652557` returns `fail` with `unknown_scope_kind` at step 2a. Full output in `run-fa652557-main-e79dee2-v4.log`.

### R2. Twenty vectors on VAID main at e79dee2, verifier 14ec8164

- Result: 20 of 20, exit 0. Vector 20 stops at step 3 with `inauthentic`. Full output in `run-14ec8164-main-e79dee2-v4.log`.

### R3. Twelve vectors of vaid-a2a 0.1.1, verifier 14ec8164, version 3 path

- Result: 12 of 12, exit 0. The change touches only the version 4 path, and the version 3 path still gives the result the earlier records report. Full output in `run-14ec8164-v3-b63e764.log`.

### Controls

- `self_test.sh` checks the runner's exit codes for each mode, as in the earlier record. Output in `self-test-v4.log` and `self-test-v3.log`, all as expected.
- `v4_checks.py` runs the seventeen version 4 cases of the earlier record against `14ec8164`. 17 of 17, exit 0. Output in `v4-checks.log`.
- `r2_checks.py` runs four cases built from vector 01 against both verifiers, re-signed with the test-only kernel seed published in VAID's vectors README: vector 01 unchanged, an authentic ancestor of unknown kind, an inauthentic ancestor of unknown kind, and a document of unknown kind presented in `/vaidChain` outside the leaf's lineage. Expected codes follow `extension.md` section 5 step 3a at `e79dee2`. `14ec8164` gives all four, exit 0. `fa652557` gives `unknown_scope_kind` at step 2a for the last three. Output in `r2-checks.log`.

These controls are this verifier's own tests and say nothing about VAID.

## What this record establishes

- On VAID main at `e79dee2`, `fa652557` agrees with 19 of 20 expected pairs and `14ec8164` with all 20.
- The one disagreement, vector 20, comes from the check order that `fa652557` used and that VAID's text and reference verifier have since corrected. Vector 20 separates the two orders.
- The correction does not change the result on vectors 01 to 19 or on the twelve version 3 vectors.

## What it does not establish

- It is not independent. The verifier, its correction and its controls were all written by the runner, and the runner asked the questions that vectors 19 and 20 answer.
- Agreement with the expected pairs shows that the two implementations agree on these inputs. It does not show that either is correct on inputs outside them.
- No run of VAID's own reference verifier is recorded here.
- An earlier check of the corrected copy against nineteen vectors at VAID 7540944 on 2026-12-19 is not part of this record.

## Commands

    $ git clone https://github.com/solara-associates/vaid && git -C vaid checkout e79dee21ba11cfc119cfccc769df4a5934abdd39
    $ OLD=../vaid-a2a-main-abe1448-cleanroom-fa652557
    $ python3 -I $OLD/run_vectors.py --sig-version 4 vaid/docs/a2a/v1/vectors vectors-main-e79dee2.sha256
    $ python3 -I run_vectors.py --sig-version 4 vaid/docs/a2a/v1/vectors vectors-main-e79dee2.sha256
    $ mkdir v3 && for f in $(cut -c67- vectors-vaid-a2a-0.1.1.sha256); do git -C vaid show b63e764fb74915d2c73373866aa1427d37ff7066:docs/a2a/v1/vectors/$f > v3/$f; done
    $ python3 -I run_vectors.py v3 vectors-vaid-a2a-0.1.1.sha256
    $ ./self_test.sh vaid/docs/a2a/v1/vectors vectors-main-e79dee2.sha256 4
    $ ./self_test.sh v3 vectors-vaid-a2a-0.1.1.sha256 3
    $ python3 -I v4_checks.py vaid/docs/a2a/v1/vectors/01-valid-two-hop-chain.json
    $ python3 -I r2_checks.py $OLD/vaid_cr.py vaid_cr.py vaid/docs/a2a/v1/vectors/01-valid-two-hop-chain.json

Needs Python 3 and the `cryptography` package.

## Verification split

- result and error code per vector, VAID main at e79dee2 / R1; aeoess; Mode B; author-produced; `vaid_cr.py` at fa652557, written by the runner. The runner also originated the inputs of vectors 07 to 12 and asked the questions that vectors 15 to 20 answer.
- result and error code per vector, VAID main at e79dee2 / R2; aeoess; Mode B; author-produced; `vaid_cr.py` at 14ec8164, written and corrected by the runner, with the same input authorship as R1.
- result and error code per vector, vaid-a2a 0.1.1 / R3; aeoess; Mode B; author-produced; `vaid_cr.py` at 14ec8164, written by the runner. The runner also originated the inputs of vectors 07 to 12.

These records are attributed per layer. Merge of this record is not an end-to-end verification or a family-level verdict.

## Files

- `vaid_cr.py`: the corrected verifier, 14ec8164
- `vaid_cr.fa652557-to-14ec8164.diff`: the full change from the published verifier
- `run_vectors.py`, `self_test.sh`, `v4_checks.py`, `r2_checks.py`: the runner and the controls
- `vectors-main-e79dee2.sha256`, `vectors-vaid-a2a-0.1.1.sha256`: the pinned inputs
- `run-fa652557-main-e79dee2-v4.log`, `run-14ec8164-main-e79dee2-v4.log`, `run-14ec8164-v3-b63e764.log`, `self-test-v4.log`, `self-test-v3.log`, `v4-checks.log`, `r2-checks.log`: the outputs above
- `CHECKSUMS.sha256`: digests of every file above

VAID's vectors are not copied here. They are pinned by the manifests above.
