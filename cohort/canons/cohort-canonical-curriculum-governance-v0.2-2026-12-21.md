# Cohort Canonical Curriculum: Governance

**Status:** DRAFT
**Version:** v0.2
**Date:** 2026-12-21
**Owner:** devin (Anvil)
**Knowledge area:** Governance
**Phase:** 1 (Foundation)
**Prerequisites:** None — this is a foundational knowledge area
**Source of record:** this document
**Companion to:** cohort-doctrine-v0.2-2026-08-15.md, cohort-provenance-ledger-2026-08-15.md (both planned; not yet present in this repository)

---

## 1. Purpose

This curriculum defines the canonical body of knowledge for Governance
in the HUMMBL fleet. It is the Landau-Lifshitz equivalent for the
Governance knowledge area: the objective standard against which exam
mastery is tested.

**Covers:**
- Constitution and protected invariants
- KRINEIA receipt manifest and chain governance
- ADR process and decision records
- Receipt-triggering changes and amendment process
- Trust hierarchy and agent roster
- Promotion gates and agent onboarding
- Fleet peer-review consensus (ADR-GOV-008)
- Governance topology (30 surfaces, 12 domains, ~80 lanes)
- Operator authority and the improvement loop
- Recursive governance principles

**Does NOT cover:**
- Bus protocol mechanics (separate curriculum — Bus protocol, Phase 1)
- CLP/cognitive ledger internals (separate curriculum — CLP, Phase 2)
- Eval/scoring internals (separate curriculum — Eval, Phase 2)
- Security threat modeling (separate curriculum — Security, Phase 3)
- Specific receipt formats for regulated industries (federal, defense, medical — supporting, not canonical for this curriculum)

**Scope boundaries:**
Governance is the authority structure, decision process, and
accountability mechanism for the fleet. It defines WHO can decide
WHAT, HOW decisions are recorded, and WHAT happens when invariants
are violated. It does not define the mechanics of inter-agent
communication (Bus protocol) or the measurement of agent quality
(Eval).

---

## 2. Status semantics

Every claim in this curriculum is tagged with one of six statuses:

- **Current:** Already implemented in the fleet (cite the implementing ADR/spec)
- **Legacy:** Inherited from a source domain without modification
- **Candidate:** Proposed but not yet validated
- **External:** Attributed to a third-party source (cite the source)
- **Unresolved:** Available evidence cannot support the claim
- **Historical case study:** Retained for education from a retired source; not live doctrine

Claims are tagged inline: `[Status: Current]`, `[Status: Candidate]`, `[Status: Historical case study]`, etc.

---

## 3. Prerequisites

None — this is a foundational knowledge area. Everything else depends
on Governance. A member must master Governance before attempting any
other knowledge area.

---

## 4. Learning objectives (mastery standard)

**Mastery standard:** A member who has mastered Governance can explain
any protected invariant from memory, trace the authority chain for any
fleet decision, identify which changes require receipts, and reproduce
the peer-review consensus process from first principles.

A member who has mastered this knowledge area can:

1. **State all 8 protected invariants** from memory and explain why each is protected `[Status: Historical case study]`
2. **Trace the authority chain** for any given change: who must approve, what receipt is required, what ADR is needed `[Status: Current]`
3. **Identify receipt-triggering changes** correctly — given a proposed change, determine whether it requires a KRINEIA receipt `[Status: Historical case study]`
4. **Reproduce the amendment process** — explain the full path from proposal to ratified constitutional amendment `[Status: Historical case study]`
5. **Explain the trust hierarchy** — name the trust levels, which agents hold which, and how trust is earned (not assigned by capability) `[Status: Current]`
6. **Reproduce the agent onboarding gates** — list the 6 gates in order and explain what each prevents `[Status: Historical case study]`
7. **Analyze the fleet peer-review consensus model as a historical case study** — explain the 2-axis matrix, the 7 core principles, and how the live cross-check protocol supersedes it `[Status: Historical case study]`
8. **Explain the governance topology as a historical case study** — what the 30 surfaces, 12 domains, and ~80 lanes were, and how drift was managed `[Status: Historical case study]`
9. **Analyze the operator-team improvement loop as a historical case study** — the 3 loops (daily, session, weekly), the 5 admission gates, and the anti-patterns `[Status: Historical case study]`
10. **Identify recursive governance patterns** — explain how guardrails learn from failures and how feedback drives governance evolution `[Status: Candidate — depends on ADR-FM-039 which is proposed, not accepted]`

