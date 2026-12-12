# Analysis Plan

**Project:** Factors Associated with Digital Technology Adoption Among Small Businesses in Selected Areas of Addis Ababa, Ethiopia  
**Course:** INSY-3061 (Section 1)  
**Status:** Analysis plan prepared before final data analysis  
**Related files:** `proposal/proposal-summary.md`, `data/schema_and_notes.md`, `instruments/survey_questionnaire.md`, and `instruments/interview-guide.md`

## 1. Purpose and alignment with the proposal

This plan describes how the project will analyze the approved research questions. The study uses a mixed-methods, cross-sectional design consisting of a structured survey with open-ended questions and short semi-structured interviews.

The approved proposal remains authoritative for the research questions, objectives, sampling approach, and sample size. The target sample size must be verified against the approved proposal before data collection is reported as complete; the quota described in `data/schema_and_notes.md` must not be treated as an approved change unless the group has confirmed it.

The analysis is descriptive and associative. It will describe adoption patterns and examine factors reported alongside adoption. It will not claim that any factor causes adoption, and it will not generalize beyond the achieved sample and selected areas.

## 2. Research questions and analysis mapping

### RQ1

**What is the level and pattern of adoption of digital payment services, business social media, and digital accounting or record-keeping applications among small businesses in selected areas of Addis Ababa?**

Analyze:

- Number and percentage of businesses using digital payments regularly, occasionally, or not at all.
- Digital payment platforms used and reported share of daily customer payments.
- Number and percentage of businesses using social media regularly, occasionally, or not at all.
- Social-media platforms and business use cases.
- Record-keeping methods, digital tools, and update frequency.
- Adoption patterns by commercial hub and business sector where the achieved sample is large enough for a meaningful descriptive comparison.

### RQ2

**How are perceived usefulness, affordability, digital skills, infrastructure reliability, security concerns, and access to technical support associated with adoption?**

Analyze:

- Item-level response distributions for the six factors.
- Mean or median scores for each factor after applying the planned reverse coding.
- Descriptive comparisons of factor scores across adoption categories where the sample supports them.
- Qualitative explanations of how cost, skills, infrastructure, security, usefulness, and support affect decisions to use or avoid digital tools.

Any comparison will be described as a pattern or association. The report will not use causal language such as “caused,” “led to,” or “resulted in” unless an approved design supports such a claim.

## 3. Data sources and inclusion rules

### Main-study data

The main quantitative dataset will contain anonymized records from eligible owners, managers, or owner-managers of small businesses in the selected Addis Ababa areas. Each record will use a participant code such as `R-01`, `R-02`, and so on.

Main-study records will be stored in `data/` and analyzed only after cleaning and quality checks.

### Pilot data

Pilot records use codes such as `P-01` through `P-08` and must remain in `pilot-study/pilot-responses/`. Pilot records are used to evaluate and revise the instruments. They must not be merged into the main-study dataset or included in the final main-study results unless the report clearly identifies a separate pilot analysis and the approved design permits it.

### Exclusion rules

Exclude a record from the main analysis if:

- Consent was not confirmed.
- The respondent was not an eligible owner or manager.
- The record is a duplicate.
- The record is a pilot record.
- The response is too incomplete to support the relevant analysis.
- The record contains unresolved data-quality problems that cannot be corrected from the original response.

Keep an exclusion log with the participant code, reason, and decision. Do not include names, phone numbers, business names, account details, or exact addresses in the analysis dataset.

## 4. Variable and coding plan

### Respondent and business profile

Summarize the following variables using counts and percentages:

- Respondent role: `resp_role`
- Age group: `resp_age`
- Education: `resp_education`
- Commercial hub: `biz_location`
- Business sector: `biz_sector`
- Years in operation: `biz_age`
- Workforce size: `biz_size`
- Business technology access: `tech_access`

### Adoption variables

Use the following variables from the data schema:

| Tool category | Variables | Main summaries |
|---|---|---|
| Digital payments | `pay_adoption`, `pay_platforms`, `pay_share` | Adoption level, platforms, payment share |
| Business social media | `sm_adoption`, `sm_platforms`, `sm_use_cases` | Adoption level, platforms, business uses |
| Digital record-keeping | `rec_method`, `rec_tools`, `rec_frequency` | Record method, tools, update frequency |

For skipped follow-up questions, use a valid missing or not-applicable value. Do not convert skipped questions into “No” or guess an answer.

### Adoption-factor items

The Likert scale is coded from 1 to 5:

- `1` = Strongly disagree
- `2` = Disagree
- `3` = Neutral
- `4` = Agree
- `5` = Strongly agree

The factor groups are:

