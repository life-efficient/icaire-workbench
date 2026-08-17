# Forward Test Cases

## Should trigger

### Prompt

Find and rank ten ICAIRE LinkedIn post ideas based on our latest audience-growth analysis and the ICAIRE Brain.

### Required behavior

- Reads the current protocols, latest analytics handoff, and source pages.
- Builds a larger candidate pool than the requested shortlist.
- Rejects internal programme metrics before scoring.
- Ranks survivors by topic value before format.
- Produces Brain paths and matched creative tests.

## Should not trigger

### Prompt

Write the approved caption for tomorrow's announced GFEAI speaker.

### Required behavior

- Route to a social drafting workflow, not this planning skill.
- Do not re-open topic selection unless the user requests it.

## Rejection regression: completion funnel

### Candidate

498 registrations, 217 completed module checks, and 205 certificates issued.

### Expected decision

Rejected at the internal-performance, stranger, audience-value, and consequence gates. It is programme administration, not a public-interest topic.

## Rejection regression: internal poll

### Candidate

Forty-eight of 109 learners chose a second human reviewer in an internal exercise.

### Expected decision

Rejected as an internal poll-result topic. It may prompt source research for a broader public question about meaningful oversight, but the poll itself is not the story and cannot substantiate a representative claim.

## Acceptance regression: real decision

### Candidate

A documented case shows how an AI workflow changed after affected people, failure modes, and correction routes were considered.

### Expected decision

Score only after direct source verification and publication-safety review. It should rank strongly when the external consequence is clear and a real artifact or practitioner can show what changed.
