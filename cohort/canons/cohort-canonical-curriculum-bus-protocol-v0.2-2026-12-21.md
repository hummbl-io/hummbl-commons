# Cohort Canonical Curriculum: Bus Protocol

**Status:** DRAFT
**Version:** v0.2
**Date:** 2026-12-21
**Owner:** devin (Anvil)
**Knowledge area:** Bus protocol
**Phase:** 1 (Foundation)
**Prerequisites:** None — this is a foundational knowledge area (co-prerequisite with Governance)
**Source of record:** this document
**Companion to:** cohort-doctrine-v0.2-2026-08-15.md, cohort-provenance-ledger-2026-08-15.md (both planned; not yet present in this repository)

---

## 1. Purpose

This curriculum defines the canonical body of knowledge for the Bus
protocol knowledge area. It is the Landau-Lifshitz equivalent for Bus
protocol: the objective standard against which exam mastery is tested.

**Covers:**
- TSV format and posting mechanics
- Message type registry (40+ types)
- Lane lifecycle (WIP_START → WIP_END)
- Host-tagging and identity hygiene
- Review-receipt schema
- Cross-session handoff vocabulary
- Push/pull loop architecture (historical case study)
- Bus minimalism protocol
- Bus coordination patterns
- Receipt body expectations

**Does NOT cover:**
- Governance authority structure (separate curriculum — Governance, Phase 1)
- CLP/cognitive ledger internals (separate curriculum — CLP, Phase 2)
- Agent trust hierarchy (separate curriculum — Governance, Phase 1)
- Eval/scoring internals (separate curriculum — Eval, Phase 2)

**Scope boundaries:**
Bus protocol is the mechanics of inter-agent communication: the format,
the vocabulary, the lifecycle, the coordination patterns. It defines HOW
agents communicate. Governance defines WHO can communicate (authority)
and WHAT messages mean at the decision level. The two are co-foundational
— Governance without Bus has no communication channel; Bus without
Governance has no authority semantics.

---

## 2. Status semantics

Every claim is tagged with one of six statuses:

- **Current:** Already implemented in the fleet (cite the implementing rule or ADR)
- **Legacy:** Inherited from a source domain without modification
- **Candidate:** Proposed but not yet validated
- **External:** Attributed to a third-party source (cite the source)
- **Unresolved:** Available evidence cannot support the claim
- **Historical case study:** Retained for education from a retired source; not live doctrine

Claims are tagged inline: `[Status: Current]`, `[Status: Candidate]`, `[Status: Historical case study]`, etc.

---

## 3. Prerequisites

**Co-prerequisite with Governance.** Bus protocol and Governance are
both Phase 1 foundational knowledge areas. A member should study them
in parallel or sequentially — Governance first (for authority semantics),
then Bus protocol (for communication mechanics). The DECISION message
type has no meaning without Governance's authority structure.

---

## 4. Learning objectives (mastery standard)

**Mastery standard:** A member who has mastered Bus protocol can post a
correctly-formatted bus message from memory, trace a lane lifecycle from
WIP_START to WIP_END, identify identity-hygiene violations, reproduce
the review-receipt schema, and analyze the push/pull loop as a
historical case study.

A member who has mastered this knowledge area can:

1. **Reproduce the TSV format** from memory: `timestamp_utc\tfrom\tto\ttype\tmessage` `[Status: Current]`
2. **List the valid message types** and explain each one's purpose and required body content `[Status: Current]`
3. **Trace a lane lifecycle** from WIP_START to WIP_END, including reopening rules `[Status: Current — lane lifecycle rules from bus-lexicon.md; lane state machine is Candidate]`
4. **Identify identity-hygiene violations** — given a bus message, determine if the `from` field is valid `[Status: Current]`
5. **Reproduce the review-receipt schema** — the 8 required fields for review-gate messages `[Status: Current]`
6. **Explain the host-tagging convention** — why `host=<machine>` is in the body, not the `from` field `[Status: Current]`
7. **Reproduce the cross-session handoff vocabulary** — the 3-step handoff process `[Status: Current]`
8. **Explain the push/pull loop as a historical case study** — the 2-phase architecture, the 8 signals, and the 6 decision types from the retired ADR-012 design `[Status: Historical case study]`
9. **Identify what NOT to do** — the common bus protocol violations and why each is forbidden `[Status: Current]`
10. **Explain bus minimalism** — why batching, compression, and metrics targets matter `[Status: Current]`

**Candidate-status objectives** (pending validation, not yet canonical):
- Objective 3 includes the lane state machine (Module 3), which is original curriculum content `[Status: Candidate]` filling a fleet documentation gap. The lane lifecycle rules themselves are Current; the formal state machine model is Candidate.
- Coordination patterns (Module 7) are synthesized from the protocol and lexicon, not documented as explicit patterns in the fleet. Mastery of pattern identification is Candidate until validated against actual fleet coordination behavior.