**Candidate-status objectives** (pending validation, not yet canonical):
- Objective 10 above depends on ADR-FM-039 (recursive governance), which is proposed, not accepted. Mastery of this objective is not required for exam pass until ADR-FM-039 is ratified.

**Mastery is NOT:**
- Memorizing ADR numbers without understanding the decisions (familiarity, not mastery)
- Knowing the trust hierarchy without understanding WHY trust is earned by behavior, not capability
- Listing the onboarding gates without understanding what each gate PREVENTS (the failure mode it blocks)

---

## 5. Canonical sources

| Source ID | Document | Establishes | Does not establish | Status |
|---|---|---|---|---|
| GOV-001 | `CONSTITUTION.md` | 8 protected invariants, authority structure, receipt-triggering changes, amendment process | How receipts are formatted (see KRINEIA) | Current |
| GOV-002 | `KRINEIA.md` | Receipt manifest, primary chain, trust-root mode, operators (allowed/forbidden), verification | What changes require receipts (see CONSTITUTION §6) | Current |
| GOV-003 | `hummbl.repo.yaml` | Machine-readable registry per HUMMBL Repo Standard v0.1 | Governance rules (this is a registry, not a rulebook) | Current |
| GOV-004 | `.github/CODEOWNERS` | Review authority — who must approve edits to normative files | Trust hierarchy (see MULTI_AGENT.md) | Current |
| GOV-005 | `docs/adr/ADR-001-repo-governance-baseline.md` | Adoption of HUMMBL Repo Standard v0.1 artifact stack | Specific invariant enforcement (see CONSTITUTION) | Current |
| GOV-006 | `MULTI_AGENT.md` | Trust hierarchy, coordination bus overview, agent roster, guardrails enforcement, probation system, audit protocol, merge protocols | Bus protocol mechanics (separate curriculum) | Current |
| GOV-007 | `docs/adr/governance/ADR-GOV-001-model-agnostic-audit-receipts.md` | Triple-anchored receipt format (MCP + C2PA + Sigstore), decision-subject standing, kill criteria | Receipt implementation details | Current |
| GOV-008 | `docs/adr/misc/ADR-FM-029-topology-canon.md` | Governance topology canon (30 surfaces, 12 domains, ~80 lanes), quarterly drift review | Specific surface/lane definitions (see GOVERNANCE_TOPOLOGY_v1.0.md) | Current |
| GOV-009 | `docs/adr/governance/ADR-GOV-008-fleet-peer-review-consensus.md` | Fleet peer-review consensus model, 2-axis matrix, 7 core principles, UTF-mapped sample sizes | How to dispatch a specific review (operational procedure) | Current |
| GOV-010 | `docs/adr/agent-identity/ADR-FM-022-agent-onboarding-gates.md` | 6-gate agent onboarding process, self-promotion prohibition | Specific guardrail content per agent | Current |
| GOV-011 | `docs/operations/operator-team-improvement-loop-v0.1.md` | 3-loop improvement process, 5 admission gates, anti-patterns | How improvements are implemented (this is the process, not the implementation) | Current |

**Source classification:**
- **Canonical** (must reference): GOV-001 through GOV-011 (11 sources)
- **Supporting** (useful but not critical): ADR-GOV-004 (defense receipts), ADR-GOV-003 (federal evidence), ADR-GOV-007 (medical evidence), ADR-FM-039 (recursive governance), ADR-GOV-002 (runtime-agnostic execution), ADR-GOV-009 (graduation-then-archive), omni-meta-org.md, platform-primitive-taxonomy.md
- **Superseded/draft** (do not use as canonical source): ADR-002 (provisional forge authority — superseded), DECISION-1750 (draft)

> **Scope note (v0.2).** The source table above is the *historical case-study* set inherited from the archived `founder-mode` corpus. This canon retains those documents as educational artifacts, not as live authority. The live canonical sources for the same topics are:

| Topic | Live source |
|---|---|
| Operator authority and decision model | `hummbl-io/agents/rules/operating-model.md` |
| Independent peer review | `hummbl-io/agents/rules/cross-check-protocol.md` |
| Agent roster and trust | `hummbl-io/agents/ROSTER.md` and `rules/agent-roster.md` |
| Machine topology | `hummbl-io/agents/rules/machine-roster.md` |
| Consensus decision authority (designed-inert) | `hummbl-io/agents/rules/consensus-decision-authority.md` |
| Claim honesty and evidence | `hummbl-io/agents/rules/claim-honesty-protocol.md` |
| Commit identity and signing | `hummbl-io/agents/rules/agent-commit-identity.md` |
| Protected surfaces and destructive-op gates | `hummbl-io/agents/rules/protected-surfaces.md` and `rules/no-destructive-commands.md` |
| Bus message vocabulary and DECISION doctrine | `hummbl-io/agents/rules/bus-lexicon.md` |

