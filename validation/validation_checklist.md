# Validation Checklist

Use this checklist before submitting the Skillathon folder.

## README

- [ ] Includes problem definition.
- [ ] Includes execution method.
- [ ] Lists expected outputs.
- [ ] Includes validation summary.
- [ ] Includes limitations.

## SKILL

- [ ] Defines repeatable execution procedure.
- [ ] Defines required inputs and generated outputs.
- [ ] Includes guardrails.
- [ ] Includes prohibited wording and claims.
- [ ] Requires local mock data only.
- [ ] States that external API calls are not needed.

## Mock Data

- [ ] `inputs/service_profile.mock.md` contains fictionalized service information only.
- [ ] `inputs/content_map.mock.csv` uses the required column structure.
- [ ] No real customer, employee, user, or company internal data is included.

## Sensitive Information

- [ ] No API keys.
- [ ] No access tokens.
- [ ] No webhook URLs.
- [ ] No passwords or secrets.
- [ ] No personal data.
- [ ] No confidential company data.

## Script Execution

- [ ] `python3 scripts/generate_topic_opportunities.py` runs from the repository root.
- [ ] The script uses only files in `inputs/`.
- [ ] The script regenerates `outputs/topic_opportunities.csv`.
- [ ] The script regenerates `outputs/selected_topic_outline.md`.
- [ ] The script regenerates `outputs/draft_writing_guide.md`.
- [ ] `outputs/topic_opportunities.csv` contains exactly 5 data rows.

## Output Quality

- [ ] Topic opportunities include SEO, GEO, service relevance, and content gap scores.
- [ ] Topic opportunities are written as Korean SEO/GEO blog topics.
- [ ] Topic opportunities are relevant to Smart Store, Kakao AlimTalk, review requests, delivery-start notices, purchase confirmation guidance, one-month review messages, post-purchase customer communication, customer experience management, or customer management automation.
- [ ] Selected outline includes H1/H2/H3 structure.
- [ ] Selected outline includes FAQ prompts.
- [ ] Draft writing guide includes SEO and GEO checklists.
- [ ] Generated wording avoids direct promotional language.
- [ ] Limitations and assumptions are clear.