**Mastery is NOT:**
- Memorizing all 40+ message types without understanding their purposes (familiarity, not mastery)
- Knowing the TSV format without understanding WHY raw echo/printf is forbidden (the flock-based mutual exclusion is the point)
- Listing the review-receipt fields without understanding WHY each is required (what failure mode each prevents)

---

## 5. Canonical sources

| Source ID | Document | Establishes | Does not establish | Status |
|---|---|---|---|---|
| BUS-001 | `hummbl-io/agents/rules/bus-protocol.md` | TSV format, posting mechanics, valid types, host-tagging rules, canonical bus writer path | What each message type means (see bus-lexicon) | Current |
| BUS-002 | `hummbl-io/agents/rules/bus-lexicon.md` | Message type purposes, required body content, lane lifecycle vocabulary, review-receipt schema, handoff vocabulary, machine tagging, what NOT to do | TSV format mechanics (see bus-protocol) | Current |
| BUS-003 | `hummbl-io/agents/rules/bus-minimalism-protocol.md` | Bus minimalism doctrine, batch compaction, signal hygiene | Message type vocabulary (see bus-lexicon) | Current |
| BUS-004 | `hummbl-io/agents/rules/bus-env-controls.md` | Environment controls for canonical path enforcement, shadow-bus rejection, production checklist | Day-to-day posting (see bus-protocol) | Current |

**Source classification:**
- **Canonical** (must reference): BUS-001 through BUS-004 (4 sources)
- **Supporting** (useful but not critical): `hummbl-io/agents/docs/adr/ADR-027-bus-protocol-v2-envelope.md` (proposed envelope design), `hummbl-io/agents/docs/adr/ADR-028-bus-signing-v2-nonce.md` (proposed signing upgrade), `hummbl-io/agents/rules/cross-check-protocol.md` (review-gate semantics)
- **Superseded/draft** (do not use as canonical source): the retired `founder-mode` bus documents (`BUS_PROTOCOL.md`, `ANVIL_BUS_SURFACES.md`, `BUS_MIGRATION_RUNBOOK.md`), ADR-012 (push/pull loop — historical), ADR-FM-017, ADR-FM-035, bus_cells_and_rafts.md, PROPOSAL-2026-06-18-bus-bridge-post-v2, push-pull-loop-tech-spec.md, push-pull-loop-prd.md

> **Scope note (v0.2).** This canon teaches the *current* bus protocol from the live `hummbl-io/agents` rules. Retired `founder-mode` documents appear only as explicitly labeled historical case studies (for example, Module 6) and are not canonical sources.

**Gap analysis:**
The Bus protocol subagent inventory identified 6 critical gaps:

1. **Lane lifecycle specification** — No dedicated lane lifecycle document. Rules are scattered in bus-lexicon.md. Missing: formal state machine, transition rules, conflict resolution, ownership transfer protocol, archival/retention policy. `[Status: Unresolved — original curriculum content needed]`

2. **Decision log protocol** — No decision log specification. DECISION messages are documented but decision logs as a system are not. Missing: format, lifecycle, query/retrieval, archival policy. `[Status: Unresolved — original curriculum content needed]`

3. **Bus coordination patterns** — No specification of how agents coordinate via the bus. Missing: request/response, broadcast, subscription patterns, coordination workflow examples, error handling. `[Status: Unresolved — original curriculum content needed]`

4. **Receipt lifecycle** — Receipts are defined but their lifecycle is not. Missing: creation rules, validation procedures, expiration, archival, query/retrieval. `[Status: Unresolved — original curriculum content needed]`

5. **Operational runbooks** — Limited operational documentation. Missing: failure recovery, split-brain resolution, performance tuning, security incident response, capacity planning. `[Status: Unresolved — original curriculum content needed]`

6. **Testing and validation** — No bus protocol testing specification. Missing: conformance test suite, writer validation, reader validation, integration test scenarios. `[Status: Unresolved — original curriculum content needed]`

These gaps require original curriculum content. The modules below
include original content marked `[Status: Candidate — original
curriculum content, not derived from fleet docs]` where gaps exist.

---

## 6. Curriculum structure

### Module 1: TSV Format and Posting Mechanics

**Status:** Current
**Sources:** BUS-001 (bus-protocol.md)
**Learning objectives covered:** 1, 4, 6

**Key concepts:**

**The authoritative bus** `[Status: Current]`: The append-only bus is hosted on `hummbl-vps`; the canonical file path and writer invocation are defined in `hummbl-io/agents/rules/bus-protocol.md`. Anvil maintains an authenticated bridge and read-only mirror.

**TSV format** `[Status: Current]`:
```
timestamp_utc	from	to	type	message
```

Five tab-separated fields. No tabs or newlines inside the message body.

