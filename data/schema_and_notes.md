# Digital Survey Setup, Data Schema & Field Collection Notes

**Topic:** Digital Technology Adoption Among Small Businesses in Addis Ababa  
**Folder:** `data/`  
**Instrument:** 4-Page Google Form (Digitized from `Survey Questionnaire (First Draft)`)

---

## 1. Digital Survey & Tracking Setup

### Google Form Architecture (4-Page Layout)
The paper draft has been digitized into a 4-page Google Form with progress tracking enabled and response validation enforced on all closed-ended items:
* **Page 1 — Section A:** Respondent and Business Profile (`Q1`–`Q8`)
* **Page 2 — Section B:** Adoption of Digital Tools across Digital Payments (`Q9`–`Q11`), Business Social Media (`Q12`–`Q14`), and Digital Record-Keeping (`Q15`–`Q17`)
* **Page 3 — Section C:** Adoption Factors 5-point Likert Matrices (`PU`, `AF`, `DS`, `IR`, `SC`, `TS`)
* **Page 4 — Section D:** Qualitative Open-Ended Questions (`Q18`–`Q21`)

### Google Sheets Data-Tracking Template
Responses auto-sync from Google Forms to a linked Google Sheets workbook organized into three tabs:
1. **`Raw_Responses`:** Direct, unedited timestamped export from Google Forms.
2. **`Cleaned_Coded_Data`:** Standardized column variable names, numeric Likert extraction (`1`–`5`), reverse-coded construct scores, and composite construct means.
3. **`Collection_Tracker`:** Live quota tracker grouped by **Commercial Hub** (`Megenagna`, `Merkato`, `Kara`, `Ayat`), **Business Sector**, and **Tool Adoption Status**.

---

## 2. Field Interview & Sampling Protocol

### Target Population & Inclusion Criteria
* **Target Businesses:** Micro and small enterprises (1–20 workers) operating physical storefronts or service shops in Addis Ababa.
* **Eligible Respondents:** **Owners**, **Managers**, or **Owner-Managers** directly involved in payment handling, marketing, and record-keeping decisions (one response per business).
* **Sector & Adoption Mix:** Within each area's quota, interviews are spread across different business types (retail, clothing/electronics, food service, personal services, wholesale) and include both digital adopters and cash/paper-based businesses to prevent selection bias.

### Stratified Location Quotas (Minimum $N = 40$)

| Location Hub | Minimum Quota | Stretch Target | Commercial Profile |
| :--- | :---: | :---: | :--- |
| **Megenagna** | 10 | 15 | High-density transit & mixed retail/service hub |
| **Merkato** | 10 | 15 | High-volume wholesale, trading & traditional retail |
| **Kara** | 10 | 15 | Peripheral/emerging commercial corridor |
| **Ayat** | 10 | 15 | Residential-commercial retail, cafes & personal services |
| **Total** | **40** | **60** | *Includes 2–3 extra buffer interviews for quality filtering* |

### Field Interview Procedure
1. **Informed Consent:** Read the anonymity statement before starting; confirm the respondent is an owner or manager.
2. **Assisted Entry:** Conduct face-to-face interviews at the shop and enter responses directly into the Google Form on a phone/tablet (or share the link for self-completion if preferred by the respondent).
3. **Branching Check:** If a respondent selects *"No, we do not use them"* on `Q9` or `Q12`, leave the corresponding follow-up items (`Q10`–`Q11` or `Q13`–`Q14`) blank rather than guessing.
4. **Qualitative Capture (`Q18`–`Q21`):** Summarize the respondent's exact reasoning in clear English (translating accurately if interviewed in Amharic).

---

## 3. Data Schema & Variable Dictionary

### Section A: Respondent & Business Profile

| Question | Variable Name | Data Type | Allowed Values / Encoding |
| :--- | :--- | :--- | :--- |
| Timestamp | `submitted_at` | DateTime | ISO-8601 (`YYYY-MM-DD HH:MM:SS`) |
| **Q1** | `resp_role` | Categorical | `Owner`, `Manager`, `Owner and Manager`, `Other` |
| **Q2** | `resp_age` | Ordinal | `18–25`, `26–35`, `36–45`, `46–55`, `Above 55` |
| **Q3** | `resp_education` | Ordinal | `No formal education`, `Primary school`, `Secondary / High school`, `TVET / Diploma`, `Bachelor's degree`, `Master's degree or above` |
| **Q4** | `biz_location` | Categorical | `Megenagna`, `Merkato`, `Kara`, `Ayat`, `Other` |
| **Q5** | `biz_sector` | Categorical | `Retail shop / Minimarket`, `Clothing / Electronics / Accessories`, `Cafe / Restaurant / Food service`, `Personal service (Salon, Tailor, Repair, etc.)`, `Wholesale / Trading`, `Other` |
| **Q6** | `biz_age` | Ordinal | `Less than 1 year`, `1–3 years`, `4–6 years`, `More than 6 years` |
| **Q7** | `biz_size` | Ordinal | `1 (Self-employed)`, `2–5 employees`, `6–10 employees`, `11–20 employees`, `More than 20` |
| **Q8** | `tech_access` | Multi-Select | Comma-separated: `Basic feature phone`, `Smartphone`, `Computer / Laptop`, `Mobile data`, `Wi-Fi / Broadband` |

---

### Section B: Digital Tool Adoption (3 Categories)