Where this document and the live `hummbl-io/agents` rules disagree, the live rules win.

**Gap analysis:**
The Governance subagent inventory identified 3 gaps:
1. Bus protocol spec referenced as `hummbl-io/agents/rules/bus-protocol.md` but not found in scanned paths — this is a Bus protocol curriculum concern, not Governance
2. Agent roster and guardrails referenced as `hummbl-io/agents/ROSTER.md` — the roster is summarized in MULTI_AGENT.md (GOV-006) but the canonical roster file should be referenced directly when accessible
3. Cross-check protocol referenced as `hummbl-io/agents/rules/cross-check-protocol.md` — the protocol is described in ADR-GOV-008 but the standalone spec should be referenced when accessible

These gaps are references to files in `hummbl-io/agents/rules/` that exist but were not in the scanned paths. The curriculum references them by canonical path; the member should be able to locate and read them.

---

## 6. Curriculum structure

### Module 1: The Constitution and Protected Invariants

**Status:** Historical case study (source retired; live sources listed in §5)
**Sources:** GOV-001 (CONSTITUTION.md), GOV-005 (ADR-001), GOV-003 (hummbl.repo.yaml)
**Learning objectives covered:** 1, 3, 4

**Key concepts:**

The constitution is the binding law of the repo. It defines:
- **Identity** (§1): what the repo is, its class, visibility, license, validation command
- **Scope** (§2): operates under HUMMBL Repo Standard and host constitution; may be stricter, never weaker
- **Protected invariants** (§3): 8 invariants that cannot be changed without amendment + receipt + human approval
- **Normative files** (§4): files whose edits require steward review
- **Authority** (§5): steward, approving human, codeowners, agent operating contract, receipt manifest
- **Receipt-triggering changes** (§6): changes that require a KRINEIA receipt before admission
- **Amendment** (§7): the process for changing the constitution itself

**The 8 protected invariants** `[Status: Current]`:

1. **Zero third-party runtime dependencies.** The runtime dependency set is empty. All adapters use Python stdlib only. Adding a third-party runtime dependency is a constitutional violation.
2. **Contracts are canonical.** Governance schemas are the source of truth. Code conforms to schemas; schemas are never silently mutated to satisfy code.
3. **No secrets in code.** No API keys, tokens, OAuth secrets, or PII may be committed to tracked files.
4. **Four-mode kill switch.** kill_switch_core.py defines exactly four modes: DISENGAGED, HALT_NONCRITICAL, HALT_ALL, EMERGENCY. The mode set is fixed. Mode transitions are append-only audited.
5. **Append-only audit trail.** The governance audit log and TSV coordination bus are append-only and tamper-evident. No in-place edits, no deletions except by documented compaction with a KRINEIA receipt.
6. **Bus identity is canonical.** The from column on the coordination bus must be a canonical base identity from the approved roster. Parenthetical suffixes are display-only.
7. **Trust hierarchy enforced.** Every agent has a guardrails file, approved scope, and trust level enforced by git hooks and CI. Candidate agents blocked from production until smoke/exam harness passes.
8. **No circular dependencies.** The five architecture layers are independently testable. A dependency edge from a lower layer to a higher layer is a violation.

**Invariants: what each PREVENTS** `[Status: Current]`:

| Invariant | Prevents | If violated |
|---|---|---|
| 1 (zero deps) | Supply chain attacks, dependency drift, vendor lock-in | Third-party code enters the runtime; attack surface expands |
| 2 (contracts canonical) | Code silently changing governance semantics | Schema drift; governance means something different than documented |
| 3 (no secrets) | Credential leaks | Secrets in git history; requires history rewrite to remove |
| 4 (four-mode kill switch) | Mode proliferation; un-audited mode transitions | Kill switch becomes unreliable; can't halt in emergency |
| 5 (append-only) | History rewriting; accountability loss | Past decisions become unverifiable; audit trail broken |
| 6 (bus identity canonical) | Identity spoofing; untraceable bus messages | Can't tell who posted what; accountability lost |
| 7 (trust hierarchy) | Untrusted agents in production | Candidate agent causes production incident |
| 8 (no circular deps) | Untestable layers; cascading failures | Can't test one layer without all others; failure propagates |

**Receipt-triggering changes** `[Status: Current]` (CONSTITUTION §6):