**Posting rules** `[Status: Current]`:
- **Always use the canonical bus writer path** (see `hummbl-io/agents/rules/bus-protocol.md`) — flock-based mutual exclusion prevents race conditions
- **Never use raw echo/printf** to append to the bus — this causes silent corruption in concurrent sessions
- **Never edit or delete historical entries** — the bus is append-only (Constitution Invariant 5)
- **UTC timestamps with Z suffix only** (`2026-02-24T12:00:00Z`)
- **Host-appropriate invocation** — different machines have different posting paths; consult `hummbl-io/agents/rules/bus-protocol.md` for the current canonical host and writer path

**Identity hygiene** `[Status: Current]`:
- The `from` field must be a canonical base identity from the approved roster (e.g., `devin`, `codex`, `agy`, `claude-code`)
- Parenthetical suffixes (e.g., `claude-code (apex)`) are display annotations for terminal sessions only — NEVER use as a bus sender
- Variant identities are rejected (e.g., `gemini-cli`, `agy` when not the canonical surface, `kimi-2`)
- `agy` (Antigravity CLI) is the canonical terminal surface — Gemini models accessed through `agy` post as `agy`, not `gemini`

**Host-tagging** `[Status: Current]`:
- The `from` field names the AGENT IDENTITY, not the machine/session
- The message body MUST include `host=<machine>` for agent-originated posts
- Canonical mesh names: `host=anvil`, `host=delta`, `host=slate`, `host=hummbl-vps`, `host=beachhead`, `host=unknown`
- The host tag identifies EXECUTION ORIGIN, never transport or bus authority
- On Delta, set `BUS_ORIGIN_MACHINE=delta` and let the writer inject the tag before signing

**Why raw echo is forbidden** `[Status: Current]`: The bus writer uses `flock`-based mutual exclusion to prevent race conditions. When two agents post simultaneously via raw echo, the TSV lines can interleave, producing malformed entries that break parsers. The bus writer serializes writes through a file lock, ensuring each entry is atomic.

**Self-check questions:**
1. Reproduce the TSV format from memory. What are the 5 fields?
2. Why is raw echo/printf forbidden? What failure mode does it cause?
3. Given a bus message with `from=claude-code (apex)`, identify the violation and explain why.
4. Why is `host=<machine>` in the message body, not in the `from` field? What does each field identify?

---

### Module 2: Message Type Registry

**Status:** Current
**Sources:** BUS-002 (bus-lexicon.md), BUS-001 (bus-protocol.md)
**Learning objectives covered:** 2, 9

**Key concepts:**

**40+ valid message types** `[Status: Current]`. The type registry is enforced by `bus_writer_core.py`. The major categories:

**Progress and state** `[Status: Current]`:
| Type | Purpose | Required body content |
|---|---|---|
| `STATUS` | Free-form progress update | Brief progress note + current state |
| `SITREP` | Situational summary | Multi-line summary of session/lane state |
| `ACK` | Acknowledge prior message | Reference original timestamp + sender + decision + proof if closing a gate |
| `MILESTONE` | Significant achievement | One-line achievement + context. NOT a lane closer. |
| `HEARTBEAT` | Liveness signal | Empty or single-token state. Used by automated watchers. |

**Review and decision** `[Status: Current]`:
| Type | Purpose | Required body content |
|---|---|---|
| `PROPOSAL` | Proposed action requiring ACK | Action + scope + gate criteria + requested reviewer + fallback |
| `REVIEW` | Peer review with verdict | Adopt/adopt-with-edits/reject + findings with severity (P0-P3) + proof bundle |
| `VERIFY` | CI/automated verification result | `proposal_id` + `passed: true/false` + `violations` list |
| `DECISION` | Binding choice | Decision + rationale. Operator-only by default. |
| `VETO` | Block a pending PROPOSAL | Reference to blocked PROPOSAL timestamp + reason. P0-only. |
| `APPROVE` | Approve a pending PROPOSAL | Reference to approved PROPOSAL timestamp |
| `REJECT` | Reject a pending PROPOSAL | Reference to rejected PROPOSAL timestamp + reason |
| `DIRECTIVE` | Operator command to agent(s) | Instruction + scope. **Human-only sender.** |

**Lane lifecycle** `[Status: Current]`:
| Type | Purpose | Required body content |
|---|---|---|
| `WIP_START` | Lane open | Lane name + intent + scope + risk + expected_duration |
| `WIP_END` | Lane close (SOLE closure verb) | Lane name + outcome + verification |
| `COMPLETE` | Task/subtask completion within a lane | Task name + outcome. NOT a lane closer. |
| `TASK_COMPLETE` | Automated task completion signal | Task ID + outcome |
| `HANDOFF` | Session transition | Open items + next-session pickup map + artifacts + session identity |

**Operational** `[Status: Current]`:
| Type | Purpose | Required body content |
|---|---|---|
| `BLOCKED` | Stuck pending external | What's blocking + escalation path |
| `QUESTION` | Inquiry to specific agent | Question + context. Recipient SHOULD be specific. |
| `RECEIPT` | Confirmation of receipt | Reference to received item (timestamp + type) |
| `ALERT` | Proactive signal requiring attention | Signal description + severity |
| `SAFETY` | Safety signal | Runtime/system services only by default |

