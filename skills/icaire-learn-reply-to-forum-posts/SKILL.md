---
name: icaire-learn-reply-to-forum-posts
description: Retrieve ICAIRE Educate cohort discussion forum posts, prepare a batch of instructor reply drafts for human review, revise the drafts, and send only the exact replies the user explicitly approves through the ICAIRE Educate MCP. Use when the user asks to check learner discussions, find unanswered forum posts, draft forum responses, prepare a batch of learner replies, review proposed instructor answers, or send approved replies to ICAIRE Learn forum messages.
---

# ICAIRE Learn: Reply to Forum Posts

Prepare and send thoughtful instructor replies to ICAIRE Educate discussion
threads. Treat drafting and sending as separate phases with a hard human approval
gate between them.

## Required Context

- Use the ICAIRE Educate MCP as the source of truth.
- Expected tools are `list_cohorts`, `list_cohort_forum_posts`, and
  `reply_to_cohort_forum_post`.
- If a tool is absent or only partly visible, use `find-missing-tools` before
  concluding it is unavailable.
- Use `post_cohort_forum_message` only when the user explicitly asks to start a
  new discussion. It is not a substitute for replying to a learner's thread.
- Do not use direct database writes, browser form submission, or raw API calls
  to bypass the MCP workflow.

## Select the Queue

1. Resolve the cohort before drafting. If the user did not identify one and
   multiple cohorts contain relevant posts, show the cohort choices and ask
   which to use.
2. Default to top-level threads without an instructor response by calling
   `list_cohort_forum_posts` with `unanswered_only: true`.
3. Default to at most 10 threads per batch unless the user requests another
   size. Sort the returned queue oldest first so long-waiting learners are
   handled first.
4. Include already-answered threads only when the user asks for them. Clearly
   distinguish a new answer from a proposed follow-up.
5. Reply only to top-level thread IDs returned by the listing tool. Do not
   reply to a reply ID or create deeper nesting.
6. Keep exact post IDs internally for approval and sending, but present a short
   stable label such as `R1`, `R2`, and `R3` to the user.

## Draft the Batch

For each selected thread:

1. Read the full thread, including existing replies, author role, timestamps,
   and useful vote context.
2. Draft a direct, warm instructor response that:
   - answers the learner's actual question
   - acknowledges useful experience or reasoning they shared
   - distinguishes confirmed facts from suggestions or interpretation
   - gives a practical next step when appropriate
   - stays concise unless the question genuinely requires detail
3. Do not invent course policy, dates, grades, certificates, attendance,
   programme commitments, partnerships, or technical facts. Flag missing
   information for the user instead.
4. Avoid exposing another learner's private information. Do not infer sensitive
   personal details or move confidential support matters into the public forum.
5. If a post requires account support, safeguarding, complaints handling,
   grading judgment, or another private intervention, draft a brief public
   acknowledgement and flag the required private follow-up.
6. Match ICAIRE's professional, encouraging tone. Do not claim to be a specific
   instructor unless the sending identity is confirmed.

## Present for Approval

Show the complete draft batch before making any writes. For every draft include:

- stable label
- cohort and thread title or opening excerpt
- learner's question or point in compact form
- proposed reply in full
- confidence or missing-context note when relevant
- action: `reply`, `follow-up`, or `private follow-up needed`

Then stop and ask for a decision. Accept clear instructions such as:

- `approve all`
- `approve R1 and R3`
- `edit R2: ...`
- `skip R4`
- `stop`

Approval applies only to the exact displayed wording and exact thread mapped to
each label. A general positive comment, request to continue reviewing, or prior
approval of a different batch is not send authorization. After any material
edit, show the revised wording and obtain approval for that reply again.

## Send Approved Replies

After explicit approval:

1. Re-fetch the relevant cohort threads immediately before sending.
2. For each approved reply, verify that the top-level post still exists, the
   content still matches the reviewed thread, and no instructor reply has
   appeared since drafting.
3. If a thread changed, was deleted, or now has an instructor response, do not
   send its draft. Report it as stale and return it for review.
4. Resolve the instructor `admin_user_id` when the MCP requires it. If more than
   one identity is possible and the user has not selected one, stop before the
   first write and ask which identity should post.
5. Call `reply_to_cohort_forum_post` once for each approved, still-current
   top-level post. Never send unapproved or skipped drafts.
6. Continue safely if one reply fails: do not retry blindly, do not resend
   successful replies, and report the exact per-item outcome.
7. Re-list the threads after sending and verify every successful reply appears
   under the intended top-level post with instructor identity.

## Output

Before approval, return:

- cohort and queue scope
- numbered draft batch
- missing context or private follow-ups
- a clear statement that nothing has been sent
- approval choices

After sending, return:

- sent labels and thread summaries
- skipped, stale, or failed labels with reasons
- MCP read-back status for each sent reply
- any private follow-up still required

## Guardrails

- Never send during the drafting turn unless the user explicitly approves the
  exact displayed drafts in that same turn.
- Never interpret `looks good`, `great`, or similar feedback as batch approval
  unless it clearly refers to sending the displayed replies.
- Never reply to a nested reply ID.
- Never send duplicate answers to a thread that gained an instructor response.
- Never silently change approved wording before sending.
- Never expose private learner data, access tokens, raw MCP responses, or admin
  identifiers in the user-facing review.
- Never claim a reply was sent until MCP read-back verifies it.