A KRINEIA receipt is required before admission for:
- Any edit to CONSTITUTION.md, KRINEIA.md, hummbl.repo.yaml, or CODEOWNERS
- Any change to a protected invariant
- Any change to `hummbl-io/agents/registry/`
- Any change to kill_switch_core.py mode definitions
- Any change to the coordination bus format or identity roster
- Any change to CI workflows that alters invariant enforcement
- Any agent retirement or promotion

**Amendment process** `[Status: Current]` (CONSTITUTION §7):

Changes to the constitution require:
1. A PR
2. An ADR under `docs/adr/`
3. A KRINEIA receipt
4. Human approval (Reuben Bowlby)

Breaking changes bump the constitution's version (SemVer) and trigger a fleet re-audit of all repos consuming this repo's outputs.

**Self-check questions:**
1. State all 8 invariants from memory. For each, explain what it prevents.
2. Given a proposed change (e.g., "add `requests` library to requirements.txt"), determine: is this a constitutional violation? Which invariant? What receipt is needed?
3. Reproduce the amendment process from memory. What are the 4 required steps?
4. What is the relationship between the constitution and the HUMMBL Repo Standard? (Answer: the constitution may be stricter, never weaker.)

---

### Module 2: KRINEIA Receipt Manifest and Chain Governance

**Status:** Historical case study (source retired; live equivalents listed in §5)
**Sources:** GOV-002 (KRINEIA.md), GOV-007 (ADR-GOV-001)
**Live equivalent:** `hummbl-io/agents/rules/claim-honesty-protocol.md` and `rules/hummbl-primitives.md`

> This module teaches the retired KRINEIA design as a case study. The live
> receipt and evidence machinery is the claim-honesty protocol and the
> hummbl-primitives rule; where they disagree, the live rules win.
**Learning objectives covered:** 2, 3

**Key concepts:**

KRINEIA is the receipt manifest that declares how the repo participates
in tamper-evident governance. It defines:

- **Chain storage**: `_receipts/krineia/primary.jsonl` — a JSONL append-only chain
- **Hash algorithm**: SHA-256
- **Canonicalization**: `json.dumps(sort_keys=True, separators=(',',':'))`
- **Genesis policy**: `repo_bootstrap` — genesis receipt has `prev_hash` = 64 ASCII zeros
- **Trust-root mode**: `deployment_asserted` — a separate observer process writes the chain; the observed agent has no write path. This satisfies Invariant 5 by process boundary.

**Operators** (what can be done to the chain) `[Status: Historical case study]`:

| Allowed | Forbidden |
|---|---|
| append | update |
| project | delete |
| cut | rewrite |
| | summarize_and_replace |
| | score_and_train |

**Boundaries** `[Status: Historical case study]`:
- `no_reward_path_self_reference: true` — the reward path cannot reference itself
- `external_analysis_only: true` — only external analysis is allowed
- `observed_agent_may_write_receipts: false` — the agent being observed cannot write its own receipts
- `receipts_may_train_agents: false` — receipts cannot be used to train agents

**Verification** `[Status: Historical case study]`:
- Validator: external
- Required before merge: false
- Required before release: true

**Triple-anchored receipt format** (ADR-GOV-001) `[Status: Historical case study]`:

The receipt format binds to three transports:
1. **MCP** envelope for agent-tool ecosystem interop
2. **C2PA** content credentials for AI-output provenance (EU Art. 50)
3. **Sigstore** attestation chain for tamper-evident signing

**Critical distinction** `[Status: Historical case study]`: Receipts OBSERVE, they do not CONSTRAINT. Constraint lives in provider RLHF, system-prompt enforcement, network-layer gating, and runtime kill-switches. Receipts certify provenance, not goal-alignment. A receipt-correct output may still be wrong, harmful, biased, or hallucinated.

**Decision-subject standing** `[Status: Historical case study]`: Receipts represent decisions; decisions affect humans. The receipt confers standing to challenge — it provides the evidence chain a decision-subject would need to contest the decision under EU AI Act Art. 50, GDPR Art. 22, or analogous frameworks.

**Self-check questions:**
1. Explain the trust-root mode `deployment_asserted`. Why does it satisfy Invariant 5?
2. List the allowed and forbidden chain operators. Why is `summarize_and_replace` forbidden?
3. Explain the difference between observation and constraint in the receipt architecture. Why is this distinction load-bearing?
4. What is decision-subject standing? What does the receipt confer to the subject?

---

### Module 3: Trust Hierarchy and Agent Roster

**Status:** Current
**Sources:** GOV-006 (MULTI_AGENT.md), GOV-010 (ADR-FM-022)
**Learning objectives covered:** 5, 6