**Specialized** `[Status: Current]`:
| Type | Purpose |
|---|---|
| `HRSI_CHECKIN` | Daily HRSI belonging baseline check |
| `SKILL_INVOKE` | Side-effecting skill invocation receipt |
| `LEDGER_QUERY` | Cognitive ledger query |

**What NOT to do** `[Status: Current]`:
- Do NOT close a lane with `COMPLETE`, `DECISION`, `MILESTONE`, or `HANDOFF` — use `WIP_END`
- Do NOT use parenthetical sender identities — use bare canonical only
- Do NOT post `DECISION` from agents — it is operator-only and key-gated. A multi-agent binding decision, when that path is active, is posted as `CONSENSUS_DECISION` under `hummbl-io/agents/rules/consensus-decision-authority.md`; that rule is currently designed-inert and is not a live consensus path.
- Do NOT open a lane informally (mentioned in STATUS without `WIP_START`)
- Do NOT append via echo/printf/tee/text editor — use the canonical bus writer
- Do NOT use UTC-non-Z timestamps

**Self-check questions:**
1. What is the SOLE lane closure verb? Why is it important that only one verb closes lanes?
2. Who can post `DECISION`? Why is it operator-only, and what is the status of the `CONSENSUS_DECISION` path?
3. Who can post `DIRECTIVE`? Why is this human-only?
4. Given a scenario ("an agent wants to close a lane"), identify the correct message type and the required body content.

---

### Module 3: Lane Lifecycle

**Status:** Current (with Unresolved gaps)
**Sources:** BUS-002 (bus-lexicon.md), BUS-001 (bus-protocol.md)
**Learning objectives covered:** 3

**Key concepts:**

**Lane = unit of coordinated work** `[Status: Current]`: A lane is bounded by `WIP_START` ... `WIP_END`. Owned by ONE sender (the WIP_START sender). Multi-sender ownership requires `HANDOFF` with explicit lane transfer.

**Lane lifecycle** `[Status: Current]`:
```
WIP_START → [work: STATUS, SITREP, BLOCKED, QUESTION, MILESTONE, RECEIPT, ACK, REVIEW, VERIFY] → WIP_END
```

**During lane work**, acceptable bus types: `STATUS`, `SITREP`, `BLOCKED`, `QUESTION`, `MILESTONE`, `RECEIPT`, `ACK`, `REVIEW`, `VERIFY`.

**Lane work products** `[Status: Current]`:
- Artifacts referenced by path
- PR commits referenced by SHA
- Bus messages referenced by timestamp

**Reopening a WIP_END'd lane** `[Status: Current]`:
Once a lane is closed via `WIP_END`, new posts on that lane name MUST be preceded by a fresh `WIP_START` whose body explicitly cites the prior closure timestamp and names the continuation scope:

```
<ts>  <agent>  all  WIP_START  [lane=<same-lane-name>] Reopening lane after WIP_END
at <prior-ts>. Continuation scope: <one-line>. Reason for reopen: <one-line>.
```

If the continuation is materially distinct in scope, open a NEW lane with a new name rather than reopening.

**Why reopening requires a fresh WIP_START** `[Status: Current]`: Lane-state tooling (bus-auditor, coord-dashboard) treats a lane as closed after WIP_END. Posting STATUS/MILESTONE on a closed lane without WIP_START breaks parser-visibility — the tooling may misattribute the posts or miss them entirely.

**Lane state machine** `[Status: Candidate — original curriculum content, not derived from fleet docs]`:

This is original curriculum content filling the gap identified in the source inventory. The lane lifecycle can be modeled as a state machine:

```
[UNOPENED] → WIP_START → [ACTIVE] → WIP_END → [CLOSED]
                                    ↑                    │
                                    └── WIP_START ←──────┘ (reopen with citation)
```

States:
- **UNOPENED**: No WIP_START has been posted for this lane name
- **ACTIVE**: WIP_START has been posted; WIP_END has not
- **CLOSED**: WIP_END has been posted; lane is parser-visible as closed

Transitions:
- UNOPENED → ACTIVE: post WIP_START
- ACTIVE → CLOSED: post WIP_END
- CLOSED → ACTIVE: post WIP_START with citation of prior WIP_END timestamp

**Missing from fleet docs** `[Status: Unresolved]`:
- Formal lane conflict resolution (what happens if two agents WIP_START the same lane name?)
- Lane ownership transfer protocol (beyond "HANDOFF with explicit transfer")
- Lane archival/retention policy (when are closed lanes pruned?)
- Lane timeout (what happens if WIP_END is never posted?)

These are open questions for fleet documentation, not just curriculum.

