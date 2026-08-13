# ICAIRE Post-Level Snapshot Schema

Use a normalized workbook and file model so stable content is not duplicated and changing metrics remain append-only. Preserve raw display values when a platform also exposes a normalized numeric count.

## Posts

One stable record per post:

- `post_key`: `platform:post_id`
- `platform`: `linkedin` or `x`
- `post_id`: platform-stable identifier when available
- `canonical_url`
- `account_id_or_handle`
- `publication_timestamp`
- `timestamp_precision`: exact, date_only, relative, inferred, or unknown
- `profile_order`
- `is_pinned`
- `post_text`
- `campaign_or_series_id`
- `companion_or_thread_id`
- `organic_or_paid`: only when confirmed
- `first_seen_run_id`
- `provenance`
- `completeness_flags`

If `post_id` is unavailable, create the post key from a stable canonical URL hash and document the fallback.

## Metric Snapshots

One append-only record per post observation:

- `snapshot_key`: `post_key:extraction_timestamp`
- `post_key`
- `collection_run_id`
- `extraction_timestamp`
- `post_age_at_extraction`
- `followers_at_publication_or_nearest_snapshot`
- `metric_definition_version`
- `authentication_state`: authenticated, signed_out, or unknown
- `coverage_state`: complete, partial, or blocked
- `extraction_method`: export, API, authenticated browser, or public browser
- `source_artifact`
- `raw_record_hash`
- `limitation_notes`

LinkedIn native metric columns include `reactions`, `comments`, and `reposts`. X native metric columns include `replies`, `reposts`, `likes`, `bookmarks`, `views_exact`, and `views_rendered`. Optional authenticated columns include `impressions`, `reach`, `saves`, `clicks`, `ctr`, `video_completions`, `attributable_follows`, `profile_visits`, `negative_feedback`, and `cta_conversions`.

For every metric, keep `metric_value` separate from `metric_visibility_or_status`. Unavailable metrics remain null. A missing or hidden counter is not zero. Do not derive rates during collection.

## Assets

One record per captured or referenced media asset:

- `asset_key`
- `post_key`
- `asset_path`
- `asset_index`
- `asset_type`
- `asset_count`
- `is_poster_or_thumbnail`
- `source_quality`
- `provenance`
- `completeness_flags`

## Coding

Versioned derived classifications, separate from platform facts:

- `coding_key`
- `post_key`
- `coding_version`
- `topic`
- `language`
- `format`
- `visual_presence`
- `visual_type`
- `riyadh_weekday`
- `riyadh_posting_time`
- `cta`
- `copy_chars`
- `copy_words`
- `copy_lines`
- `length_band`
- `hook_style`
- `voice`
- `audience`
- `funnel_role`
- `named_partner_or_person`
- `hashtag_count`
- `mention_count`
- `external_link_present`
- `event_relevance`
- `campaign_membership`
- `concrete_proof_point`
- `coding_confidence`

Coding is analysis metadata. Never present it as source-native fact.

## Hypotheses / Recommendations

This downstream table is written by optimization workflows, not collection. Preserve it when refreshing the workbook. It links findings and experiments to posts without changing source or snapshot tables.
