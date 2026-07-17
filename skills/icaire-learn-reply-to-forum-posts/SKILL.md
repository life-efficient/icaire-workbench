---
name: icaire-learn-reply-to-forum-posts
description: Use when checking ICAIRE Learn discussions to retrieve learner threads, draft a batch of instructor replies for approval, revise them, and send only the exact approved replies through the ICAIRE Educate MCP.
---

# ICAIRE Learn: Reply to Forum Posts

Prepare and send thoughtful instructor replies to ICAIRE Educate learner threads with a hard human approval gate before sending.

## Contract Checklist

- Use the OAuth-connected ICAIRE Educate MCP as the source of truth so the signed-in instructor identity determines the author.
- Default to unanswered top-level learner threads, oldest first, with at most 10 threads per batch.
- Exclude top-level posts authored by an instructor, administrator, or the active sending identity from the default reply queue.
- Keep a learner thread in the queue when peers have replied but no instructor or administrator has replied.
- Read the full selected thread before drafting.
- Draft genuinely varied responses rather than copying repeated wording verbatim across learners.
- When explaining where to find something, include a Markdown link to the relevant course section.
- Show every exact draft and its stable label before making any write.
- Send only the exact replies and thread mappings the user explicitly approves.
- Re-fetch and verify each thread immediately before sending, then verify every successful reply by MCP read-back.

## Workflow

1. Resolve the cohort and MCP tools:
   - Use `list_cohorts`, `list_cohort_forum_posts`, and `reply_to_cohort_forum_post`.
   - If an expected tool is absent or only partly visible, use `find-missing-tools` before concluding it is unavailable.
   - If the user did not identify a cohort and multiple cohorts contain relevant posts, show the cohort choices and ask which to use.
   - Use `post_cohort_forum_message` only when the user explicitly asks to start a new discussion; it is not a substitute for replying to a learner thread.
   - Do not bypass the MCP with direct database writes, browser form submission, or raw API calls.
   - Anti-patterns: guessing the cohort, declaring a lazy-loaded tool unavailable, bypassing MCP identity resolution, treating a new admin post as a reply
2. Select the unanswered learner queue:
   - Start with `list_cohort_forum_posts` using `unanswered_only: true`, then use the most selective supported filters so the server returns only top-level posts not authored by instructors, administrators, or the active sending identity.
   - If the MCP cannot apply that author filter, remove those staff-authored top-level posts locally before drafting or fetching more detail.
   - Treat staff-authored top-level posts as prompts to monitor, not learner messages needing instructor replies; include them only when the user explicitly asks to review staff prompts, engagement, moderation, or replies to those prompts.
   - Determine staff authorship from explicit author role and the OAuth-resolved active identity when available. Do not infer it from writing style or a guessed name.
   - Preserve learner-authored threads when learner peers have replied. A thread is answered for this workflow only after an instructor or administrator response, not merely because any reply exists.
   - Default to at most 10 learner threads and sort oldest first. Include already instructor-answered threads only when the user asks, clearly marking a proposed follow-up.
   - Reply only to top-level thread IDs returned by the listing tool. Keep exact IDs internally and give the user stable labels such as `R1`, `R2`, and `R3`.
   - Anti-patterns: queueing our own admin prompt, treating any peer reply as an instructor answer, filtering by guessed identity, loading full staff threads that will be discarded, replying to a nested reply ID
3. Draft the batch:
   - Read the full selected learner thread, including existing replies, author role, timestamps, and useful vote context.
   - Draft a direct, warm instructor response that answers the learner's actual question, acknowledges useful experience or reasoning, distinguishes facts from interpretation, and gives a practical next step when appropriate.
   - Keep replies concise unless the question genuinely requires detail.
   - Vary openings, sentence structure, acknowledgements, and closings when several learners ask similar questions; do not paste one answer verbatim.
   - When a learner asks where to find course material, a quiz, or another resource, use a descriptive Markdown link such as `[section name](https://...)` to the relevant course section.
   - Do not invent course policy, dates, grades, certificates, attendance, programme commitments, partnerships, or technical facts; flag missing information instead.
   - Protect private learner information. For account support, safeguarding, complaints, grading judgment, or another private intervention, draft a brief public acknowledgement and flag the private follow-up.
   - Match ICAIRE's professional, encouraging tone. Do not claim to be a specific instructor unless the sending identity is confirmed.
   - Anti-patterns: answering without the full thread, templated duplicate replies, bare URLs when a descriptive course link is available, inventing programme facts, exposing private information, overlong generic replies, impersonating an unconfirmed instructor
4. Present the complete batch for approval:
   - For every draft show the stable label, cohort, thread title or opening excerpt, compact learner question or point, full proposed reply, confidence or missing-context note when relevant, and action (`reply`, `follow-up`, or `private follow-up needed`).
   - State clearly that nothing has been sent and stop for a decision such as `approve all`, `approve R1 and R3`, `edit R2: ...`, `skip R4`, or `stop`.
   - Approval applies only to the displayed wording and exact thread mapped to each label.
   - A general positive comment, request to continue reviewing, or approval of a different batch is not send authorization.
   - After any material edit, show the revised wording and obtain approval again for that reply.
   - Anti-patterns: sending while drafting, hiding full wording, treating praise as approval, carrying approval to edited wording or another batch
5. Send only approved replies:
   - Re-fetch each relevant thread immediately before sending and verify the top-level post still exists, its content still matches the reviewed thread, and no instructor or administrator reply appeared since drafting.
   - If a thread changed, was deleted, or gained an instructor response, do not send; report it as stale and return it for review.
   - Rely on OAuth identity resolution. If the MCP cannot unambiguously resolve the signed-in instructor, stop before the first write; never choose, substitute, or expose a raw admin identifier.
   - Call `reply_to_cohort_forum_post` once for each approved, still-current top-level post. Never send an unapproved, skipped, or staff-authored prompt reply by default.
   - If one reply fails, continue safely without blind retries or resending successful replies.
   - Anti-patterns: sending stale drafts, changing approved wording, blind retries, duplicate replies, writing under an ambiguous identity
6. Verify and report:
   - Re-list the threads and confirm every successful reply appears under the intended top-level post with instructor identity.
   - Report sent labels and thread summaries; skipped, stale, or failed labels with reasons; MCP read-back status; and any private follow-up still required.
   - If only staff-authored prompts remain after filtering, report that no learner messages currently need an instructor reply; optionally note staff prompts separately only when useful.
   - Anti-patterns: claiming success before read-back, reporting staff prompts as unanswered learner messages, exposing raw MCP responses, access tokens, admin IDs, or private learner data

## Anti-Patterns

- Queueing an instructor's or administrator's own discussion prompt as a learner message needing a reply.
- Removing a learner thread solely because another learner replied.
- Expanding the default queue to monitoring, moderation, or engagement analysis without the user's request.
- Sending before explicit approval of the exact wording and mapped thread.
- Replying to nested replies, duplicating an instructor answer, or bypassing MCP identity resolution.
- Reusing identical prose across learners or omitting a relevant descriptive course link.
- Claiming a reply was sent before MCP read-back verifies it.

## Output

Before approval, return the cohort and learner-only queue scope, numbered draft batch, missing context or private follow-ups, a clear statement that nothing has been sent, and approval choices.

After sending, return sent labels and thread summaries, skipped or failed labels with reasons, MCP read-back status for each sent reply, and any private follow-up still required.