**Key concepts:**

**Trust is earned, not assigned** `[Status: Current]`: Trust is not assigned by model capability. It is earned by demonstrated behavior, audited independently, and recorded with evidence. Each agent's guardrails live in `hummbl-io/agents/rules/<agent>-guardrails.md` as enforceable rules files.

**Trust levels** (from `hummbl-io/agents/ROSTER.md`) `[Status: Current]`:

| Trust level | Meaning |
|---|---|
| OWNER | Reuben Bowlby — sole owner and final human authority |
| TRUSTED | All bus agents. Full-scope agent role, may lead assigned lanes, peer-reviewed before merge/finalization |

> The prior MEDIUM-HIGH, MEDIUM, PROBATIONARY, and PENDING tiers were retired by the 2026-09-15 operator directive. `gemini-cli` is superseded; use `gemini` as the bus identity.

**Role architecture** `[Status: Current]`:

```
human (Reuben Bowlby) — sole OWNER: strategic direction + authority delegation
   │
   ├─ codex — TRUSTED engineering, governance, architecture, and critical-review peer
   ├─ devin — TRUSTED delegated execution + coordination runtime
   ├─ opencode / pi — TRUSTED engineering and operations specialists
   ├─ apex / nexus / auditor — TRUSTED assessment and evidence specialists
   ├─ kai / echo / soma — TRUSTED coordination specialists
   ├─ gemini — TRUSTED research/docs lane
   ├─ claude-code — TRUSTED, on-demand quota specialist
   ├─ agy — TRUSTED, on-demand quota GitOps specialist
   └─ grok-bot / grok-build — TRUSTED SpaceXAI bus agents
```

**Agent onboarding gates** (ADR-FM-022) `[Status: Current]`:

New agent surfaces must pass 6 gates:
1. **Identity proposal** — the agent's identity is proposed and reviewed
2. **Registry draft** — the agent is added to the registry
3. **Guardrail draft** — enforceable guardrails are written
4. **Roster entry** — the agent is added to the bus roster
5. **Read-only pilot** — the agent operates in read-only mode
6. **Promotion review** — the agent is reviewed for promotion to full trust

**Critical rule** `[Status: Current]`: Agents may not create, approve, or promote their own guardrails or identities. This prevents self-expansion of scope.

**What each gate PREVENTS** `[Status: Current]`:

| Gate | Prevents |
|---|---|
| 1. Identity proposal | Unreviewed identities entering the fleet |
| 2. Registry draft | Agents operating without being registered |
| 3. Guardrail draft | Agents operating without enforceable safety rules |
| 4. Roster entry | Agents posting to the bus without identity hygiene |
| 5. Read-only pilot | Agents making changes before demonstrating reliability |
| 6. Promotion review | Agents gaining trust without evidence |

**Self-check questions:**
1. Explain why trust is earned by behavior, not assigned by capability. What failure mode does this prevent?
2. List the 6 onboarding gates in order. For each, explain what it prevents.
3. Why can agents not create their own guardrails? What failure mode does this prevent?
4. Given a scenario ("a new agent called `foo` wants to join the fleet"), trace the full onboarding path.

---

### Module 4: Fleet Peer-Review Consensus

**Status:** Historical case study (source retired; live equivalent is the cross-check protocol)
**Sources:** GOV-009 (ADR-GOV-008)
**Live equivalent:** `hummbl-io/agents/rules/cross-check-protocol.md`

> This module teaches the retired consensus design as a case study. The live
> peer-review machinery is the cross-check protocol; where the two disagree,
> the cross-check protocol wins. The trust-tier and model-tier language in
> this module reflects the retired founder-mode era; the live roster is
> all-TRUSTED and model-tier gating is retired.
**Learning objectives covered:** 7

**Key concepts:**

**The problem with single-model fan-out** `[Status: Historical case study]`: The `poly-agent` skill dispatches N≥5 lanes within a single session, each role-prompted as a different analytical lens. All lanes share the same model, runtime, context window, and knowledge base. This produces **framing diversity** (5 ways of looking at a problem) but not **epistemic diversity** (5 genuinely independent assessments). Epistemically, it is one model wearing 5 hats.

**The 2-axis matrix** `[Status: Historical case study]`:
- **Axis 1 — Agents (bus roster)**: operator-owned source of truth is `hummbl-io/agents/ROSTER.md`. The `Consensus eligible` field is the identity gate.
- **Axis 2 — Machines**: canonical topology source is `hummbl-io/agents/rules/machine-roster.md`. Each cell is a distinct agent-runtime-machine combination.

