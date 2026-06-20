---
name: icaire-policy-lead-draft-policy-brief
description: Draft policy-facing ICAIRE material for UNESCO, SDAIA, ministries, and partners. Use when the user asks for a policy brief, problem framing, policy context, recommendation, implications, or stakeholder-sensitive wording.
---

# ICAIRE Policy Lead: Draft Policy Brief

Create concise policy-facing material that frames a problem, explains the
context, and presents recommendations in language suitable for ICAIRE's
institutional stakeholders.

## Contract

- Identify the policy audience, decision context, and sensitivity level.
- Use BigBrain or the ICAIRE MCP connector for ICAIRE priorities, relationships,
  meetings, initiatives, and prior policy context.
- Use current primary or official sources for laws, regulations, strategies,
  institutional mandates, and public policy claims.
- Make recommendations actionable, bounded, and traceable to the problem
  framing.
- Use diplomatic, institutionally appropriate wording for UNESCO, SDAIA,
  ministries, regulators, and partners.
- Clearly label assumptions, constraints, and points that need stakeholder,
  legal, or subject-matter review.

## Workflow

1. Define the policy task.
   - Identify the audience, issue, geography, institution, policy instrument,
     deadline, and intended use.
   - If the user only gives a topic, propose a practical brief frame and proceed.
2. Gather internal context.
   - Search BigBrain or ICAIRE MCP for related initiatives, prior meetings,
     stakeholders, sensitivities, commitments, and open questions.
   - Avoid exposing internal-only details in an external-facing draft unless the
     user has asked for an internal version.
3. Gather policy evidence.
   - Use user-provided material first.
   - For current policy claims, check primary sources such as official strategy
     documents, laws, regulator publications, ministry pages, UNESCO material,
     or institutional reports.
4. Frame the problem.
   - Define the policy problem, affected stakeholders, why action is needed now,
     and why ICAIRE is relevant.
   - Avoid overstating certainty or impact when evidence is limited.
5. Draft recommendations.
   - Provide a small number of clear recommendations.
   - For each recommendation, explain rationale, expected effect, implementation
     considerations, risks, and dependencies.
6. Tune the wording.
   - Adjust for the target audience: internal leadership, UNESCO-facing,
     SDAIA-facing, ministry-facing, partner-facing, or public.
   - Flag terms that may need legal, diplomatic, or communications review.

## Output

Default to this structure unless the user requested another format:

- `Purpose`: why the brief exists and who it is for.
- `Problem Framing`: concise statement of the policy issue.
- `Policy Context`: relevant strategies, institutions, rules, programs, or
  stakeholder positions.
- `Recommendation`: one to three recommended actions with rationale.
- `Implications`: operational, research, stakeholder, legal, or reputational
  implications.
- `Sensitive Wording`: suggested phrasing for delicate points.
- `Review Needs`: facts, sources, and approvals still required.
- `Sources`: public sources, user-provided files, or internal context used.

## Guardrails

- Do not provide legal advice or claim legal certainty.
- Do not invent government, UNESCO, SDAIA, or ministry positions.
- Do not include confidential internal context in public-facing wording unless
  explicitly requested.
- Do not make recommendations that are disconnected from the stated policy
  problem.
- Do not use generic policy language when the request needs stakeholder-specific
  positioning.
- Do not hardcode ICAIRE facts into the skill; retrieve current context when the
  skill is used.
