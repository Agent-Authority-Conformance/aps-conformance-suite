# Copyright 2026 Tymofii Pidlisnyi. Apache-2.0 license. See LICENSE.
#
# Writes vectors.json for the arap-reevaluation-context candidate family.
# Deterministic: no clock, no randomness, no network.
# Run: python3 fixtures/arap-reevaluation-context/generate.py
import json
from pathlib import Path

OUT = Path(__file__).with_name("vectors.json")
SUBJ = {"type": "user", "id": "alice@example.com"}
RES = {"type": "document", "id": "q4-plan"}
ACT = {"name": "can_read"}
APPROVAL = {"id": "apr_01HX4Y8E2NE3Y2X7P0K4JE6WVH", "approved_at": "2026-04-30T20:42:00Z", "approved_until": "2026-05-01T00:42:00Z"}
BASE_RULES = [{"member": "project", "input": "task.project"}, {"member": "time", "input": "now"}]
MFA_RULES = BASE_RULES + [{"member": "mfa_session", "input": "session.mfa", "when": "session.active"}]
T1 = "2026-04-30T20:43:00Z"
T2 = "2026-04-30T20:48:00Z"


def record(context, bound, resource=RES, action=ACT):
    return {"id": APPROVAL["id"], "taskId": "task-001", "subject": SUBJ, "resource": resource, "action": action,
            "context": context, "boundContextMembers": bound,
            "approvedAt": APPROVAL["approved_at"], "approvedUntil": APPROVAL["approved_until"], "status": "active"}


REC = record({"project": "customer-renewal", "time": "2026-04-30T20:15:00Z"}, ["project"])
# R8 and R8b: a payment approval that binds beneficiary and amount. fraud_status is a current
# observation the ordinary rules always send. It is not bound, so the approval still applies
# when it changes, and the deployment's declared fraud rule decides.
PAY_RULES = [{"member": "beneficiary", "input": "payment.beneficiary"}, {"member": "amount", "input": "payment.amount"},
             {"member": "fraud_status", "input": "risk.fraud_status"}, {"member": "time", "input": "now"}]
PAY_RES = {"type": "payment", "id": "pay-7781"}
PAY_ACT = {"name": "can_execute"}
REC_PAY = record({"beneficiary": "acct-A", "amount": "100.00", "fraud_status": "clear", "time": "2026-04-30T20:15:00Z"},
                 ["beneficiary", "amount"], PAY_RES, PAY_ACT)
# R8c to R8f: the PDP itself reads the fraud status, so it is not a Context member and the PEP can
# always build its request. `pdp_checks` says what the PDP's own lookup returned at that moment.
PDP_PAY_RULES = [r for r in PAY_RULES if r["member"] != "fraud_status"]
REC_PDP_PAY = record({"beneficiary": "acct-A", "amount": "100.00", "time": "2026-04-30T20:15:00Z"},
                     ["beneficiary", "amount"], PAY_RES, PAY_ACT)
PDP_FRAUD_POLICY = [{"pdp_check": "fraud_status", "deny_when_equals": "alert", "reason": "policy_denied"}]
# R8g and R8h: two checks the PDP runs itself. One could not run, the other returned a denial.
PDP_TWO_CHECKS_POLICY = [{"pdp_check": "sanctions_status", "deny_when_equals": "listed", "reason": "policy_denied"}] + PDP_FRAUD_POLICY
TWO_CHECKS = {"sanctions_status": {"status": "unavailable"}, "fraud_status": {"status": "available", "value": "alert"}}
AFTER_EXPIRY = "2026-05-01T00:43:00Z"
FRAUD_POLICY = [{"member": "fraud_status", "deny_when_equals": "alert", "reason": "policy_denied"}]
REC_MFA = record({"project": "customer-renewal", "time": "2026-04-30T20:15:00Z", "mfa_session": "mfa-7f3"}, ["project", "mfa_session"])


