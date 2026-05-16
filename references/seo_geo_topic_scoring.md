# SEO/GEO Topic Scoring Reference

Use this rubric to rank Korean SEO/GEO blog topic opportunities for the mock MAIT service context.

## Score Components

Each candidate can receive up to 120 total points.

### SEO Score: 0-30

Measures mock search demand and query usefulness. The script uses a simple deterministic estimate:

```text
seo_score = min(30, max(8, search_volume // 70))
```

- 25-30: Strong mock search volume or a clear high-intent commerce operations query.
- 15-24: Moderate mock search volume with practical Smart Store or AlimTalk fit.
- 8-14: Lower search volume but useful as a long-tail GEO topic.
- 0-7: Weak or unclear search demand.

### GEO Score: 0-30

Measures whether the topic can be structured for AI answer engines.

The script starts from a base score, then adds points when the content type or keyword supports definitions, examples, comparisons, workflows, guidance, review requests, or AlimTalk-related explanations.

Prioritize topics that support:

- Clear Korean definitions.
- Step-by-step message workflow explanations.
- Comparison tables.
- FAQ answers.
- Policy-aware wording examples.
- Entity-rich explanations for Smart Store, Kakao AlimTalk, review request, delivery-start notice, purchase confirmation guidance, one-month review message, and customer management automation.

### Service Relevance Score: 0-30

Measures alignment with the mock MAIT use cases.

The script gives higher relevance to rows whose keyword or draft topic includes high-fit terms such as Smart Store, AlimTalk, review request, one-month review message, delivery-start notice, purchase confirmation guidance, customer management, customer experience, or post-purchase communication. It gives additional relevance to medium-fit terms such as customer guidance, message wording, message automation, and communication.

High-fit topics should connect to:

- 스마트스토어 고객관리
- 카카오 알림톡 활용
- 리뷰 요청
- 리뷰요청톡
- 한달리뷰톡
- 배송시작톡
- 구매확정 안내
- 배송 이후 고객 커뮤니케이션
- 고객 경험 관리
- 고객관리 자동화

Avoid direct promotional wording and keep recommendations focused on customer guidance.

### Content Gap Score: 0-30

Measures how under-served the topic is in the current content map.

The script maps publication status to a deterministic gap score:

- `not_started`: 30
- `planned`: 20
- `draft`: 14
- `published`: 5

## Selection Rule

Select the highest total score as the recommended outline topic. If two candidates tie, prefer the one with:

1. Higher service relevance.
2. Higher GEO score.
3. Clearer Smart Store or AlimTalk use case.
4. More actionable content structure.
5. Better fit with policy-aware customer communication.

## Notes

This rubric is intentionally heuristic. It is designed for repeatable mock-data generation, not a replacement for live SEO tools, analytics, legal review, Kakao policy review, or editorial judgment.