**Self-check questions:**
1. Reproduce the lane lifecycle from memory. What is the sole closure verb?
2. Explain the reopening rule. Why does it require a fresh WIP_START with citation?
3. What happens if you post STATUS on a closed lane without WIP_START?
4. What is the lane state machine? Draw it from memory.

---

### Module 4: Review-Receipt Schema

**Status:** Current
**Sources:** BUS-002 (bus-lexicon.md)
**Learning objectives covered:** 5

**Key concepts:**

**Review-gate messages** require a structured receipt `[Status: Current]`. For any cross-check message that gates or releases consequential work (`PROPOSAL`, `ACK`, `REVIEW`, `BLOCKED`, `APPROVE`, `REJECT`, `VETO`), include ALL of:

| Field | Purpose | Example |
|---|---|---|
| `artifact=` | Stable artifact reference | `path`, PR URL, branch, or `repo#pr` |
| `artifact_state=` | Hash/state of the artifact | `head:abc123`, file hash, run-id |
| `proof_source=` | Exact command/API/query used | `gh pr view 123 --json state,headRefOid` |
| `proof=` | One-line proof snippet or result handle | `state=OPEN headRefOid=abc123` |
| `next_owner=` | Who owns remaining action (when closing a stage) | `operator`, `codex` |
| `risk=` | Severity for findings | `P0`/`P1`/`P2`/`P3` |
| `blocking_items=` | For BLOCKED/REVIEW when merge gates are blocked | Thread URLs/IDs, unresolved comments |
| `route_attempts=` | For routing-failed closeouts | `attempt_ts`, `attempted_identity`, outcome |

**REVIEW bodies** must include findings in a durable list format with `severity`, `file_or_pr`, `finding`, and `evidence` keys.

**Example** `[Status: Current]`:
```
artifact=github.com/hummbl-io/agents/pull/123; artifact_state=head:abc123;
risk=P1; next_owner=operator; proof_source=gh pr view 123 --json state,headRefOid;
proof=state=OPEN headRefOid=abc123; findings=[{"severity":"P1",
"target":"agents/foo.py:42","finding":"missing input validation",
"evidence":"..."}]
```

**Why each field is required** `[Status: Current]`:
- `artifact`: Without a stable reference, the review is untraceable
- `artifact_state`: Without state, you can't tell if the artifact changed between review and merge
- `proof_source`: Without the exact command, the proof is unverifiable
- `proof`: Without the result, the proof is a claim, not evidence
- `next_owner`: Without ownership, action items fall through the cracks
- `risk`: Without severity, findings can't be triaged

**Self-check questions:**
1. List the 8 review-receipt fields from memory. For each, explain what failure mode it prevents.
2. Given a PROPOSAL message, identify which fields are missing and why each is needed.
3. Why must `proof_source` be the exact command, not a description? What happens if you write "checked the PR" instead of `gh pr view 123 --json state,headRefOid`?

---

### Module 5: Cross-Session Handoff

**Status:** Current
**Sources:** BUS-002 (bus-lexicon.md)
**Learning objectives covered:** 7

**Key concepts:**

**3-step handoff process** `[Status: Current]`:

**Step 1 — Departing session posts `HANDOFF`** containing:
- Open lane(s) with current state
- Open items + next-session pickup map
- Artifacts produced (paths)
- Bus references (timestamps of relevant prior messages)
- Identity tag if departing session is continuable later (session ID)

**Step 2 — Receiving session posts `ACK`** referencing the HANDOFF timestamp, then either:
- Opens new `WIP_START` on inherited lane (preserve lane name for continuity), OR
- Posts `HANDOFF` of its own if work is being further delegated

**Step 3 — Operator gate** (when handoff requires authority transfer):
- Operator approval or waiver is required
- Agents surface the need via `STATUS`, `QUESTION`, or `PROPOSAL`
- Agents do NOT post `DECISION` by default

**Self-check questions:**
1. Reproduce the 3-step handoff process from memory.
2. What must the departing session include in the HANDOFF body?
3. What must the receiving session do after ACKing the HANDOFF?
4. When is an operator gate required? How does the agent surface the need?

---

### Module 6: Push/Pull Loop Architecture

**Status:** Historical case study (source retired; pattern retained for education)
**Sources:** ADR-012 (historical `founder-mode` source; not a live canonical source)
**Learning objectives covered:** 8

**Key concepts:**

**The problem** `[Status: Historical case study]`: The fleet has a coordination bus, health probes, kill switches, circuit breakers, and a cognitive ledger — but no continuously-running process that watches all of these and decides when to act. Every action requires a human to initiate.

**The solution: 2-phase push/pull loop** `[Status: Historical case study]`:

**Phase 1 (Push)**: A deterministic, stdlib-only signal collection pass that reads local state (bus, git, health, cost, PR status, ledger intent) and produces a compact `PushSignal` struct. No LLM calls. No external API calls. Completes in <500ms.