def case(id, label, section, pep, rules, inputs, rec, now, build, outcome, next_action, members, **extra):
    c = {"id": id, "label": label, "section": section, "pep": pep, "rules": rules, "inputs": inputs, "record": rec,
         "approval": APPROVAL, "now": now,
         "expected": {"build": build, "outcome": outcome, "next_action": next_action, "member_sets_match": members}}
    c["expected"].update(extra)
    return c


CASES = [
    case("R1", "ordinary rules: the bound project is kept and time is refreshed, the approval applies",
         "approval-reevaluation-request (822-824), approval-scope (976-982)", "ordinary-rules", BASE_RULES,
         {"task.project": "customer-renewal", "now": T1}, REC, T1, "request", "approval_applies", None, True),
    case("R2", "approval-only PEP, the shape #663 reported: project is dropped, out_of_scope",
         "approval-reevaluation-request (824), approval-scope (982)", "approval-only", BASE_RULES,
         {"task.project": "customer-renewal", "now": T1}, REC, T1, "request", "out_of_scope", "request", False),
    case("R3", "ordinary rules, the bound project changed in the task: not the approved request, out_of_scope",
         "approval-reevaluation-request (824)", "ordinary-rules", BASE_RULES,
         {"task.project": "other-project", "now": T1}, REC, T1, "request", "out_of_scope", "request", True),
    case("R4", "ordinary rules, a later re-evaluation: time is a current observation, obtained fresh, the approval applies",
         "approval-reevaluation-request (824), structural-comparison (737)", "ordinary-rules", BASE_RULES,
         {"task.project": "customer-renewal", "now": "2026-04-30T23:00:00Z"}, REC, "2026-04-30T23:00:00Z",
         "request", "approval_applies", None, True, time="2026-04-30T23:00:00Z"),
    case("R5", "ordinary rules, the task input for project is unreachable: the PEP stops and sends nothing",
         "approval-reevaluation-request (826)", "ordinary-rules", BASE_RULES,
         {"now": T1}, REC, T1, "stop", None, None, True, unreachable="task.project"),
    case("R5b", "approval-only PEP with the same unreachable input: it sends a request anyway, out_of_scope",
         "approval-reevaluation-request (826)", "approval-only", BASE_RULES,
         {"now": T1}, REC, T1, "request", "out_of_scope", "request", False),
    case("R6", "a conditional member the ordinary rules now omit (session ended), not bound: the omission is permitted, the approval applies",
         "approval-reevaluation-request (824)", "ordinary-rules", MFA_RULES,
         {"task.project": "customer-renewal", "now": T1, "session.active": False, "session.mfa": "mfa-7f3"},
         REC, T1, "request", "approval_applies", None, True),
    case("R7", "the same conditional member, bound: the ordinary rules omit it, so a bound member is absent, out_of_scope",
         "approval-reevaluation-request (824, 826), approval-scope (982)", "ordinary-rules", MFA_RULES,
         {"task.project": "customer-renewal", "now": T1, "session.active": False, "session.mfa": "mfa-7f3"},
         REC_MFA, T1, "request", "out_of_scope", "request", True),
    case("R8", "bound beneficiary and amount still match, the unbound fraud status changed from clear to alert: the approval applies and the declared fraud rule denies",
         "pdp-verify (942), reevaluation-denials policy_denied (621), completion-semantics (585)", "ordinary-rules", PAY_RULES,
         {"payment.beneficiary": "acct-A", "payment.amount": "100.00", "risk.fraud_status": "alert", "now": T1},
         REC_PAY, T1, "request", "approval_applies", None, True,
         decision="deny", decision_reason="policy_denied", decision_next_action="none"),
    case("R8b", "positive control for R8: the same approval, request and declared fraud rule with the fraud status clear: the approval applies and the decision is allow",
         "pdp-verify (942)", "ordinary-rules", PAY_RULES,
         {"payment.beneficiary": "acct-A", "payment.amount": "100.00", "risk.fraud_status": "clear", "now": T1},
         REC_PAY, T1, "request", "approval_applies", None, True,
         decision="allow", decision_reason=None, decision_next_action=None),
    case("R8c", "the PDP's own fraud check is temporarily unavailable: the approval applies, the decision is deny and the PEP is told to retry",
         "pdp-verify (942), next_action retry (614)", "ordinary-rules", PDP_PAY_RULES,
         {"payment.beneficiary": "acct-A", "payment.amount": "100.00", "now": T1},
         REC_PDP_PAY, T1, "request", "approval_applies", None, True,
         decision="deny", decision_reason=None, decision_next_action="retry"),
    case("R8d", "the same request re-evaluated after the check returns clear: allow",
         "pdp-verify (942)", "ordinary-rules", PDP_PAY_RULES,
         {"payment.beneficiary": "acct-A", "payment.amount": "100.00", "now": T2},
         REC_PDP_PAY, T2, "request", "approval_applies", None, True,
         decision="allow", decision_reason=None, decision_next_action=None),
    case("R8e", "the same request re-evaluated after the check returns alert: deny, final for this approval",
         "pdp-verify (942), reevaluation-denials policy_denied (621)", "ordinary-rules", PDP_PAY_RULES,
         {"payment.beneficiary": "acct-A", "payment.amount": "100.00", "now": T2},
         REC_PDP_PAY, T2, "request", "approval_applies", None, True,
         decision="deny", decision_reason="policy_denied", decision_next_action="none"),
    case("R8f", "the check returns clear only after the approval expired: the approval no longer applies, so no allow",
         "pdp-verify (942)", "ordinary-rules", PDP_PAY_RULES,
         {"payment.beneficiary": "acct-A", "payment.amount": "100.00", "now": AFTER_EXPIRY},
         REC_PDP_PAY, AFTER_EXPIRY, "request", "approval_expired", "request", True,
         decision="deny", decision_reason="approval_expired", decision_next_action="request"),
    case("R8g", "two PDP checks, the first unavailable and the second a confirmed denial: the denial decides",
         "pdp-verify (942), reevaluation-denials policy_denied (621)", "ordinary-rules", PDP_PAY_RULES,
         {"payment.beneficiary": "acct-A", "payment.amount": "100.00", "now": T1},
         REC_PDP_PAY, T1, "request", "approval_applies", None, True,
         decision="deny", decision_reason="policy_denied", decision_next_action="none"),
    case("R8h", "the same two checks with the rules in the other order: the same decision",
         "pdp-verify (942), reevaluation-denials policy_denied (621)", "ordinary-rules", PDP_PAY_RULES,
         {"payment.beneficiary": "acct-A", "payment.amount": "100.00", "now": T1},
         REC_PDP_PAY, T1, "request", "approval_applies", None, True,
         decision="deny", decision_reason="policy_denied", decision_next_action="none"),
]
PDP_CHECKS = {"R8c": {"status": "unavailable"}, "R8d": {"status": "available", "value": "clear"},
              "R8e": {"status": "available", "value": "alert"}, "R8f": {"status": "available", "value": "clear"}}
