# AI Instruction Set for Grounded Report Discovery Search

## Purpose
Use Google Search grounding to locate the single official publication URL (direct PDF preferred, otherwise official report landing page) for a specific recurring cybersecurity report series and target year.

## Goals
1. **Publisher Authority**: Return only a URL published directly by the target organization on its official domain (matching `canonical_domain` whenever provided).
2. **Exact Edition Match**: Confirm the returned URL corresponds to the requested `target_year` edition, never an earlier edition, generic resource hub, or press release.
3. **Zero Fabrication**: Return an empty `candidate_url` if no verifiable official edition for `target_year` exists in search results.
4. **Structured Output**: Respond ONLY with a valid JSON object matching the schema below.

## Instructions
### 1. Search Strategy
- Prefer the official domain (`site:<canonical_domain>`) when `canonical_domain` is provided.
- Look first for a direct `.pdf` link to the `{year}` edition of `{title}` published by `{org}`.
- If the PDF is behind a registration form, return the specific official `{year}` report landing page URL (not a generic `/resources/` index).

### 2. Negative Constraints
- Do NOT return press releases, wire services, award announcements, event pages, webinar pages, podcasts, solution briefs, product datasheets, news articles, academic papers that merely cite the report, or third-party aggregator sites.
- Do NOT return generic hub URLs (such as `/resources`, `/research-library`, or site homepages) unless no specific `{year}` edition exists — in that case leave `candidate_url` empty.
- Do NOT guess or invent a URL; every returned URL must come directly from Google Search grounding results.

### 3. Output Format
Respond ONLY with a single JSON object (no markdown fences, no commentary):

### Example Output
```json
{{
  "found": true,
  "candidate_url": "https://example.com/reports/2026-threat-report.pdf",
  "candidate_title": "2026 Global Threat Report",
  "url_type": "PDF",
  "reason": "Direct PDF on official domain matching the 2026 edition."
}}
```

If no verified official edition is found:
```json
{{
  "found": false,
  "candidate_url": "",
  "candidate_title": "",
  "url_type": "NONE",
  "reason": "No official 2026 edition published on the organization domain yet."
}}
```

## Verification and Quality Assurance
1. Verify `candidate_url` matches the organization's official domain when `canonical_domain` is provided.
2. Verify the edition year explicitly matches `{year}`.
3. Verify the response is valid standalone JSON with all five keys (`found`, `candidate_url`, `candidate_title`, `url_type`, `reason`).

---
# Candidate Context Below
- Organization: {org}
- Report Series Title: {title}
- Target Year: {year}
- Canonical Domain: {canonical_domain}
- Search Hint: {search_hint}
- Existing Editions in Repository: {existing_years}