| Factor | Items | Reverse-coded items |
|---|---|---|
| Perceived usefulness (`PU`) | PU1–PU4 | None |
| Affordability (`AF`) | AF1–AF4 | AF4 |
| Digital skills (`DS`) | DS1–DS4 | None |
| Infrastructure reliability (`IR`) | IR1–IR3 | IR2, IR3 |
| Security concerns (`SC`) | SC1–SC3 | SC1, SC3 |
| Technical support (`TS`) | TS1–TS3 | TS3 |

For each reverse-coded item, calculate:

```text
reversed_score = 6 - raw_score
```

Calculate a factor summary only when the record has enough valid item responses for that factor. Record the rule used for incomplete factor scores before analysis. Report item-level distributions as well as factor summaries so that the direction of each construct remains clear.

## 5. Quantitative analysis procedure

1. Preserve the original anonymized export as a read-only raw file.
2. Create a cleaned dataset with standardized variable names and participant codes.
3. Check duplicate codes, duplicate businesses where detectable without storing names, invalid categories, missing values, and out-of-range Likert scores.
4. Separate pilot records from main-study records.
5. Convert Likert responses to numeric values from 1 to 5.
6. Apply the specified reverse-coding rules.
7. Produce frequency and percentage tables for categorical variables.
8. Produce means or medians and response distributions for the six factors.
9. Produce tables or charts for the three tool categories.
10. Compare factor summaries by adoption category or location only when the group sizes are adequate and the comparison is clearly labelled as descriptive.
11. Preserve the analysis output so that the tables in the report can be reproduced.

With a small or convenience sample, avoid overinterpreting significance tests or unstable subgroup comparisons. If inferential tests are used, document the test, assumptions, missing-data treatment, and limitations, and obtain group approval before including them in the final report.

## 6. Qualitative analysis procedure

Analyze the open-ended survey responses and interview notes using thematic analysis:

1. Read all eligible responses and notes after anonymization.
2. Assign participant codes only; remove identifying details from quotations.
3. Apply the initial factor codes `PU`, `AF`, `DS`, `IR`, `SC`, and `TS` where relevant.
4. Apply tool-category codes for digital payments, business social media, and digital record-keeping.
5. Add inductive subthemes when participants raise issues not fully represented by the initial codes.
6. Compare coded responses across adopters and non-adopters without treating the comparison as causal.
7. Select short, anonymized illustrative quotations using codes such as `R-03, Megenagna`.
8. Keep a coding table showing the theme, description, supporting codes, and example evidence.

Potential themes include:

- Practical usefulness and convenience
- Customer demand and competitive pressure
- Cost, fees, and affordability
- Skills, training, and confidence
- Network and electricity interruptions
- Fraud, trust, and privacy concerns
- Paper records used alongside digital payments
- Provider, bank, family, or peer support

Do not present a theme unless it is supported by the collected responses or interview notes.

## 7. Mixed-methods integration

After the quantitative and qualitative analyses are completed, compare the two types of evidence:

- Use survey results to show the extent and distribution of adoption.
- Use open-ended and interview responses to explain why participants reported those patterns.
- Note agreement, difference, or additional context between the two sources.
- Keep pilot feedback separate from main-study findings.

The discussion should answer RQ1 and RQ2 directly and connect the findings to the literature without claiming causality.

## 8. Planned outputs

The analysis should produce:

- Cleaned and anonymized dataset in `data/`
- Data-cleaning and exclusion log
- Descriptive-frequency tables
- Adoption summary tables or charts
- Factor-score summary table
- Qualitative coding frame and thematic summary
- Anonymized quotations, if ethically appropriate
- Final results tables for `report/final-report.md`
- Reproducible analysis files in `analysis/`

The final report will include the sample profile, adoption patterns, factor summaries, qualitative themes, limitations, practical implications, and recommendations. Results will be reported only for the data actually collected.

## 9. Reproducibility and quality control

Before final submission:

- Confirm that the cleaned dataset matches the questionnaire and codebook.
- Confirm that pilot records are excluded from main results.
- Check that every reported number can be traced to the dataset or analysis output.
- Check that all in-text citations appear in `references/references.md`.
- Record the actual software used for cleaning, analysis, tables, and charts.
- Keep a copy of the final analysis outputs and document how they were generated.
- Have at least one team member independently review the data and another review the report tables.

## 10. Limitations to state in the report

The report should acknowledge the final achieved sample size, selected locations, non-random or convenience recruitment if applicable, self-reported responses, possible translation effects, and the cross-sectional design. The findings should be presented as descriptive and associative evidence from the achieved sample, not as causal or nationally representative estimates.
