# Raw-Data Collection Procedure



## 1. Purpose & Scope
This document defines the standardized step-by-step protocol for approaching small and medium enterprises (SMEs), obtaining informed consent, administering the structured survey and semi-structured interview, and logging raw data. All six team members must follow this procedure to ensure data quality, participant privacy, and consistency across study areas (Megenagna, Merkato, Kara, Ayat, and surrounding commercial hubs).

---

## 2. Pre-Visit Preparation
Before approaching any business, the field researcher(s) must complete the following checks:
1. **Device & Connectivity Check:** Ensure the mobile phone/tablet is charged and has active mobile data, plus an offline backup copy of `instruments/survey_questionnaire.md` and `instruments/interview-guide.md` in case of network drops.
2. **Code Assignment:** Confirm the next available sequential participant ID before entry:
   * **Pilot Phase:** `P-01` through `P-08` (stored strictly in `pilot-study/`).
   * **Main Study Phase:** `R-01` onward (stored strictly in `data/`).
   * *Rule:* Never reuse a participant code, even if a session ends early.
3. **Timing Check:** Avoid peak customer rush hours (e.g., midday market peaks in Merkato or late-afternoon commuter surges in Megenagna) unless scheduled in advance with a warm contact.

---

## 3. Field Approach & Informed Consent
1. **Target Respondent Verification:** Confirm you are speaking with the **business owner** or an **authorized manager** involved in daily payment, marketing, or record-keeping decisions.
2. **Study Introduction (in Amharic):**
   * Introduce yourself as an undergraduate/academic research student conducting a study on how small businesses in Addis Ababa use digital tools (such as Telebirr, CBE Birr, Telegram, TikTok, or digital accounting).
   * State the estimated duration upfront (approximately **10–15 minutes** for the survey, plus **10–15 minutes** if participating in the follow-up interview).
3. **Informed Consent & Anonymity Assurance:**
   * Explicitly explain that participation is completely voluntary, they may skip any question or stop at any time, and **no real business names, owner names, phone numbers, or exact street addresses** will be published or linked to their responses.
   * Obtain explicit verbal consent before opening the form. Mark **`Informed Consent Confirmed: Yes`** as the first mandatory step.
   * *If consent is declined:* Thank the owner politely, exit without pressure, and log the refusal in field notes without assigning a participant code.

---

## 4. Administering the Instruments

### Part A: Structured Survey (Google Form)
1. **Participant Code Entry:** Enter the pre-assigned code (`P-XX` or `R-XX`) in the first field. Do **not** type the business's real name anywhere in the form.
2. **Delivery Mode:** Read questions aloud in natural, conversational Amharic and record the respondent's answers directly on the mobile form (interviewer-administered mode reduces misinterpretation and speeds up completion).
3. **Coverage Verification:** Ensure responses are captured across all core sections:
   * Business profile and commercial area
   * Adoption status across the **3 digital tool categories** (digital payment services, business social media, digital accounting/record-keeping)
   * Ratings/responses across the **6 adoption factors** (Perceived Usefulness, Affordability, Digital Skills, Infrastructure Reliability, Security Concerns, Technical Support)
4. **Submission Check:** Verify all required fields and skip-logic branches resolve cleanly before tapping **Submit**.

### Part B: Semi-Structured Interview (Qualitative Follow-Up)
1. **Transition:** For respondents who agree to the open-ended follow-up, transition smoothly using `instruments/interview-guide.md`.
2. **Probing Focus:** Probe practical trade-offs, fraud/security experiences, power/internet interruptions, and how they balance manual paper habits with digital tools.
3. **Note-Taking & Audio:**
   * Take structured written notes tagged only with the participant code (`P-XX` or `R-XX`).
   * Record audio **only** if separate explicit permission is granted; delete raw audio once anonymized notes are transcribed.

---

## 5. Post-Visit Data Handling & Privacy Rules
1. **Immediate Sanitization (Same Day):** Review all open-ended text and interview notes before pushing to GitHub. Strip out any accidental identifiers (e.g., shop names, landmark names unique enough to identify a single shop, phone numbers) and replace them with generic descriptors (e.g., `[Retail Shop - Megenagna]`).
2. **Strict Pilot vs. Main Data Separation:**
   * **Pilot records (`P-01` to `P-08`)** must be saved **only** inside `pilot-study/` and must never be merged into the main dataset.
   * **Main study records (`R-01+`)** must be saved **only** inside `data/` following Amha's cleaned-data schema.
3. **Generalizing Metadata:** Record dates at the phase/month level (e.g., `Pilot Phase (Dec 2026)`) rather than exact timestamps when exporting public repository records.
4. **GitHub Commit Hygiene:** Commit anonymized records and field logs promptly under your own GitHub account with clear commit messages (e.g., `Add sanitized pilot field notes for P-02`).

---

## 6. Escalation & Issue Logging (Pilot Phase)
During the pilot phase (Tue–Wed), if any question causes confusion in Amharic, takes significantly longer than expected, or misses a common tool/barrier mentioned by an owner:
* Complete the session smoothly without arguing or leading the respondent.
* Immediately log the exact friction point in `pilot-study/pilot-findings.md` under the corresponding participant code so the team can refine the instruments before main data collection begins.

---   
**Assigned folder:** `pilot-study/`
**File name:** `raw-data-collection-procedure.md`