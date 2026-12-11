# Clarifications

Dated entries. Files listed in this record's digest set (`SHA256SUMS.txt`) are not
modified after the run. A later correction to one of them is recorded here. Earlier
text and evidence remain unchanged.

## 2026-12-11: README.md and PROVENANCE.md, attribution of the decision-to-effect chain

**Previous wording.** `README.md`, section "The seam", reads: "imran-siddique named the
non-transitive chain on #149 (2026-09-09T04:01:23Z):". `PROVENANCE.md`, section "Rule
under test", dates the scope to the 2026-09-09 exchange and names no earlier source for
the chain. Both files stay as pinned.

**Why this is corrected.** The pinned wording credits the 2026-09-09 restatement as the
point where the chain was named. The discussion on cosai-oasis/ws4-secure-design-agentic-systems#149
shows an earlier formulation by another contributor, and this record should say so.

**Correction.**

- *Earliest documented formulation in this discussion.* darklordVirtual, comment of
  2026-08-27T19:04:03Z
  (https://github.com/cosai-oasis/ws4-secure-design-agentic-systems/issues/149#issuecomment-5443926273).
  It names three properties (exact-call integrity, execution-boundary integrity, effect
  verification), states that the claims are not transitive in four rules, proposes three
  edge conformance tests, one per property, and credits REMORA. It builds on his
  comments of 2026-08-20T21:23:42Z
  (https://github.com/cosai-oasis/ws4-secure-design-agentic-systems/issues/149#issuecomment-5361848671)
  and 2026-08-22T15:12:52Z
  (https://github.com/cosai-oasis/ws4-secure-design-agentic-systems/issues/149#issuecomment-5381095802).
  No earlier comment on #149, and not the issue body, uses these terms.
- *Articulation and development.* imran-siddique, comment of 2026-09-09T04:01:23Z
  (https://github.com/cosai-oasis/ws4-secure-design-agentic-systems/issues/149#issuecomment-5595582544),
  adopted the non-transitivity as the frame for #149, restated the four rules in the
  wording `README.md` quotes, set out why each of the three tests isolates one relation,
  required that a read-back which cannot be performed yields a not-established value
  with a reason rather than a pass or a fail, and defined the scope of the vector set
  this record answers.
- *This record's contribution.* The conversion into executable candidate cases: eleven
  cases with one property each, the fixture-local evidence shape, the standalone checker
  and harness, and the re-expression of REMORA V-02, V-13 and V-14 as new fixtures,
  authored by aeoess within the scope agreed on 2026-09-09 (`PROVENANCE.md`).

"Earliest documented formulation" refers to the #149 discussion only. It is not a claim
about research priority anywhere else.

**What did not change.** No case file, checker input, expected result, observed result,
checker, harness or `results.json` changed, and `README.md`, `PROVENANCE.md` and
`SHA256SUMS.txt` are byte-identical to the run. Checked on 2026-12-11 in this directory:
`shasum -a 256 -c SHA256SUMS.txt` reports every listed file OK, `python3 adapter/py/run.py`
exits 0 with "verify: committed fixtures, expectations and results.json all agree",
`python3 adapter/py/test_checker.py` and `python3 adapter/py/test_harness.py` exit 0.