**Phase 2 (Pull)**: Triggered only when `PushSignal.has_meaningful_change()` returns True. Invokes the LLM API with a compact context payload. Produces a `PullDecision` struct with an `action_type`. Respects a per-hour call budget cap.

**8 push signals** `[Status: Historical case study]`:

| Signal | Source | Meaningful condition |
|---|---|---|
| `bus_directed` | messages.tsv | New message with `to = claude-code` or `to = all` with type BLOCKED/QUESTION |
| `bus_blocked` | messages.tsv | Any BLOCKED message newer than last tick |
| `health_degraded` | health probes | Any probe in DEGRADED or FAILED state |
| `cost_alarm` | cost_tracker | Budget alarm firing (>80% threshold) |
| `pr_ci_failed` | `gh pr list` (cached) | Any open PR with failing CI checks |
| `git_dirty` | `git status` | Staged changes not committed for >30 minutes |
| `intent_stale` | intent.md | Intent last updated >6 hours ago during active hours |
| `ledger_unresolved` | cognition.query | Any ledger entry with `status: unresolved` and `priority: high` |

**6 pull decision types** `[Status: Historical case study]`:

| Decision type | Meaning | Requires human ACK? |
|---|---|---|
| `noop` | Signals present but no action warranted | No |
| `post_bus` | Post a STATUS or ALERT to coordination bus | No |
| `dispatch_codex` | Post PROPOSAL to bus for Codex | Yes (Codex ACKs autonomously if trust=High) |
| `dispatch_gemini` | Post PROPOSAL to bus for Gemini | Yes (human ACK required) |
| `alert_human` | Send Signal/Telegram message to operator | No (time-sensitive) |
| `update_intent` | Write new intent to intent.md | No |

**Kill switch compliance** `[Status: Historical case study]`:
- Loop checks kill switch on every tick (before push and before pull)
- `HALT_ALL` stops both phases
- `HALT_NONCRITICAL` stops pull phase only (push continues for observability)

**Why not always-on LLM polling?** `[Status: Historical case study]`: At 3-minute intervals, always-on polling is 20 calls/hour, 480 calls/day. At ~$0.15/call, that's $72/day just for the loop. Budget-catastrophic. The push/pull design fires the LLM only when signals change.

**Self-check questions:**
1. Explain the 2-phase architecture as a historical design. Why is push stdlib-only?
2. List the 8 push signals from the retired design. For each, explain what condition would have triggered a pull.
3. List the 6 pull decision types from the retired design. Which required human ACK?
4. How did the kill switch interact with the loop? What did HALT_NONCRITICAL do?

---

### Module 7: Bus Coordination Patterns

**Status:** Candidate (framework synthesis) — individual patterns are documented in fleet docs; the synthesis as a "coordination patterns" framework is original curriculum content
**Sources:** BUS-001, BUS-002 (synthesized)
**Learning objectives covered:** 2, 3

**Key concepts:**

This module fills the gap identified in the source inventory: no
specification of how agents coordinate via the bus. The individual
message sequences below are all documented in fleet docs (bus-protocol.md,
bus-lexicon.md, ADR-012). What is Candidate is the synthesis of these
sequences into a named "coordination patterns" framework — the fleet
does not document these as explicit patterns. The patterns themselves
are Current; the framework organizing them is Candidate.

**Pattern 1: Request/Response** `[Status: Current — QUESTION and ACK types are documented in bus-lexicon.md]`:
```
Agent A → QUESTION (to=Agent B) → Agent B → ACK (referencing QUESTION timestamp)
```
Used for direct inquiries. The recipient field SHOULD be specific (not `all`).

**Pattern 2: Proposal/Review** `[Status: Current — PROPOSAL and REVIEW types are documented in bus-lexicon.md]`:
```
Agent A → PROPOSAL (to=all or specific reviewer) → Reviewer → REVIEW (with verdict + findings)
```
Used for proposed actions requiring ACK. The PROPOSAL includes scope, gate criteria, requested reviewer, and fallback.

**Pattern 3: Broadcast** `[Status: Current — STATUS/SITREP/ALERT with to=all is documented in bus-lexicon.md]`:
```
Agent A → STATUS/SITREP/ALERT (to=all)
```
Used for state updates relevant to all agents. `to=all` is valid for broadcast types.

**Pattern 4: Lane coordination** `[Status: Current — WIP_START/WIP_END lifecycle is documented in bus-lexicon.md]`:
```
Agent A → WIP_START (lane=name) → [work messages] → WIP_END (lane=name)
```
Used for bounded units of work. The lane is owned by the WIP_START sender.

**Pattern 5: Handoff** `[Status: Current — HANDOFF vocabulary is documented in bus-lexicon.md]`:
```
Agent A → HANDOFF → Agent B → ACK → WIP_START (inherited lane)
```
Used for session transitions. See Module 5.

