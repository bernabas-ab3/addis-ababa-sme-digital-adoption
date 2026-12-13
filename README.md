# Factors Associated with Digital Technology Adoption Among Small Businesses in Selected Areas of Addis Ababa, Ethiopia

## Overview
This repository documents the research process, instruments, pilot study, available survey data, analysis, report draft, and presentation work for our Information Systems group research project (*Research and Technical Writing*, submitted to Dr. Ermias Abebe).

The study examines how small business owners and managers in selected areas of Addis Ababa (**Megenagna**, **Merkato**, **Kara**, and **Ayat**) adopt three categories of digital tools—**digital payment services** (e.g., Telebirr, CBE), **business social media** (e.g., Telegram, TikTok), and **digital accounting/record-keeping applications**—and how **perceived usefulness**, **affordability**, **digital skills**, **infrastructure reliability**, **security concerns**, and **access to technical support** are associated with their adoption.

## Group Members & Roles
- The project and approved proposal use the following six-member roster. Confirm final contributions against GitHub activity and completed deliverables before submission.
- **Bernabas Abraham (`UGR/3716/17`)** – Team Leader; Repository Architecture, Research Design & Quantitative Analysis Lead
- **Abrham Asfaw (`UGR/2063/17`)** – Literature, Citations & Discussion Lead
- **Bitaniya Shiferaw (`UGR/3030/17`)** – Instrument Adaptation, Pilot Study & Qualitative Analysis Lead
- **Dagmawi Abel (`UGR/9811/17`)** – Fieldwork Lead (Megenagna & Merkato) & Raw Data
- **Amha Tadesse (`UGR/5429/17`)** – Fieldwork Lead (Kara & Ayat) & Data Cleaning
- **Reyyan Tesfaye (`UGR/4033/17`)** – Final Report Assembly, Presentation & Contribution Statement

## Folder Structure
- `proposal/` – Approved Section 1 research proposal and any instructor-approved updates.
- `instruments/` – Adapted survey questionnaire, interview guide, and data collection materials.
- `pilot-study/` – Pilot testing records, feedback, and summary of instrument revisions.
- `data/` – Access-controlled raw data (not for public commit) and approved anonymized datasets, if authorized for sharing.
- `analysis/` – Scripts, spreadsheets, statistical outputs, and thematic coding/analysis files.
- `report/` – Final research report draft and final PDF submission.
- `presentation/` – Final presentation slides (PDF or PowerPoint).
- `meeting-notes/` – Dated notes from group check-ins, decisions, and task tracking.
- `references/` – Reference list and APA 7th edition formatting records.
- `README.md` – Project overview, folder structure, software/tools/datasets, team roles, and analysis reproduction steps.

## Software, Tools & Datasets
- **Data Collection:** The available main-study evidence consists of 21 structured field-record files (`data/raw-field-records/R-01.md` through `R-21.md`) with closed-ended and open-ended items. The approved proposal also planned short in-person interviews, but separate interview notes or transcripts are not present in the available repository files; confirm whether these interviews were conducted before describing them as completed.
- **Data Analysis:** `analysis/analyze_survey.py` uses only the Python standard library to generate aggregate sample, adoption, factor, and descriptive subgroup tables. Qualitative coding and verified translations remain to be completed.
- **Data Handling:** Preserve the field-record files without adding participant identifiers or private contact details to public outputs. Do not publish unverified free-text responses or quotations. Share an instructor-accessible cleaned dataset only after confirming that it is anonymized and approved for sharing.
- **Version Control & Collaboration:** Git and GitHub.

## Reproducing the Analysis
1. Keep the authorized structured field records at `data/raw-field-records/R-01.md` through `R-21.md`.
2. Run `python analysis/analyze_survey.py`.
3. Review the aggregate CSV tables generated in `analysis/results/`. The script does not analyze free-text answers or generate qualitative themes.
4. Verify that every reported number matches those outputs and that any qualitative translations and interpretations have been checked by the research team.
