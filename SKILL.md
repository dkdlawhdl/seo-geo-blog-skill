# SEO/GEO Blog Topic Opportunity Skill

## Purpose

Use this Skill to analyze an existing content map CSV and generate Korean SEO/GEO-optimized blog topic opportunities for the mock MAIT service context.

The Skill focuses on Smart Store customer communication topics such as Kakao AlimTalk use cases, review requests, delivery-start notices, purchase confirmation guidance, one-month review messages, post-purchase customer communication, customer experience management, and customer management automation.

The Skill produces:

1. Five prioritized blog topic candidates.
2. One selected topic outline.
3. One draft writing guide for expanding the selected topic.

## Required Inputs

Place inputs in `inputs/`:

- `service_profile.mock.md`: Service profile describing Smart Store operators, customer communication use cases, value proposition, offer boundaries, and tone.
- `content_map.mock.csv`: Existing content map with these exact columns:
  - `situation_group`
  - `target_situation`
  - `keyword`
  - `search_volume`
  - `content_type`
  - `content_goal`
  - `draft_topic`
  - `publish_status`
  - `notes`

## Repeatable Procedure

1. Read `inputs/service_profile.mock.md` to understand the service, Smart Store target users, positioning, and messaging constraints.
2. Read `inputs/content_map.mock.csv` and group rows by `situation_group`, `target_situation`, and `publish_status`.
3. Identify gaps where:
   - Search volume is meaningful.
   - The target situation is not yet well covered by published content.
   - The keyword can support a concrete Korean blog post.
   - The topic fits review requests, AlimTalk wording, delivery-start notices, purchase confirmation guidance, one-month review messages, post-purchase customer communication, or customer management automation.
   - The topic can be structured for AI answer engines.
4. Score candidate topics using the rubric in `references/seo_geo_topic_scoring.md`.
5. Generate exactly 5 topic opportunities.
6. Select the highest-scoring topic.
7. Generate a blog outline using `references/blog_outline_template.md`.
8. Generate a draft writing guide with tone, structure, evidence, SEO/GEO notes, and constraints.
9. Write outputs to:
   - `outputs/topic_opportunities.csv`
   - `outputs/selected_topic_outline.md`
   - `outputs/draft_writing_guide.md`

## Output Requirements

### `outputs/topic_opportunities.csv`

Must contain exactly 5 rows and these columns:

- `rank`
- `topic`
- `target_keyword`
- `situation_group`
- `search_intent`
- `recommended_content_type`
- `seo_score`
- `geo_score`
- `service_relevance_score`
- `content_gap_score`
- `total_score`
- `rationale`

### `outputs/selected_topic_outline.md`

Must include:

- Selected topic title.
- Target keyword.
- Search intent.
- Recommended H1.
- H2/H3 outline.
- GEO answer block suggestions.
- FAQ questions.
- CTA guidance.
- Internal link suggestions based on mock content map.

### `outputs/draft_writing_guide.md`

Must include:

- Audience and situation.
- Draft angle.
- Tone and style.
- Required sections.
- Evidence and citation guidance.
- SEO checklist.
- GEO checklist.
- Claims to avoid.

## Guardrails

- Use mock data only.
- Do not use API keys, access tokens, webhook URLs, personal data, customer data, or confidential company data.
- Do not call external APIs.
- Do not scrape websites.
- Do not imply live search volume accuracy.
- Do not make unsupported claims about MAIT business performance, customers, revenue, or internal strategy.
- Mark assumptions clearly when creating topics from incomplete data.
- Keep recommendations practical for a Korean commerce blog content team.
- Regenerate outputs deterministically from the local mock inputs.

## Prohibited Wording and Claims

- Do not use direct promotional wording.
- Do not claim guaranteed review growth, revenue growth, or conversion improvement.
- Do not claim real MAIT customer results.
- Do not mention official platform partnerships or integrations unless present in approved public materials.
- Keep AlimTalk examples focused on customer guidance, order-related information, review requests, delivery-start notices, purchase confirmation guidance, and customer experience management.

## Validation

After running the Skill, confirm:

- The script runs from the repository root with `python3 scripts/generate_topic_opportunities.py`.
- All three output files are generated.
- `topic_opportunities.csv` has exactly 5 data rows.
- The generated topics are Korean SEO/GEO topics related to Smart Store, AlimTalk, review requests, delivery-start notices, purchase confirmation guidance, one-month review messages, or customer management automation.
- The generated outputs avoid direct promotional wording.
- No sensitive strings are present in inputs, outputs, scripts, README, SKILL, validation, or references.
- README includes problem definition, execution method, outputs, validation, and limitations.