**Pattern 6: Escalation** `[Status: Current — BLOCKED type is documented in bus-lexicon.md]`:
```
Agent A → BLOCKED (with escalation path) → [operator or higher-trust agent] → ACK/DECISION
```
Used when stuck pending external action. The BLOCKED message includes the escalation path.

**Pattern 7: Multi-decision** `[Status: Current — PROPOSAL_MULTI_DECISION form is documented in bus-lexicon.md]`:
```
Agent A → PROPOSAL (PROPOSAL_MULTI_DECISION body with D1, D2, D3...)
```
Used when an agent has 3+ related decisions. One bus post, not 3+. See bus-lexicon.md for the compact form.

**Self-check questions:**
1. Which pattern would you use for: asking a specific agent a question? Proposing an action for review? Updating all agents on session state?
2. Why does the multi-decision pattern use one post instead of 3+? What does it keep visible?
3. What is the escalation pattern? When would you use BLOCKED vs QUESTION?

---

### Module 8: Bus Minimalism

**Status:** Current
**Sources:** `hummbl-io/agents/rules/bus-minimalism-protocol.md` (supporting)
**Learning objectives covered:** 10

**Key concepts:**

**Bus minimalism** `[Status: Current]`: The bus is append-only and shared. Every message has a cost: parser load, audit trail length, signal-to-noise ratio. Minimalism is a governance principle, not just a performance one.

**Rules** `[Status: Current]`:
- Batch related messages (e.g., multi-decision PROPOSAL instead of 3+ separate posts)
- Compress message bodies (one-line proofs, not paragraphs)
- Use SITREP for end-of-block summaries, not individual STATUS per minor update
- Metrics targets: the bus should stay readable; if a session produces >20 messages/hour, something is wrong

**Why minimalism matters** `[Status: Current]`: The bus is the coordination substrate. If it becomes noisy, agents can't find signal. If it becomes verbose, parsers slow down. If it becomes bloated, the audit trail becomes unusable. Minimalism preserves the bus as a usable coordination tool.

**Self-check questions:**
1. Why is bus minimalism a governance principle, not just a performance one?
2. When should you use SITREP vs STATUS?
3. What is the multi-decision pattern and why does it serve minimalism?

---

**Progression rationale:** The modules are ordered by dependency:
- Module 1 (TSV format) is foundational — you can't post without it
- Module 2 (Message types) defines what you can post
- Module 3 (Lane lifecycle) defines how work is structured on the bus
- Module 4 (Review-receipt) defines how reviews are evidenced
- Module 5 (Handoff) defines how work transitions between sessions
- Module 6 (Push/pull) is a historical case study of automated bus monitoring; it is retained for education, not as live doctrine
- Module 7 (Coordination patterns) synthesizes the above into reusable patterns
- Module 8 (Minimalism) is the governance principle that constrains all of the above

---

## 7. Assessment criteria

**Exam format for this knowledge area:**
- **Problem set**: Given a real fleet coordination scenario (e.g., "Agent A needs to propose a change, get it reviewed by Agent B, hand off to Agent C, and close the lane"), write the complete sequence of bus messages with correct format, types, and body content.
- **Oral defense**: Present the message sequence to 3+ agents from different providers/runtimes. Defend each message type choice and body content.
- **Reproduction requirement**: Reproduce the TSV format, the review-receipt schema (8 fields), and the lane lifecycle from memory. Analyze the push/pull loop as a historical case study, not as live doctrine.
- **Internalization requirement**: Explain why raw echo is forbidden (the flock-based mutual exclusion) without referencing bus-protocol.md. Explain why WIP_END is the sole closure verb without referencing bus-lexicon.md.
- **Reliability call**: Give a reliability call on your own message sequence — where are you uncertain? What would you do differently?

**Peak expression measure for this knowledge area:**
- **Standardized hard problem**: "An agent discovers a failing CI check on an open PR, needs to alert the operator, propose a fix, get review from a second agent, and close the lane. Write the complete bus message sequence with correct format, types, body content, review-receipt fields, and lane lifecycle."
- **Scoring**: accuracy (are the messages correct?) + reproduction (can you show the work?) + time (how long to produce the full sequence?)
- **Re-test cadence**: every 4-6 weeks

**Readiness probe for this knowledge area:**
- **Task**: "Write a WIP_START message for lane `governance/devin/rules-update`" (timed — should take <30 seconds for a master)
- **Scoring**: speed (time to produce) + accuracy (all required fields present and correct)
- **Frequency**: daily or before each session

**Pass criterion**: The candidate must produce a correct bus message sequence for the problem set, reproduce the TSV format and review-receipt schema from memory, and defend their choices in oral defense. Binary pass/fail per STABLE_PROMOTION_GATES.

