# Agentic Development: editorial standard and coverage

Editorial comparison: 12 December 2026. This proposal is for the four Agentic
Development pages, not a replacement for policies governing access or release.

## What the guides do well

| Guide | Useful teaching pattern | What we chose not to copy |
| --- | --- | --- |
| [Anthropic, Building effective agents](https://www.anthropic.com/research/building-effective-agents) | Starts with a decision: use a fixed workflow when its steps are known, and give the model discretion only when the work needs it. Explains the mechanism before the named patterns. | Its topic is building agent systems, not deciding when to accept or release a software change. Product names in the older article are not a current comparison. |
| [GitHub, Optimizing your AI usage](https://docs.github.com/en/copilot/tutorials/optimize-ai-usage) and [Copilot CLI best practices](https://docs.github.com/en/copilot/how-tos/copilot-cli/cli-best-practices) | Organises instructions around jobs a developer can do: investigate, plan, implement, cap a run. The reader can act instead of memorising vocabulary. | Commands, model selection and suggested session boundaries depend on the tool and task. They are optional reference material here, not a team standard. |
| [Anthropic, Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents) | Shows why a resumable checkpoint matters, and how a Git revision and short progress record can carry work across sessions. | One experimental setup cannot prove that any vendor transfers a live session, preserves every artefact, or uses the correct identity in another team's environment. |
| [Anthropic, Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) | Separates the trace of what happened from the outcome in the environment. Discusses what code, model and human graders can actually check. | No universal pass threshold or claim that one grader is sufficient. Evaluate the change on independently assessed outcomes in the intended workflow. |
| [DORA's AI Capabilities Model](https://cloud.google.com/blog/products/ai-machine-learning/introducing-doras-inaugural-ai-capabilities-model) | Moves the focus from one person's AI skill to the things teams can improve: version control, small batches, usable internal information and the platform that supports the work. | Survey findings do not establish an autonomy threshold for a team or authorise its releases. |

Sources shape the proposed teaching pattern. The four pages give a
vendor-neutral approach for this handbook, not a claim that the cited authors
endorse this standard or that Forge was tested.

## Standard for each page

1. **Decision.** The opening answers who should use the page and what they can
   decide. Put the simplest viable option first.
2. **Practice.** Explain what actually happens, by whom, and at which boundary.
   Define terms where they affect a decision. Use the design that best fits
   the decision: comparison cards, a field list, a short flow or a checklist.
3. **Artefact.** Name the record the reader can use in their own work and its
   minimum fields. Do not confuse the agent's explanation with the result.
4. **Proof and stop.** Say what independent evidence is sufficient, what is
   still unproven, and when to narrow scope, escalate or roll back. Examples
   and claims must never substitute for permission.
5. **Depth on demand.** Keep the first reading path free of release histories
   and long reference lists. Keep technical diagrams and dated vendor
   comparisons one level deeper with stable anchors. Date a changing claim,
   state what the vendor documents, and specify a local check if adoption
   depends on it.

Avoid a fixed word quota, a mandatory diagram on every page, and a single case
study threaded through the section. The aim is a quick, accurate decision for
an experienced developer, not identical page structures.

## Coverage and reader checks

| Page | Reader's decision | What a useful answer includes |
| --- | --- | --- |
| Agentic Development | Script, assistant or agent; how to commission and close a run | Expected behaviour, context, enforceable permissions, stop conditions and the evidence returned; acceptance separate from release. |
| AI Maturity | When to supervise directly, inspect evidence, or handle exceptions | Task impact, independent detection and recovery; compare actual misses and interventions before raising the limit. |
| Collaboration | Whether to share a work record, selected context or live control | Exact checkpoint, unknowns and next owner; teammate can resume independently under their own identity. |
| Knowledge Factory | Whether a lesson stays local or becomes a shared change | Test transfer against a fair baseline; publish with ownership and version only if fresh tasks support the change. |

A useful cold read asks a developer to make these four decisions without
being told which section to open first. Score the choice, the evidence named,
and the appropriate stop condition. A passing HTML test shows that the route
works; it does not show that people understood the guidance.