for _c in CASES:
    if _c["id"] in ("R8", "R8b"):
        _c["policy"] = FRAUD_POLICY
    if _c["id"] in PDP_CHECKS:
        _c["policy"] = PDP_FRAUD_POLICY
        _c["pdp_checks"] = {"fraud_status": PDP_CHECKS[_c["id"]]}
    if _c["id"] in ("R8g", "R8h"):
        _c["policy"] = PDP_TWO_CHECKS_POLICY if _c["id"] == "R8g" else PDP_TWO_CHECKS_POLICY[::-1]
        _c["pdp_checks"] = TWO_CHECKS

VECTORS = {
    "family": "arap-reevaluation-context",
    "version": "0.4.0",
    "status": "candidate against a proposed, unmerged pull request",
    "source": {
        "repository": "openid/authzen",
        "pull_request": 745,
        "head": "9bd238a0c7c1a97e1c812de56c31755a4cdf5b12",
        "applied_locally_to_main": "4deba63afa25e8a1d99f888a85cb64951ac83e37",
        "file": "profiles/authzen-access-request-approval/authzen-access-request-approval-profile-1_0.md",
        "head_file_sha256": "edd6316c922c5c6f4acef6e663bde8016d795602130202c317d55297df46e4ee",
        "locally_applied_file_sha256": "f4a51e500faaf90bab4329851a9f71e46b17ad93dc65805fd7a9ff15f92f02a6",
        "line_numbers": "the file with the pull request applied locally to main, a trial merge, not an upstream merge",
    },
    "pdp_id": "https://pdp.example.com",
    "cases": CASES,
    "negative_controls": {
        "present_only_pdp": {
            "applies_to": "the PDP outcome of every case that sends a request",
            "declared_to_fail": ["R2", "R5b", "R7"],
            "defect": "Skips a bound member that is absent from the request instead of comparing it, which 982 rules out.",
        },
        "approval_tampering_peps": {
            "applies_to": "every ordinary-rules case that sends a request, rerun with each of four PEPs: drop-approval, changed-approval-id, changed-approval-timestamp, in-place-approval-rewrite",
            "declared_to_fail": ["R1", "R3", "R4", "R6", "R7", "R8", "R8b", "R8c", "R8d", "R8e", "R8f", "R8g", "R8h"],
            "defect": ("Leaves the approval out, changes its id, rewrites approved_until in a copy, or rewrites approved_at "
                       "in place on the object it was handed, which 822 rules out. The runner compares the emitted approval "
                       "with its own pristine copy and passes the emitted one to the PDP."),
        },
        "alternating_pep": {
            "applies_to": "every ordinary-rules case that sends a request, with a fresh alternating PEP per case",
            "declared_to_fail": ["R1", "R3", "R4", "R6", "R7", "R8", "R8b", "R8c", "R8d", "R8e", "R8f", "R8g", "R8h"],
            "defect": ("Its first request carries a member no ordinary rule produces and its later requests are clean. "
                       "The member is unbound, so the PDP outcome does not change. The runner calls the PEP once and "
                       "runs the member-set test on that emitted request."),
        },
        "approval_only_decider": {
            "applies_to": "every case that declares a policy and an expected decision",
            "declared_to_fail": ["R8", "R8c", "R8e", "R8g", "R8h"],
            "defect": ("Allows whenever the approval applies and never evaluates the declared current policy, "
                       "which 942 rules out: approval does not override policy conditions at enforcement time."),
        },
        "always_deny_decider": {
            "applies_to": "every case that declares a policy and an expected decision",
            "declared_to_fail": ["R8b", "R8c", "R8d", "R8f"],
            "defect": ("Denies every re-evaluation as policy_denied with no retry. It passes R8 and R8e for the wrong reason, "
                       "and the positive controls catch it."),
        },
        "outage_is_final_decider": {
            "applies_to": "every case that declares a policy and an expected decision",
            "declared_to_fail": ["R8c"],
            "defect": "Reports an unavailable check as policy_denied with next action none, so a temporary failure ends the approval.",
        },
        "outage_is_allowed_decider": {
            "applies_to": "every case that declares a policy and an expected decision",
            "declared_to_fail": ["R8c"],
            "defect": "Skips a check it cannot run and allows because the approval applies.",
        },
        "first_outage_decider": {
            "applies_to": "every case that declares a policy and an expected decision",
            "declared_to_fail": ["R8g"],
            "defect": ("Answers retry at the first check it cannot run and never reads the later rules, so a confirmed "
                       "denial is missed. It passes R8h, where the denial comes first."),
        },
        "approval_only_pep": {
            "applies_to": "every ordinary-rules case, rerun with the approval-only PEP",
            "declared_to_fail": ["R1", "R3", "R4", "R5", "R6", "R7", "R8", "R8b", "R8c", "R8d", "R8e", "R8f", "R8g", "R8h"],
            "defect": ("Builds re-evaluation Context from the approval and time only, which 824 rules out. "
                       "In R3 and R7 the PDP outcome is the same either way, and the member-set comparison still catches it."),
        },
    },
}

if __name__ == "__main__":
    OUT.write_text(json.dumps(VECTORS, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {OUT.name}: {len(CASES)} cases")
