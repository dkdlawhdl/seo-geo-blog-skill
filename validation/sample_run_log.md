# Sample Run Log

This file records the latest local validation flow for the Skillathon submission.

## Environment

- Repository root: `seo-geo-blog-skill`
- Runtime: `python3`
- Network: Not required
- External APIs: Not required
- Data source: local mock files only

## Command

```bash
python3 scripts/generate_topic_opportunities.py
```

## Console Output

```text
Generated outputs/topic_opportunities.csv
Generated outputs/selected_topic_outline.md
Generated outputs/draft_writing_guide.md
```

## Generated Files

- `outputs/topic_opportunities.csv`
- `outputs/selected_topic_outline.md`
- `outputs/draft_writing_guide.md`

## File Size Summary

- `outputs/topic_opportunities.csv`: 6 lines, including header plus 5 topic candidates.
- `outputs/selected_topic_outline.md`: 79 lines.
- `outputs/draft_writing_guide.md`: 51 lines.

## Result Summary

- `topic_opportunities.csv` contains 5 ranked topic candidates.
- `selected_topic_outline.md` contains the top selected topic, target keyword, search intent, outline, FAQ, GEO answer block suggestions, CTA guidance, and internal link suggestions.
- `draft_writing_guide.md` contains audience notes, draft angle, tone, required sections, evidence guidance, SEO checklist, GEO checklist, and claims to avoid.

## Top 5 Generated Topics

1. 스마트스토어 리뷰 요청 메시지 체크리스트와 작성 예시
2. 알림톡 문구 예시: 리뷰 요청과 구매 후 고객 안내 표현
3. 구매확정 안내 메시지는 어떻게 구성해야 할까
4. 고객관리 자동화 도입 전 확인할 메시지 업무 체크리스트
5. 배송시작톡으로 구매 후 고객 안내 흐름 만들기

## Sensitive Data Review

The repository should contain mock data only. It should not contain API keys, access tokens, webhook URLs, personal data, customer records, or confidential company information.
