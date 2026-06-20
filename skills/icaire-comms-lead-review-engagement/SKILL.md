---
name: icaire-comms-lead-review-engagement
description: Review ICAIRE content and social performance with emphasis on engagement, learning, and next experiments. Use when the user asks for a performance readout, what worked, what underperformed, likely causes, recommendations, or experiment ideas.
---

# ICAIRE Comms Lead: Review Engagement

Review content or social performance and turn the results into practical
communications learning and next experiments.

## Contract

- Start from the channel, campaign, time period, content set, metrics, and
  decision the review should support.
- Use provided analytics exports, screenshots, links, platform data, or manual
  metric summaries as the source of truth.
- Use BigBrain or the ICAIRE MCP connector for campaign context, initiatives,
  events, audiences, partner sensitivities, and prior communications when the
  user has not supplied enough context.
- Separate observed performance from interpretation and recommendations.
- Recommend realistic experiments tied to what the evidence suggests.
- When recommending visual experiments or creative changes, keep ICAIRE's
  primary brand color `#4A9549` as the main accent unless the reviewed campaign
  used a different approved design system.

## Workflow

1. Define the review scope.
   - Identify channels, content items, time period, target audience, objective,
     and available metrics.
   - If metrics are incomplete, state what can and cannot be concluded.
2. Gather performance data.
   - Read provided exports, tables, screenshots, links, or pasted metrics.
   - Query BigBrain or ICAIRE MCP for context about related events,
     announcements, partners, and campaign goals when needed.
3. Normalize the readout.
   - Compare performance by channel, format, topic, timing, audience, and call
     to action when the data supports it.
   - Avoid cross-channel comparisons that the metrics do not justify.
4. Interpret results.
   - Identify what worked, what underperformed, likely causes, audience signals,
     and content or distribution constraints.
   - Mark uncertainty and alternative explanations.
5. Recommend next actions.
   - Suggest message, format, timing, targeting, visual, and call-to-action
     experiments.
   - Prioritize actions that ICAIRE can actually run and measure.

## Output

Default to this structure unless the user requested another format:

- `Scope`: channels, time period, content set, and objective.
- `Performance Readout`: key metrics and observed patterns.
- `What Worked`: evidence-backed strengths.
- `What Underperformed`: weak points and likely reasons.
- `Recommendations`: practical changes for upcoming content.
- `Experiment Ideas`: test, hypothesis, channel, metric, and next step.
- `Data Limits`: missing metrics, caveats, and assumptions.

## Guardrails

- Do not invent metrics, benchmarks, audience behavior, or platform results.
- Do not treat correlation as proof of cause.
- Do not compare channels with incompatible metrics without explaining the
  limitation.
- Do not recommend broad strategy changes from a tiny or incomplete data set
  without caveats.
- Do not claim a post failed or succeeded without tying the claim to the stated
  objective.