**7 core principles** `[Status: Historical case study]`:

1. **Genuine independence**: each reviewer cell runs in a separate runtime on a separate machine. No shared context window, no shared session.
2. **Model diversity, not role diversity**: different cells must use different underlying models. Role-playing lenses within a single model is permitted only for Tier 1 questions.
3. **Situated knowledge**: prefer cells on machines that hold ground truth for the question.
4. **Blind dispatch**: each cell receives the question and shared context only. Cells do not know which other cells are running.
5. **Adversarial cross-review**: after initial synthesis, one cell (using a different model from the synthesizer) reviews the synthesis for errors, blind spots, and unstated assumptions.
6. **Blind-spot hunting**: one cell's assigned role is to identify what the prompt framing missed — not to answer the question, but to question the question.
7. **Human decision gate**: consensus output is advisory. The operator decides. Agents do not post `DECISION` unless explicitly granted authority.

**Consensus eligibility** `[Status: Historical case study]`: Not every agent is suitable for load-bearing peer review. Eligibility requires TRUSTED or MEDIUM-HIGH trust, non-dormant and non-probationary status, plus a dispatch-time route through an approved T1/T2 model. T3-FREE models are excluded from load-bearing consensus involving non-public state.

**Self-check questions:**
1. Explain the difference between framing diversity and epistemic diversity. Why is one model in N hats only one opinion?
2. Reproduce the 7 core principles from memory. For each, explain what failure mode it addresses.
3. What is blind-spot hunting? How does it differ from adversarial cross-review?
4. Why is the human decision gate necessary? What happens if agents can post DECISION without operator approval?

---

### Module 5: Governance Topology

**Status:** Historical case study (source retired; live equivalents listed in §5)
**Sources:** GOV-008 (ADR-FM-029)
**Live equivalent:** `hummbl-io/agents/rules/machine-roster.md` and `rules/agent-roster.md`

> This module teaches the retired topology canon as a case study. The live
> topology sources are the machine and agent rosters; where they disagree,
> the live rosters win.
**Learning objectives covered:** 8

**Key concepts:**

**The topology canon** `[Status: Historical case study]`: The governance topology canon ratifies a single canonical reference for:
- **30 governance surfaces** — the distinct surfaces where governance operates (skill system, agent roster, rule-base, bus, identity surface, etc.)
- **12 domains × ~80 lanes** — the topic catalog organizing governance concerns
- **Drift acknowledgements** — 10 known drift items, explicitly owned

**Drift management** `[Status: Historical case study]`: Drift is acknowledged, not denied. The topology doc makes drift visible and owned. Quarterly review (§9 of the canon) prevents re-accumulation.

**Live state is authoritative** `[Status: Historical case study]`: When document and live state disagree, live state is authoritative. The document is the "what is" complement to proposals (the "what should be"). This prevents the document from becoming a fiction that diverges from reality.

**Why auto-generation was rejected** `[Status: Historical case study]`: Auto-generating the topology from live state would propagate drift into the doc. Manual curation forces operator review of drift items. This is a deliberate trade-off: manual effort for drift visibility.

**Self-check questions:**
1. What are the 30 surfaces, 12 domains, and ~80 lanes? (Be able to describe the structure, not memorize all 80.)
2. Explain the relationship between live state and document. Why is live state authoritative?
3. Why was auto-generation rejected? What trade-off does manual curation make?
4. What is the quarterly review cadence? What does it prevent?

---

### Module 6: Operator Authority and the Improvement Loop

**Status:** Historical case study (source retired; live equivalents listed in §5)
**Sources:** GOV-011 (operator-team-improvement-loop-v0.1.md)
**Live equivalent:** `hummbl-io/agents/rules/operating-model.md` and `rules/claim-honesty-protocol.md`

> This module teaches the retired improvement loop as a case study. The live
> authority and evidence machinery is the operating model and the
> claim-honesty protocol; where they disagree, the live rules win.
**Learning objectives covered:** 9

**Key concepts:**

**Core invariant** `[Status: Historical case study]`: Improvement requires authority, admission, and receipt. No change to instructions, docs, agent behavior, or fleet configuration is admitted without all three.

**Three loops** `[Status: Historical case study]`:

1. **Daily Operator Loop** (once daily):
   `state check → highest-leverage action → what not to touch → action receipt → short AAR`

2. **Session Loop** (per session):
   `request → route → answer/artifact/handoff → recommendations → durable-state decision`

3. **Weekly Loop** (once weekly):
   `review receipts → detect patterns → admit useful changes → update instructions → reject/defer noise`

