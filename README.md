# SEO/GEO Blog Topic Opportunity Skill

This Skill analyzes a mock content map for the MAIT service context and generates Korean SEO/GEO-optimized blog topic opportunities for Smart Store customer communication.

## Problem Definition

Commerce content teams often have a content map that lists customer situations, target keywords, content goals, draft topics, and publication status. The hard part is turning that map into prioritized Korean blog topics that fit the MAIT service context: Smart Store customer management, Kakao AlimTalk use cases, review requests, delivery-start notices, purchase confirmation guidance, one-month review messages, post-purchase customer communication, and customer management automation.

The output should be both SEO-friendly and useful for generative engine optimization (GEO), where content should be structured enough for AI answer engines to cite, summarize, and reuse.

This submission provides a repeatable Skill that:

- Reads a mock MAIT service profile and Korean content map CSV.
- Finds under-served Smart Store customer communication situations and keyword opportunities.
- Scores candidate blog topics using SEO, GEO, service relevance, and content gap criteria.
- Produces 5 Korean topic opportunities.
- Selects 1 topic and generates an outline plus a draft writing guide.

## Repository Contents

```text
.
├── README.md
├── SKILL.md
├── inputs/
│   ├── service_profile.mock.md
│   └── content_map.mock.csv
├── scripts/
│   └── generate_topic_opportunities.py
├── outputs/
│   ├── .gitkeep
│   ├── topic_opportunities.csv
│   ├── selected_topic_outline.md
│   └── draft_writing_guide.md
├── validation/
│   ├── validation_checklist.md
│   └── sample_run_log.md
└── references/
    ├── seo_geo_topic_scoring.md
    └── blog_outline_template.md
```

## Inputs

- `inputs/service_profile.mock.md`: Mock MAIT service profile with Smart Store audience, AlimTalk-related customer communication use cases, constraints, and messaging notes.
- `inputs/content_map.mock.csv`: Mock content map with the required columns:
  - `situation_group`
  - `target_situation`
  - `keyword`
  - `search_volume`
  - `content_type`
  - `content_goal`
  - `draft_topic`
  - `publish_status`
  - `notes`

All inputs are mock data. Do not add API keys, tokens, webhook URLs, personal data, confidential customer information, or internal company data.

## How to Run

From the repository root:

```bash
python3 scripts/generate_topic_opportunities.py
```

The script reads from `inputs/` and writes generated artifacts to `outputs/`.

## Outputs

Running the script regenerates:

- `outputs/topic_opportunities.csv`: 5 scored SEO/GEO blog topic candidates.
- `outputs/selected_topic_outline.md`: Outline for the top-ranked selected topic.
- `outputs/draft_writing_guide.md`: Draft writing guide for expanding the selected topic.

## Validation Results

Expected validation checks:

- The script runs with only local mock input files.
- The script regenerates all expected output files.
- No API key, token, webhook URL, personal data, or company confidential data is required.
- Outputs contain 5 topic opportunities and 1 selected topic outline.
- The selected outline includes H1/H2 structure, FAQ prompts, citation guidance, and CTA notes.

See `validation/validation_checklist.md` and `validation/sample_run_log.md` for the manual review checklist and an example run record.

### Latest Local Validation

Command run from the repository root:

```bash
python3 scripts/generate_topic_opportunities.py
```

Console output:

```text
Generated outputs/topic_opportunities.csv
Generated outputs/selected_topic_outline.md
Generated outputs/draft_writing_guide.md
```

Generated file summary:

- `outputs/topic_opportunities.csv`: 6 lines, including header plus 5 topic candidates.
- `outputs/selected_topic_outline.md`: 79 lines.
- `outputs/draft_writing_guide.md`: 51 lines.

Top 5 generated topics:

1. 스마트스토어 리뷰 요청 메시지 체크리스트와 작성 예시
2. 알림톡 문구 예시: 리뷰 요청과 구매 후 고객 안내 표현
3. 구매확정 안내 메시지는 어떻게 구성해야 할까
4. 고객관리 자동화 도입 전 확인할 메시지 업무 체크리스트
5. 배송시작톡으로 구매 후 고객 안내 흐름 만들기

## Limitations

- Search volume values are mock estimates, not live SEO data.
- The scoring model is heuristic and designed for repeatability, not production-grade ranking.
- The script does not call external search, analytics, or LLM APIs.
- GEO recommendations are based on structural best practices such as answer clarity, entity coverage, FAQ readiness, and citation-friendly formatting.
- The mock MAIT profile is intentionally fictionalized and should be replaced with approved public information before production use.
- AlimTalk wording should be reviewed against current platform policy before real publication.
- The generated topics avoid direct promotional wording and focus on customer guidance, but final editorial review is still required.
