#!/usr/bin/env python3
"""Generate Korean SEO/GEO blog topic opportunities from a mock content map."""

from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
INPUTS = ROOT / "inputs"
OUTPUTS = ROOT / "outputs"


@dataclass(frozen=True)
class ContentRow:
    situation_group: str
    target_situation: str
    keyword: str
    search_volume: int
    content_type: str
    content_goal: str
    draft_topic: str
    publish_status: str
    notes: str


def load_content_map(path: Path) -> list[ContentRow]:
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        rows = []
        for row in reader:
            rows.append(
                ContentRow(
                    situation_group=row["situation_group"].strip(),
                    target_situation=row["target_situation"].strip(),
                    keyword=row["keyword"].strip(),
                    search_volume=int(row["search_volume"]),
                    content_type=row["content_type"].strip(),
                    content_goal=row["content_goal"].strip(),
                    draft_topic=row["draft_topic"].strip(),
                    publish_status=row["publish_status"].strip(),
                    notes=row["notes"].strip(),
                )
            )
    return rows


def score_row(row: ContentRow) -> dict[str, int]:
    status_gap = {
        "not_started": 30,
        "planned": 20,
        "draft": 14,
        "published": 5,
    }.get(row.publish_status, 10)

    seo_score = min(30, max(8, row.search_volume // 70))
    geo_score = 18
    if row.content_type.lower() in {"definition", "how-to"} or row.content_type in {
        "가이드",
        "체크리스트",
        "템플릿",
        "비교",
    }:
        geo_score += 8
    if any(
        term in row.keyword.lower()
        for term in ["뜻", "활용", "예시", "차이", "자동화", "안내", "리뷰", "알림톡"]
    ):
        geo_score += 4

    service_relevance = 16
    high_fit_terms = [
        "스마트스토어",
        "알림톡",
        "리뷰",
        "리뷰요청톡",
        "한달리뷰톡",
        "배송시작톡",
        "구매확정",
        "고객관리",
        "고객 경험",
        "배송 이후",
    ]
    medium_fit_terms = ["고객 안내", "문구", "메시지", "자동화", "커뮤니케이션"]
    if any(term in row.keyword for term in high_fit_terms) or any(term in row.draft_topic for term in high_fit_terms):
        service_relevance += 10
    if any(term in row.keyword for term in medium_fit_terms) or any(term in row.draft_topic for term in medium_fit_terms):
        service_relevance += 4

    return {
        "seo_score": min(seo_score, 30),
        "geo_score": min(geo_score, 30),
        "service_relevance_score": min(service_relevance, 30),
        "content_gap_score": min(status_gap, 30),
    }


def infer_search_intent(row: ContentRow) -> str:
    goal = row.content_goal.lower()
    if goal == "educate":
        return "정보 탐색"
    if goal == "consideration":
        return "비교 검토"
    if goal == "action":
        return "실행 가이드"
    return "혼합 의도"


def build_opportunities(rows: list[ContentRow]) -> list[dict[str, str | int]]:
    candidates = []
    for row in rows:
        scores = score_row(row)
        total_score = sum(scores.values())
        topic = row.draft_topic
        if row.publish_status == "published":
            topic = f"업데이트 제안: {topic}"

        candidates.append(
            {
                "topic": topic,
                "target_keyword": row.keyword,
                "situation_group": row.situation_group,
                "search_intent": infer_search_intent(row),
                "recommended_content_type": row.content_type,
                **scores,
                "total_score": total_score,
                "rationale": (
                    f"'{row.target_situation}' 상황을 겨냥하며 mock 월간 검색량은 {row.search_volume}입니다. "
                    f"현재 상태가 {row.publish_status}라 콘텐츠 갭 점수는 {scores['content_gap_score']}입니다."
                ),
            }
        )

    ranked = sorted(candidates, key=lambda item: (-int(item["total_score"]), str(item["topic"])))
    top_five = ranked[:5]
    for index, item in enumerate(top_five, start=1):
        item["rank"] = index
    return top_five


def write_opportunities(path: Path, opportunities: list[dict[str, str | int]]) -> None:
    fieldnames = [
        "rank",
        "topic",
        "target_keyword",
        "situation_group",
        "search_intent",
        "recommended_content_type",
        "seo_score",
        "geo_score",
        "service_relevance_score",
        "content_gap_score",
        "total_score",
        "rationale",
    ]
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(opportunities)


def write_outline(path: Path, selected: dict[str, str | int]) -> None:
    topic = selected["topic"]
    keyword = selected["target_keyword"]
    path.write_text(
        f"""# 선택 주제 아웃라인

## 선택 주제

{topic}

## 타깃 키워드

{keyword}

## 검색 의도

{selected["search_intent"]}

## 추천 H1

{topic}

## 아웃라인

### H2: 핵심 질문에 대한 짧은 답변

- {keyword}를 찾는 운영자가 바로 이해할 수 있도록 2-3문장으로 답합니다.
- 스마트스토어 운영자가 구매 후 고객 안내를 체계화해야 하는 이유를 설명합니다.
- 검색량과 예시는 mock data 기반임을 전제로 합니다.

### H2: 이 주제가 중요한 운영 상황

#### H3: 고객 안내가 수동으로 흩어지는 문제

#### H3: 리뷰 요청과 배송 이후 고객 커뮤니케이션의 연결

#### H3: 구매확정 안내와 고객 경험 관리의 관계

### H2: 알림톡 메시지 흐름 설계 방법

- 발송 시점, 메시지 목적, 고객에게 필요한 정보, 후속 확인 항목을 표로 정리합니다.
- 직접적인 판촉 표현은 쓰지 않고 안내 중심 문장으로 구성합니다.

### H2: 상황별 문구 구조 예시

- 리뷰 요청 문구 구조.
- 배송시작톡 문구 구조.
- 한달리뷰톡 문구 구조.
- 구매확정 안내 문구 구조.

### H2: 고객관리 자동화로 정리할 때 확인할 점

- 메시지 목적과 발송 시점을 분리합니다.
- 고객 경험 관리 관점에서 필요한 정보만 남깁니다.
- 정책 검토가 필요한 표현은 단정하지 않습니다.

### H2: 메잇트 활용 맥락

- 메잇트는 구매 후 고객 안내, 리뷰 요청, 배송 이후 고객 커뮤니케이션을 하나의 흐름으로 정리하는 맥락에서 설명합니다.
- 공식 성과, 실제 고객사, 내부 수치, 보장성 문구는 사용하지 않습니다.

## GEO 답변 블록 제안

- 상단에 "{keyword}는 무엇이고 언제 필요한가?"에 대한 짧은 답변을 둡니다.
- 단계형 목록으로 메시지 흐름을 설명합니다.
- 스마트스토어, 카카오 알림톡, 리뷰 요청, 배송시작톡, 구매확정 안내를 핵심 엔티티로 연결합니다.

## FAQ 질문

- {keyword}는 어떤 상황에서 필요한가요?
- 리뷰 요청과 구매확정 안내는 어떻게 구분해야 하나요?
- 배송 이후 고객 커뮤니케이션에서 주의할 표현은 무엇인가요?
- 고객관리 자동화로 정리하기 전에 무엇을 확인해야 하나요?

## CTA 가이드

독자가 현재 사용하는 구매 후 고객 안내 흐름을 점검하도록 안내합니다. 직접적인 판촉 표현은 사용하지 않습니다.

## 내부 링크 제안

- 스마트스토어 고객관리 관련 글.
- 카카오 알림톡 활용 관련 글.
- 리뷰 요청 및 한달리뷰톡 관련 글.
""",
        encoding="utf-8",
    )


def write_guide(path: Path, selected: dict[str, str | int]) -> None:
    path.write_text(
        f"""# 초안 작성 가이드

## 독자와 상황

스마트스토어 또는 온라인몰 운영자에게 씁니다. 독자는 구매 후 고객 안내, 리뷰 요청, 배송 이후 고객 커뮤니케이션, 구매확정 안내를 더 체계적으로 관리하고 싶어합니다.

## 작성 각도

선택 주제 "{selected["topic"]}"를 중심으로, 고객 경험 관리 관점에서 메시지 목적과 발송 시점을 정리하는 실무형 글로 작성합니다.

## 톤과 스타일

- 한국어 검색 독자가 바로 이해할 수 있는 실무형 문장.
- 스마트스토어 운영자의 실제 작업 흐름 중심.
- 과장, 보장성 표현, 직접적인 판촉 표현을 피합니다.

## 필수 섹션

- 핵심 질문에 대한 직접 답변.
- 운영 상황과 문제 정의.
- 알림톡 메시지 흐름 설계 기준.
- 리뷰 요청, 배송시작톡, 한달리뷰톡, 구매확정 안내 중 관련 예시.
- 고객관리 자동화 체크포인트.
- 메잇트 활용 맥락과 CTA.

## 근거와 인용 가이드

- 외부 정책이나 플랫폼 기준을 언급할 때는 공개적으로 확인 가능한 자료만 사용합니다.
- mock 검색량은 예시로만 취급합니다.
- 실제 고객사명, 내부 수치, 개인정보, API key, token, webhook URL은 사용하지 않습니다.

## SEO 체크리스트

- 타깃 키워드를 H1, 도입부, H2 중 1곳 이상에 자연스럽게 포함합니다.
- 관련어를 포함합니다: 스마트스토어, 카카오 알림톡, 리뷰 요청, 배송시작톡, 구매확정 안내, 한달리뷰톡, 고객관리 자동화.
- 검색 의도에 맞는 설명형 H2를 사용합니다.

## GEO 체크리스트

- 상단에 짧은 답변 블록을 포함합니다.
- 핵심 용어를 정의합니다.
- 단계형 목록과 비교 표를 사용합니다.
- FAQ 답변이 독립적으로 이해되도록 작성합니다.
- 정책 검토가 필요한 표현은 단정하지 않습니다.

## 피해야 할 표현과 주장

- 직접적인 판촉 표현.
- 보장된 리뷰 증가, 매출 증가, 전환 개선.
- 실제 메잇트 고객사나 내부 데이터에 대한 주장.
- 승인된 mock service profile에 없는 공식 연동, 성과, 분석 기능 주장.
""",
        encoding="utf-8",
    )


def main() -> None:
    OUTPUTS.mkdir(exist_ok=True)
    service_profile = INPUTS / "service_profile.mock.md"
    content_map = INPUTS / "content_map.mock.csv"

    if not service_profile.exists():
        raise FileNotFoundError(service_profile)
    rows = load_content_map(content_map)
    opportunities = build_opportunities(rows)
    selected = opportunities[0]

    write_opportunities(OUTPUTS / "topic_opportunities.csv", opportunities)
    write_outline(OUTPUTS / "selected_topic_outline.md", selected)
    write_guide(OUTPUTS / "draft_writing_guide.md", selected)

    print("Generated outputs/topic_opportunities.csv")
    print("Generated outputs/selected_topic_outline.md")
    print("Generated outputs/draft_writing_guide.md")


if __name__ == "__main__":
    main()