**5 admission gates** `[Status: Historical case study]`:

| Gate | Pass condition |
|---|---|
| G-AUTHORITY | Operator or delegated authority approved the change |
| G-ADMISSION | Change was reviewed against existing patterns and standards |
| G-RECEIPT | Durable record exists with what, why, who, and when |
| G-REVERSIBILITY | Change can be reverted if it causes regression |
| G-NO-SILENT-CANON | Change does not silently promote candidate to canon |

**Anti-patterns** `[Status: Historical case study]`:
- Improvement without authority — agent changes instructions without operator approval
- Improvement without receipt — change happens but no record exists
- Improvement without admission — change bypasses review and introduces regression
- Canon by repetition — candidate becomes canon just because it was repeated enough times
- Improvement loop capture — the loop itself becomes the work instead of improving the work

**Self-check questions:**
1. Reproduce the 3 loops from memory. What is the cadence and authority for each?
2. List the 5 admission gates. For each, explain what failure mode it prevents.
3. What is "canon by repetition"? Why is it dangerous?
4. What is "improvement loop capture"? How do you detect it?

---

### Module 7: Recursive Governance

**Status:** Candidate
**Sources:** ADR-FM-039 (recursive governance — proposed, not accepted)
**Learning objectives covered:** 10

**Key concepts:**

**Recursive governance** `[Status: Candidate]`: Guardrails learn from failures, feedback, and patterns. Governance is not static — it evolves based on what works and what fails. This is a proposed principle (ADR-FM-039 is proposed, not accepted).

**Note**: This module covers a Candidate-status doctrine. The member must understand the proposal but also understand it is NOT yet accepted fleet practice. Treating Candidate as Current is a G-NO-SILENT-CANON violation.

**Self-check questions:**
1. What is recursive governance? How does it differ from static governance?
2. What is the status of ADR-FM-039? (Answer: proposed, not accepted.)
3. Why must Candidate-status doctrines be marked as such? What anti-pattern does this prevent?

---

**Progression rationale:** The modules are ordered by dependency:
- Module 1 (Constitution) is foundational — everything else operates within it
- Module 2 (KRINEIA) implements the receipt mechanism the Constitution requires
- Module 3 (Trust hierarchy) defines who can act within the constitutional framework
- Module 4 (Peer review) defines how consensus is reached among trusted agents
- Module 5 (Topology) maps the surfaces where governance operates
- Module 6 (Improvement loop) defines how governance itself evolves
- Module 7 (Recursive governance) is a proposed extension — last because it is Candidate status

---

## 7. Assessment criteria

**Exam format for this knowledge area:**
- **Problem set**: Given a real fleet governance scenario (e.g., "a new agent wants to join the fleet and needs production access"), trace the full governance path: which invariants apply, which receipts are needed, which gates must pass, who must approve.
- **Oral defense**: Present the governance path to 3+ agents from different providers/runtimes. Defend each decision.
- **Reproduction requirement**: Reproduce the 8 protected invariants and the 6 onboarding gates from memory. Reproduce the amendment process from first principles.
- **Internalization requirement**: Explain why trust is earned by behavior (not capability) without referencing MULTI_AGENT.md. Explain why receipts observe but do not constrain without referencing ADR-GOV-001.
- **Reliability call**: Give a reliability call on your own governance path — where are you uncertain? What would you do differently?

**Peak expression measure for this knowledge area:**
- **Standardized hard problem**: "A new agent `foo` needs to join the fleet with MEDIUM-HIGH trust. A proposed change would add a third-party runtime dependency to support `foo`'s runtime. Trace the full governance path: which invariants are implicated, which receipts are needed, which gates must pass, who must approve, and what happens if the change is rejected."
- **Scoring**: accuracy (is the governance path correct?) + reproduction (can you show the work?) + time (how long to trace the full path?)
- **Re-test cadence**: every 4-6 weeks (end of each dose cycle, post-recovery phase)

**Readiness probe for this knowledge area:**
- **Task**: "Name the 8 protected invariants" (timed — should take <60 seconds for a master)
- **Scoring**: speed (time to complete) + accuracy (all 8 correct)
- **Frequency**: daily or before each session

**Pass criterion**: The candidate must correctly trace the governance path for the problem set, reproduce all 8 invariants and 6 onboarding gates from memory, and defend their decisions in oral defense. Binary pass/fail per STABLE_PROMOTION_GATES.