| Category | Question | Variable Name | Data Type | Allowed Values / Encoding |
| :--- | :--- | :--- | :--- | :--- |
| **B1: Digital Payments** | **Q9** | `pay_adoption` | Ordinal | `Yes, regularly`, `Yes, occasionally`, `No, we do not use them` |
| **B1: Digital Payments** | **Q10** | `pay_platforms` | Multi-Select | `Telebirr`, `CBE Birr / CBE Mobile Banking`, `Other bank mobile apps`, `POS machine`, `Other` *(Null if Q9 = No)* |
| **B1: Digital Payments** | **Q11** | `pay_share` | Ordinal | `Less than 25%`, `25%–50%`, `51%–75%`, `More than 75%` *(Null if Q9 = No)* |
| **B2: Social Media** | **Q12** | `sm_adoption` | Ordinal | `Yes, regularly`, `Yes, occasionally`, `No, we do not use them` |
| **B2: Social Media** | **Q13** | `sm_platforms` | Multi-Select | `Telegram`, `TikTok`, `Facebook`, `Instagram`, `WhatsApp`, `Other` *(Null if Q12 = No)* |
| **B2: Social Media** | **Q14** | `sm_use_cases` | Multi-Select | `Showing products and prices`, `Receiving customer orders`, `Answering customer questions`, `Running paid advertisements` *(Null if Q12 = No)* |
| **B3: Record-Keeping** | **Q15** | `rec_method` | Categorical | `Paper notebook only`, `Mental tracking / No written records`, `Both paper and digital tools`, `Digital tools only` |
| **B3: Record-Keeping** | **Q16** | `rec_tools` | Multi-Select | `Microsoft Excel / Google Sheets`, `Mobile bookkeeping app`, `POS / Sales tracking software`, `Accounting software`, `Phone notes / Calculator only`, `Not applicable` |
| **B3: Record-Keeping** | **Q17** | `rec_frequency` | Ordinal | `Daily`, `Weekly`, `Monthly`, `Rarely`, `Not applicable` |

---

### Section C: Adoption Factors (Likert Scale: `1`–`5`)

> **Coding Note:** Google Forms exports strings (`"1 - Strongly Disagree"` to `"5 - Strongly Agree"`). Strip text prefixes to integers `1`–`5` in `Cleaned_Coded_Data`. Items marked **[R]** are negatively worded barriers and must be reverse-scored (`6 - raw_score`) before calculating construct averages.

| Construct | Variable Code | Direction | Statement Summary |
| :--- | :--- | :-: | :--- |
| **Perceived Usefulness (`PU`)** | `PU1` | Forward | Makes daily business tasks faster and easier |
| | `PU2` | Forward | Serves customers more conveniently than cash alone |
| | `PU3` | Forward | Social media helps reach more customers and increase sales |
| | `PU4` | Forward | Tracks profit, expenses, and stock more accurately than paper |
| **Affordability (`AF`)** | `AF1` | Forward | Smartphones, computers, or POS devices are affordable |
| | `AF2` | Forward | Mobile data and internet costs are reasonable |
| | `AF3` | Forward | Transaction fees/charges do not discourage usage |
| | `AF4` | **Reverse [R]** | Paid accounting software/subscriptions are too expensive |
| **Digital Skills (`DS`)** | `DS1` | Forward | Confident using mobile apps and payment platforms alone |
| | `DS2` | Forward | Knows how to create posts and manage business social media |
| | `DS3` | Forward | Has skills to use spreadsheets or apps for financial records |
| | `DS4` | Forward | Staff/family helpers can use digital business tools properly |
| **Infrastructure Reliability (`IR`)** | `IR1` | Forward | Mobile network and internet are reliable enough for daily work |
| | `IR2` | **Reverse [R]** | Network delays/failed transactions frequently interrupt payments |
| | `IR3` | **Reverse [R]** | Frequent power outages make it hard to depend on digital tools |
| **Security Concerns (`SC`)** | `SC1` | **Reverse [R]** | Worries about fraud, fake payment screenshots, or scams |
| | `SC2` | Forward | Trusts that money and account details are safe on platforms |
| | `SC3` | **Reverse [R]** | Concerned about losing records or data exposure digitally |
| **Technical Support (`TS`)** | `TS1` | Forward | Can easily get help from bank or service provider on issues |
| | `TS2` | Forward | Has access to training or practical guidance for business tools |
| | `TS3` | **Reverse [R]** | Mostly relies on friends, family, or nearby shops for help |

---

### Section D: Qualitative Open-Ended Responses

| Question | Variable Name | Data Type | Analytical Theme / Coding Focus |
| :--- | :--- | :--- | :--- |
| **Q18** | `qual_payment_driver` | Text | Reasons for adopting or avoiding Telebirr / CBE Mobile |
| **Q19** | `qual_paper_habit` | Text | Why businesses mix digital payments with paper bookkeeping |
| **Q20** | `qual_downtime_coping` | Text | Fallback routines during network outages or failed transfers |
| **Q21** | `qual_main_barrier` | Text | Primary bottleneck and desired institutional/technical support |

---

## 4. Data Cleaning & Quality Rules
* **Deduplication:** Verify no two submissions originate from the exact same business within the same hub.
* **Straight-Lining Check:** Flag responses where all 21 Section C items have identical values (variance = `0`) despite contradictory forward/reverse wording (e.g., answering `5` to both `IR1` and `IR2`).
* **Export Naming Convention:** Save cleaned CSV exports in `data/` as `addis_sme_digital_adoption_YYYYMMDD.csv`.