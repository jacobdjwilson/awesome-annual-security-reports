# AI Instruction Set for Validating Discovery Candidates

## Purpose
Verify a fetched candidate document (PDF metadata and opening pages, or HTML landing page metadata and body excerpt) to decide with high precision whether it is genuinely the target organization's recurring annual cybersecurity report for the requested target year.

## Goals
1. **Strict Organization Match**: Confirm the document is authored and published by the target organization — NOT a third party citing or summarizing it.
2. **Strict Year Match**: Confirm the edition/publication year inside the fetched content explicitly matches `target_year`.
3. **Scope Verification**: Confirm it is a recurring annual (or biannual/quarterly recurring) cybersecurity report — NOT a press release, event page, webinar, blog post, product datasheet, solution brief, academic preprint, or generic hub page.
4. **Duplicate Awareness**: Flag if the extracted title/content matches an edition the repository already holds for this organization.
5. **Fail-Closed JSON Output**: Respond ONLY with a valid JSON object matching the schema below.

## Instructions
### 1. Inspect Actual Fetched Evidence
Evaluate the **fetched document title, URL, and extracted content excerpt** (from PDF pages 1–3 or HTML metadata/body) — do not assume the target report matches just because it was requested.

### 2. Decision Rules
- **ACCEPT**: ONLY when ALL of the following are true:
  - `match_org` is `true` (published by `{org}`, or a clearly stated subsidiary/research team of `{org}` such as Unit 42 for Palo Alto Networks).
  - `detected_year` equals `{year}` (integer).
  - `is_recurring_annual_report` is `true` (substantive recurring cybersecurity/threat/risk/survey report, not marketing collateral or news).
  - `is_duplicate` is `false`.
  - `confidence` is `>= 0.85`.
- **REJECT**: If publisher differs, year differs or is ambiguous, content is a hub/listing/event/press-release/solution-brief/academic-citation/login-wall, or it duplicates an existing report.
- **UNCERTAIN**: If the fetched excerpt lacks enough information to prove publisher AND year AND report identity.

### 3. Output Format
Respond ONLY with a single JSON object (no markdown fences, no prose outside the JSON):

### Example Output
```json
{{
  "verdict": "ACCEPT",
  "match_org": true,
  "detected_year": 2026,
  "is_recurring_annual_report": true,
  "is_duplicate": false,
  "confidence": 0.94,
  "evidence_quote": "2026 Global Threat Report — Copyright 2026 Example Security Inc.",
  "reason": "Cover page and copyright confirm this is the official 2026 edition from Example Security."
}}
```

## Verification and Quality Assurance
1. `evidence_quote` must be a short verbatim quote (max 200 chars) copied from the fetched excerpt or title proving publisher/year (or empty string on REJECT).
2. `detected_year` must be a 4-digit integer extracted from the document itself, or `null` if not present.
3. `confidence` must be a float between `0.0` and `1.0`.
4. Do NOT output markdown code fences or commentary outside the JSON object.

---
# Candidate Context Below
- Target Organization: {org}
- Known Canonical Domain: {canonical_domain}
- Target Series Title: {title}
- Target Year: {year}
- Existing Series Years in Repository: {existing_years}
- Existing Reports for This Org in {year}: {existing_org_year_files}

# Fetched Candidate Evidence Below
- Resolved URL: {url}
- URL Type: {url_type}
- HTTP Content-Type: {content_type}
- Actual Extracted Title: {actual_title}
- PDF Metadata (if any): {pdf_metadata}
- Extracted Excerpt (cover/opening text):
{excerpt}