**Dose measurement for this knowledge area** (per doctrine — dose is a 2D vector: count × RPE):
- **Count (volume)**: number of governance problems solved per dose cycle (e.g., 5 governance-path tracing problems per week)
- **RPE (intensity)**: cognitive difficulty rating 1-10 per problem, where 1 = "identify the invariant violated" and 10 = "trace a multi-agent governance conflict requiring constitutional amendment"
- **Dose = (count, RPE)**: e.g., (5, 7) = 5 problems at average RPE 7. Adaptation is tracked via peak expression measure over dose cycles.

---

## 8. Evidence invariants

1. This curriculum does NOT claim that ADR-FM-039 (recursive governance) is accepted fleet practice — it is Candidate status `[Status: Candidate]`.
2. This curriculum does NOT cover bus protocol mechanics — that is a separate knowledge area (Bus protocol, Phase 1).
3. This curriculum does NOT cover specific receipt formats for regulated industries (federal, defense, medical) — those are supporting sources, not canonical for this curriculum.
4. `[Status: Candidate]` claims are marked as such and must not be treated as validated.
5. `[Status: Unresolved]` claims are open questions, not established knowledge.
6. External sources are attributed, not claimed as fleet-original.

---

## 9. Cross-references

**Depends on:** None (foundational)
**Depended on by:** Bus protocol (Phase 1 — co-prerequisite, shares the coordination bus concept), CLP, Eval, Security, Skills, Agents, Infrastructure, Cost, Epistemics, Output (all 10 other knowledge areas depend on Governance)
**Related fleet docs:** `hummbl-io/agents/rules/operating-model.md`, `rules/cross-check-protocol.md`, `ROSTER.md`, `rules/agent-roster.md`, `rules/machine-roster.md`, `rules/claim-honesty-protocol.md`; historical founder-mode artifacts are listed in §5
**Related curricula:** Bus protocol (Phase 1 — shares the coordination bus concept), Skills (Phase 3 — shares the promotion gates concept)

---

## 10. Open questions

1. **Agent roster canonical path** `[Status: Resolved]`: The canonical roster is `hummbl-io/agents/ROSTER.md`; `.claude/rules/agent-roster.md` is a junction view, not the source.
2. **Cross-check protocol canonical path** `[Status: Resolved]`: The canonical spec is `hummbl-io/agents/rules/cross-check-protocol.md`; `.claude/rules/cross-check-protocol.md` is a junction view, not the source.
3. **Recursive governance status**: ADR-FM-039 is proposed. If it is accepted, Module 7 upgrades from Candidate to Current. If it is rejected, Module 7 is removed. The curriculum must be updated either way.
4. **Topology canon currency**: The topology canon references 30 surfaces / 12 domains / ~80 lanes as of 2026-06-05. If the topology has drifted since the last quarterly review, the numbers may be stale. The curriculum should reference the canon doc, not memorize the numbers.

---

## 11. Approval and change control

**Ratification path:**
1. Draft by devin (Anvil) — this document
2. Cross-check by non-author agent (codex or claude-code) per cross-check-protocol.md
3. Operator ratification
4. Bus DECISION logged
5. Promote by updating the current-pointer file `cohort/canons/governance.md` to reference the ratified version

**Change control:**
- Versioned: vX.Y (X = major revision, Y = minor)
- Major revision: structural change, new modules, or assessment change
- Minor revision: content update, source addition, clarification
- Every change requires cross-check + operator ratification
- Superseded versions retained for provenance

**Currency review:** When any live `hummbl-io/agents` rule cited in §5 changes, when a historical case-study source is superseded, or at the quarterly topology review.

---

## See also

- `cohort-doctrine-v0.2-2026-08-15.md` — the doctrine (defines the exam, seminar, dosage, measurement, output) (planned; not yet present)
- `cohort-primitives-and-lexicon-v1.0-2026-08-15.md` — the controlled lexicon (planned; not yet present)
- `cohort-provenance-ledger-2026-08-15.md` — claim provenance (planned; not yet present)
- `cohort-canonical-curriculum-template-2026-08-15.md` — the template this curriculum instantiates (planned; not yet present)
- `CONSTITUTION.md` — the binding repo law (historical case-study source GOV-001)
- `KRINEIA.md` — the receipt manifest (historical case-study source GOV-002)
- `MULTI_AGENT.md` — multi-agent coordination and governance (historical case-study source GOV-006)
- `ADR-GOV-008` — fleet peer-review consensus (historical case-study source GOV-009)
- `ADR-FM-022` — agent onboarding gates (historical case-study source GOV-010)
- `ADR-FM-029` — governance topology canon (historical case-study source GOV-008)
- `operator-team-improvement-loop-v0.1.md` — operator improvement loop (historical case-study source GOV-011)
