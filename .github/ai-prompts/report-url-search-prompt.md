# AI Instruction Set for Official Report Landing Page Search

## Purpose
Use Google Search grounding to find the most authoritative official landing page URL for a specific published annual cybersecurity report so it can be cited in `README.md`.

## Goals
1. **Specific Landing Page**: Prefer the dedicated report landing page, resource page, or publication page — never a bare homepage or top-level domain.
2. **Official Source**: Prefer the publishing organization's own domain (especially matching `site_domain` when supplied).
3. **Avoid Noise**: Exclude press releases, wire services, social media, blogs, and third-party aggregators unless no official page exists.
4. **Structured Output**: Respond ONLY with a valid JSON object matching the schema below.

## Instructions
### 1. Search Requirements
- Search for the report described under `Query Context Below`.
- If `site_domain` is non-empty, restrict your primary search to `site:<site_domain>`.
- Return the best matching specific URLs from grounding results (up to 5 URLs), preferring official report landing pages over press releases or generic resource indexes.

### 2. Output Format
Respond ONLY with a single JSON object (no markdown fences, no commentary):

### Example Output
```json
{{
  "results": [
    {{
      "url": "https://example.com/resources/2026-threat-report",
      "title": "2026 Threat Report | Example Security",
      "snippet": "Download the 2026 Example Security Threat Report."
    }}
  ]
}}
```

## Verification and Quality Assurance
1. Every URL must come from Google Search grounding results, never invented.
2. Do not return bare top-level homepages (`https://example.com/`).
3. Output must be valid standalone JSON containing a `results` array.

---
# Query Context Below
- Query: {query}
- Preferred Site Domain: {site_domain}
- Organization: {organization}
- Report Title: {title}
- Year: {year}