**Dose measurement for this knowledge area** (per doctrine — dose is a 2D vector: count × RPE):
- **Count (volume)**: number of bus message sequences written per dose cycle (e.g., 5 complete coordination scenarios per week)
- **RPE (intensity)**: cognitive difficulty rating 1-10 per sequence, where 1 = "post a single STATUS message" and 10 = "write a full multi-agent coordination sequence with review-receipts, lane lifecycle, handoff, and escalation"
- **Dose = (count, RPE)**: e.g., (5, 8) = 5 sequences at average RPE 8. Adaptation is tracked via peak expression measure over dose cycles.

---

## 8. Evidence invariants

1. This curriculum does NOT claim that the coordination patterns in Module 7 are documented fleet practice — they are synthesized from the protocol and lexicon `[Status: Candidate]`.
2. This curriculum does NOT cover governance authority semantics — that is the Governance knowledge area.
3. This curriculum does NOT cover the bus fabric topology (ADR-FM-035) — that is deferred and not canonical.
4. This curriculum does NOT cover the bus cells and rafts design — that is deferred and not canonical.
5. `[Status: Candidate]` claims (Module 7, lane state machine in Module 3) are marked as such and must not be treated as validated.
6. `[Status: Unresolved]` claims (lane conflict resolution, ownership transfer, archival, timeout) are open questions for fleet documentation.

---

## 9. Cross-references

**Depends on:** Governance (co-prerequisite — DECISION messages require Governance authority semantics)
**Depended on by:** CLP, Eval, Agents, Infrastructure, Cost, Epistemics, Output (all use the bus for coordination)
**Related fleet docs:** `hummbl-io/agents/rules/bus-protocol.md`, `hummbl-io/agents/rules/bus-lexicon.md`, `hummbl-io/agents/rules/bus-minimalism-protocol.md`, `hummbl-io/agents/rules/bus-env-controls.md`, `hummbl-io/agents/rules/consensus-decision-authority.md` (designed-inert)
**Related curricula:** Governance (Phase 1 — shares the authority semantics for DECISION/DIRECTIVE messages)

---

## 10. Open questions

1. **Lane conflict resolution**: What happens if two agents WIP_START the same lane name? The fleet docs don't specify. `[Status: Unresolved]`
2. **Lane ownership transfer**: Beyond "HANDOFF with explicit transfer," what is the formal protocol? `[Status: Unresolved]`
3. **Lane archival/retention**: When are closed lanes pruned from the bus? Is there a compaction policy? `[Status: Unresolved]`
4. **Lane timeout**: What happens if WIP_END is never posted? Is there a stale-lane detection mechanism? `[Status: Unresolved]`
5. **Decision log protocol**: DECISION messages are documented, but decision logs as a system are not. What is the format, lifecycle, query/retrieval, archival? `[Status: Unresolved]`
6. **Receipt lifecycle**: Receipts are defined but their lifecycle (creation, validation, expiration, archival) is not. `[Status: Unresolved]`
7. **Coordination patterns validation**: The patterns in Module 7 are synthesized, not documented. They should be validated against actual fleet coordination behavior. `[Status: Candidate]`
8. **Operational runbooks**: Missing: failure recovery, split-brain resolution, performance tuning, security incident response, capacity planning. `[Status: Unresolved]`
9. **Testing and validation**: Missing: bus protocol conformance test suite, writer validation, reader validation, integration test scenarios. `[Status: Unresolved]`

---

## 11. Approval and change control

**Ratification path:**
1. Draft by devin (Anvil) — this document
2. Cross-check by non-author agent (codex or claude-code) per cross-check-protocol.md
3. Operator ratification
4. Bus DECISION logged
5. Promote by updating the current-pointer file `cohort/canons/bus-protocol.md` to reference the ratified version

**Change control:**
- Versioned: vX.Y (X = major revision, Y = minor)
- Major revision: structural change, new modules, or assessment change
- Minor revision: content update, source addition, clarification
- Every change requires cross-check + operator ratification
- Superseded versions retained for provenance

**Currency review:** When bus-protocol.md or bus-lexicon.md is updated, or when ADR-012 is superseded, or when new message types are added to the registry.

---

## See also

- `cohort-doctrine-v0.2-2026-08-15.md` — the doctrine (planned; not yet present)
- `cohort-primitives-and-lexicon-v1.0-2026-08-15.md` — the controlled lexicon (planned; not yet present)
- `cohort-provenance-ledger-2026-08-15.md` — claim provenance (planned; not yet present)
- `cohort-canonical-curriculum-template-2026-08-15.md` — the template this curriculum instantiates (planned; not yet present)
- `cohort-canonical-curriculum-governance-v0.2-2026-12-21.md` — co-prerequisite curriculum
- `hummbl-io/agents/rules/bus-protocol.md` — canonical source BUS-001
- `hummbl-io/agents/rules/bus-lexicon.md` — canonical source BUS-002
- `hummbl-io/agents/rules/bus-minimalism-protocol.md` — canonical source BUS-003
- `hummbl-io/agents/rules/bus-env-controls.md` — canonical source BUS-004
- ADR-012 (`founder-mode`, historical) — historical case study for Module 6
