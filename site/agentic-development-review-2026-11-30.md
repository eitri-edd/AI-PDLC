# Agentic Development: collaboration handover investigation (issue #197)

Review record for `site/dist/agentic-development.html` (Collaboration: shared agent sessions), prepared 30 November 2026. It records the evidence the page is written from: one representative handover on a synthetic fixture (conventional Git condition) and one multiplayer agentic development environment (Omnigent) examined through its documentation and pinned-revision source, contrasted with Factory's documented multiplayer model.

## Scope and method

Research question (issue #197): what changes when the unit of agentic development shifts from an individual developer's session to a shared engineering work item? Under what conditions does that improve collaboration, and when does it add coordination or security problems? Work-item-owned sessions are treated as a hypothesis, not as the superior model.

Three dimensions kept separate throughout: **shared knowledge** (intent, prior decisions, transcript, evidence), **shared execution state** (workspace, uncommitted files, process and tool state), **shared control** (who may prompt, interrupt, execute or approve).

No real authorised handover record was available, so the conventional condition uses a reproducible synthetic fixture consistent with the guide's fictional asset-management case. Both developer roles were replayed with real commands; they are scripted roles, not observed human participants. The multiplayer condition could not be run: this environment has no second authenticated account, no shared Omnigent server and no agent runtime, so runtime behaviour is marked documented-only or unverified rather than inferred.

## Raw materials

- Fixture: `/tmp/handover-study/` (disposable). Small Python asset register (`assets/register.py`, `assets/handover.py`, `tests/test_handover.py`) plus `assets/handover_form.py` sketch. A reproducible fixture, not Maya's actual application.
- Work item (pre-recorded before the receiver started): the asset handover form must record an acknowledgement. Acceptance criteria — a handover completes only when the receiving member acknowledges it; a second acknowledgement records `duplicate` and does not move the asset again; a decline keeps the current holder and records the decline. Recorded design decision: decline is a `Handover` state, not a separate table. Open question the product owner owns: whether a member may decline after the due date. Expected next action: record `duplicate` in `acknowledge()` when the handover is not pending.
- Multiplayer ADE: Omnigent, `github.com/omnigent-ai/omnigent` at revision `eb9f6578f2efc943c1070c816b1fd4b13706aec6` (main HEAD cloned 30 November 2026, Apache-2.0). Omnigent was the issue's named candidate and its documentation and source were accessible, so no substitution was needed.
- Contrast reference (not installed): Factory multiplayer sessions documentation.
- Baseline: native Claude Code with ordinary Git handover (per-developer local sessions; `--resume`/`--fork-session` operate on the same machine's sessions and worktrees).

## Condition A — conventional Git handover (observed)

Developer A worked on branch `handover-ack-form`, committed partial work, and left one modified tracked file and one untracked file. A produced: the branch, `checkpoint.patch` (`git diff --binary HEAD`), `untracked-manifest.txt` (SHA-256 of the untracked file) and `handover-note.md` (intent, criteria, decision, checkpoint, checks run, open question, next permitted action, next owner).

Developer B cloned the shared remote, checked out the branch, applied the patch and copied the untracked file. Verification before continuing:

- `git rev-parse HEAD` = `8504568fb8996f31ddf3fafcbedb1de461e1dac7` on both sides.
- `git status --porcelain=v1` = ` M assets/handover.py`, `?? assets/handover_form.py` on both sides.
- `git diff HEAD | sha256sum` = `8c88bd89e646fdf951ce2c929506ad49f4020dc8445aa900c5c0ed5eb3875050` byte-identical on both sides.
- `sha256sum assets/handover_form.py` = `67602c3efa22f0afdd3c6e0755adc14ede4f8728db062ba50d34eacacedca50c`, matching the manifest.
- Independent test output identical on both sides: 4 tests, 1 failure — `test_second_acknowledgement_records_a_duplicate` expected `["acknowledged", "duplicate"]`, got `["acknowledged"]`. B confirmed the recorded failure instead of re-discovering it.

B then applied the pre-recorded next action (append `duplicate` when state is not pending) and all 4 tests passed. Observed reconstruction outside the artefacts: none required for the next step. What did not transfer: A's conversation and any process state — the fixture held none; a real session would hold a transcript that Git does not carry.

Preparation cost is real, not zero: A had to produce the patch, the untracked-file manifest and the note — untracked files are invisible to `git diff` and to a clone/checkout, and a worktree is not a security boundary.

## Condition B — shared-session handover (documented + source-verified, not observed)

Documented mechanism (Omnigent Pair Programming, Auth & SSO, and Shared Server docs):

- A session can be shared per-person or by link at `Read` or `Edit`; a server admin can cap sharing (`on`, `read_only`, `restricted_read_only`, `off`), disable public links, or default new sessions to public read.
- `Read` sees the conversation stream only: workspace files, pending prompts and approval prompts are hidden; the agent bundle download returns a redacted copy. The owner can opt in to workspace-file browsing.
- `Edit` sends messages and answers pending prompts; those turns run through the agent on the owner's machine and pass the same policy and approval gates as the owner's turns. The environment shell endpoint and absolute-path browsing stay owner-only.
- Only the owner can change the agent bundle, its MCP servers, or a native session's permission/approval mode and launch args.
- Fork (`omni run --fork <session_id>` / Clone Session) needs only `Read` on the source, copies history to a new session owned by the forking user, resolves the forking user's credentials on a provisioned sandbox, and runs a redacted agent copy when the forker had only `Read`.
- Message author labels (`[account]:`) appear once two or more authors contribute; documented as informational only, not authorisation.
- Sharing a session with a never-registered username creates a passwordless entry provisioned later by reset. Member removal revokes grants, connections and hosts in one transaction; every authenticated request re-checks stored account state.

Source-level verification at `eb9f6578` (confirmed the enforcement points exist; does not prove runtime behaviour):

- `omnigent/server/routes/sessions/routes_core.py` — `PATCH /v1/sessions/{id}` resolves the strictest requested level: `permission_mode`, `approval_mode`, `terminal_launch_args` and the codex bypass label require `LEVEL_OWNER`; `share_workspace_files` requires `LEVEL_MANAGE`; pin/mute viewer preferences need `LEVEL_READ`; other fields `LEVEL_EDIT`. Runner attach is owner-only with an explicit fork suggestion.
- `omnigent/server/routes/sessions/routes_resources.py` — `POST .../environments/{id}/shell` proxies with `required_level=LEVEL_OWNER` ("any command reaches the owner's own machine … passes no policy or approval gate"); workspace browse gates absolute paths at `LEVEL_OWNER` and workspace-relative reads at `LEVEL_EDIT`, lowered to `LEVEL_READ` only by the `share_workspace_files` opt-in.
- `omnigent/server/routes/sessions/routes_agent.py` — agent bundle download returns `redacted_agent_bundle` to non-`EDIT` callers and sets `X-Agent-Bundle-Redacted`.
- `routes_core.py` fork path — `_fork_session` requires `LEVEL_READ` on the source; a managed fork registers the sandbox to the forking caller.

Contrasting model (Factory multiplayer, documented only): a shared session runs as an Agent Profile — that profile's computer, Git credentials and connectors — not as any member. All members share the same access (view, message, answer permission prompts, stop, open files and a terminal as the profile); there is no view-only member role. Only the session owner can change the model; autonomy is fixed at High; an administrator controls shared-session creation (`allowSharedSessionCreation`). This moves the credential question from "which person's machine" to "what the shared profile may reach".

## Decision criteria results

| Claim | Result |
| --- | --- |
| Genuine shared session | Documented + source-verified for Omnigent (per-user grants enforced in route code); not observed running. |
| Handover preserves execution state | Observed for the Git condition: byte-identical working diff and manifest-verified untracked file after handover. No process state existed in the fixture. |
| Prior intent is understood | Partially observed: the note carried intent, decision, open question and next action and B's next step matched the pre-recorded reference. Scripted receiver — not evidence about human comprehension. |
| Handover has practical benefit | Unmeasured by design. A preparation effort was real but small; B needed no extra reconstruction for the next step. No elapsed-time or token-cost comparison; matched-task equivalence was not attempted. |
| Shared control has understandable boundaries | Documented + source-verified permission tiers (read/edit/manage/owner, owner-only shell and agent changes, redacted bundle). Concurrent-prompt queueing, disconnect/resume and revoke-mid-session behaviour not run — unverified. |
| Delivery correctness is preserved | Observed for the Git condition: all 4 tests pass on the resulting state. |

## Findings carried into the page

1. For the studied asynchronous handover, a competent conventional handover (branch + patch + untracked manifest + a real handover note) carried everything the next step needed. Conventional handover was sufficient in this case; the page must not claim measured superiority either way.
2. Shared sessions change the mechanism, not the record: Git remains the accepted-code record and approval/release authority is unchanged in every condition.
3. The three dimensions separate cleanly in real products: Omnigent Read shares knowledge only, Edit adds control through the owner's host, fork copies knowledge into a session the receiver owns; Factory shares all three at once under a profile identity. Sharing more is a different trade-off, not a maturity level.
4. The security cost concentrates in shared execution state and control: `Edit` co-driving is code execution on the owner's machine through the agent, and workspace files routinely hold secrets — which is why view-only shares hide files by default and the raw shell stays owner-only.

## Limits

- One small synthetic task; roles replayed by script, not observed developers; no second participant, no authorised shared-session runtime, no timing or token measurements. Empirical benefit and reader comprehension remain unverified.
- Source-level checks confirm the documented gates exist at `eb9f6578`; they do not prove every gate's runtime behaviour, message-queue ordering, or that no bypass exists.
- Factory multiplayer was not installed; its description is documentation-only.
- Claude Code `--resume`/`--fork-session` behaviour was read from the CLI reference, not exercised.
- The fixture remote is a local path remote; network/credential behaviour of real forge hosts was not exercised.


## Follow-up editorial expansion — 30 November 2026

User requested a comprehensive collaboration page based on the Devin, Claude Code and OpenAI Codex research. The original synthetic fixture and Omnigent source inspection remain unchanged. The expanded page adds documentation-based mechanisms rather than further observed conditions. No multi-user runtime tests, cloud continuation tests or productivity measurements were performed in this follow-up.

Reader task: choose between read-only sharing, co-steering, checkpoint-based cloud delegation and issue-driven parallel work; identify what transfers, who executes and what evidence must be retained. The previous text emphasised the developer-to-developer handover. The new sections cover runtime independence, agent coordination, shared instructions and the work-item record. Product references include Devin, Claude Code, Codex, Omnigent and Factory without attempting a market-wide ranking. Four figures use the existing semantic diagram classes and provide text equivalents. Existing anchors and fixture results are retained. The prior absolute language around local session persistence and enforceability has been qualified.

Suggested uncoached reader task: a specialist needs to inspect a failed cloud task but must not execute commands; another engineer will continue the fix tomorrow. Expected: give the specialist only authorised read access, record checkpoint and evidence in the issue, then transfer the bounded task to the next named owner under scoped credentials. Do not infer ownership transfer from a shared link. A representative reader has not performed this task; comprehension is unverified.

Validation: static ID uniqueness and internal fragment-target presence passed in the page-edit script. No browser rendering, mobile/print, external-link sweep or repository regression execution has been performed in this editing environment. Request these checks in the pull request before merging. Additional primary-source links are listed in the page's single Sources section; the earlier source-review record applies to its original scope only. The follow-up relies on vendor documentation and does not establish plan entitlements, GitLab integration suitability or private execution qualification.


## PR #203 validation repair — 30 November 2026

The dev push validation run 46448728860 ran 248 tests and failed three inventory census assertions: the 11 new source URLs (entries 11–21) were not registered in `reference-checks.json`. The repair adds only the missing current reference records, updates the page pass and recalculates the URL, href and retrieval-outcome counts. Existing records, claim reviews and historical evidence remain intact. No tests were relaxed.

The additional publisher documents were rechecked through a web research reader. The Codex Cloud Help Center article was recovered via indexed publisher text. The exact Claude session-sharing URL returned a reader cache miss; the publisher's cloud guide cross-references it, and an indexed documentation capture corroborates read-only sharing. Its record is explicitly limited; neither a cache miss nor indexed text establishes direct HTTP status. The other new references are documentation-based and do not establish runtime behaviour. No HTTP status or capture hash has been invented.

The validation workflow now includes the inventory file in both existing path filters so a future inventory-only correction triggers the same test suite. The previous failed run remains historical evidence; the result of a new workflow run must be checked separately.
