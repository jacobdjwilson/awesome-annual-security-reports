# SMB Technology & Cyber Resilience Index: Q3 2026 Edition

**Date:** December 2026  
**Website:** [gocorptech.com](https://gocorptech.com)  
**Published by:** Corporate Technologies, Eden Prairie, MN

## Table of Contents

- [1. Executive summary](#1-executive-summary)
  - [Q3 2026 at a glance](#q3-2026-at-a-glance)
  - [The five pillars at a glance](#the-five-pillars-at-a-glance)
- [2. Methodology and data sources](#2-methodology-and-data-sources)
  - [2a. Who is in the data](#2a-who-is-in-the-data)
  - [2b. What changed in how this edition measures](#2b-what-changed-in-how-this-edition-measures)
  - [2c. Limitations](#2c-limitations)
  - [2d. Why operational data, not surveys](#2d-why-operational-data-not-surveys)
  - [2e. How the index is organized](#2e-how-the-index-is-organized)
- [3. Pillar 1: Availability and downtime](#3-pillar-1-availability-and-downtime)
- [4. Pillar 2: Backup and disaster recovery readiness](#4-pillar-2-backup-and-disaster-recovery-readiness)
- [5. Pillar 3: Cyber resilience](#5-pillar-3-cyber-resilience)
- [6. Pillar 4: Operational maturity](#6-pillar-4-operational-maturity)
- [7. Pillar 5: Financial impact](#7-pillar-5-financial-impact)
- [8. Special note: acquired client bases in this edition](#8-special-note-acquired-client-bases-in-this-edition)
- [9. Key findings and trends](#9-key-findings-and-trends)
- [10. CEO perspective](#10-ceo-perspective)
- [11. What good looks like, and what to do next](#11-what-good-looks-like-and-what-to-do-next)
  - [The 90-day plan](#the-90-day-plan)
  - [Self-assessment](#self-assessment)
  - [Further reading from Corporate Technologies](#further-reading-from-corporate-technologies)
- [12. Appendix](#12-appendix)
  - [12a. Definitions](#12a-definitions)
  - [12b. Financial model assumptions](#12b-financial-model-assumptions)
  - [12c. Sources](#12c-sources)
  - [12d. Disclaimers](#12d-disclaimers)
  - [About Corporate Technologies](#about-corporate-technologies)

---

## 1. Executive summary

In the third quarter of 2026, the security platform protecting the client base flagged 206,542 threat signals. Analysts investigated 2,028 of them, verified 285 as real incidents, and none became a ransomware event. That is the second consecutive quarter with no ransomware detonation, even as monitored coverage grew 24%.

Three findings define this edition:

- **Identity is still the way in.** 61% of verified incidents began in Microsoft 365 identity systems, not on devices. The share was 59% last quarter.
- **Critical issues were resolved faster.** The average resolution time for the most urgent tickets fell from 8.5 hours to 5.8 hours, and 89.8% of customer ratings were positive.
- **Recovery discipline remains the widest gap.** 78% of clients have backup in place, but formal recovery objectives and scheduled restore tests are not yet standard practice.

This edition also changes how several figures are measured. Outages now come from a documented method that counts every service-down event of 15 minutes or more, at any hour. Backup coverage is now counted from billing and agreement records. Where a method changed, this report says so and does not draw a trend line across the break.

### Q3 2026 at a glance

- **206,542:** threat signals flagged across the client base
- **285:** verified security incidents, up from 215 in Q2
- **0:** ransomware detonations, for the second quarter running
- **61%:** of verified incidents began in identity systems
- **5.8 hrs:** average resolution for critical (P1) tickets
- **78.3%:** of clients have backup in place

_Figures are for Q3 2026 (July to September) from Corporate Technologies operational data. Full detail is in the pillar sections._

| Measure | Q3 2026 | Q2 2026 | Comparable with Q2? |
| --- | --- | --- | --- |
| Verified security incidents | 285 | 215 | Yes |
| Ransomware detonations | 0 | 0 | Yes |
| Incidents that began in identity systems | 61% | 59% | Yes |
| Endpoints with protection installed | 99.2% | 98.6% | Yes; read December 1 |
| Clients with backup in place, from any provider | 78.3% | 71% | Yes; read December 7 |
| Critical (P1) tickets, average resolution | 5.8 hours | 8.5 hours | Mostly; ticket scope narrowed |
| Tickets resolved remotely | 90.8% | 93.3% | Mostly; ticket scope narrowed |
| Customer satisfaction, positive ratings | 89.8% | Not reported | New this edition |
| Median time to recover from an outage | 90 minutes | 132 minutes (mean) | No; method changed |

### The five pillars at a glance

| Pillar | Corporate Technologies clients, Q3 2026 | Industry benchmark | What it shows |
| --- | --- | --- | --- |
| 1. Availability and downtime | Two-thirds of clients had no outage of 15 minutes or more; median recovery was 90 minutes | 90% of organizations require at least 99.99% availability, about 52 minutes of unplanned downtime a year per server (ITIC, 2024) | Outages are short, and most start after hours |
| 2. Backup and disaster recovery | 78.3% have backup in place; formal recovery objectives are not yet standard practice | 28% of ransomware victims restore all their data (Veeam, 2026) | Backup is common; proven recovery is not |
| 3. Cyber resilience | 285 verified incidents and no ransomware; 99.2% of endpoints protected | 56% of U.S. small businesses attacked in a year (Hiscox, 2026) | Small businesses are targeted constantly |
| 4. Operational maturity | All tickets: 31.7 hours on average, half within 26 minutes. Critical tickets: 5.8 hours on average. 89.8% positive ratings | 21.96-hour average resolution across all tickets (Freshservice, 2025) | Fast on urgent work, with a first baseline for SLA reporting |
| 5. Financial impact | The middle half of clients pay $57 to $110 per seat a month; routine downtime modeled at about $25,000 a year for 50 employees | Average incident cost of $264,000 (NetDiligence, 2025) | Routine downtime is the smaller cost; a single security incident averages far more |

> "As AI use spreads among small and mid-sized businesses, they are beginning to understand that their data and IT network are the foundation it rests on," said Jim Griffith, CEO of Corporate Technologies. "Having the right IT partner matters more today than ever before."

---

## 2. Methodology and data sources

This index reports operational data from Corporate Technologies' managed client base for July 1 to September 30, 2026. All figures are aggregated and anonymized. No client names, user names or device names appear in this report. Where a figure was read after September 30, the reading date is given next to it.

### 2a. Who is in the data

The index covers 1,781 client organizations. The count comes from service system records and includes customers of recently acquired companies. Q2's count of about 1,700 came from billing records, so the two are not directly comparable. Together these clients run 31,283 managed devices: 27,661 desktops and laptops, and 3,622 servers. The industry, size and region breakdowns below are based on the clients with billing and contract records for the quarter.

**No single industry is more than 18% of the index**  
_Share of 1,622 client organizations billed in July and August 2026_

![Horizontal bar chart showing the industry share of 1,622 client organizations billed in July and August 2026, from Professional & business services at 18% down to Energy & utilities and Not classified at 1% each.]

| Industry | Share |
| --- | --- |
| Professional & business services | 18% |
| Healthcare & life sciences | 12% |
| Manufacturing | 10% |
| Hospitality & leisure | 9% |
| Construction | 8% |
| Nonprofit, religious & associations | 7% |
| Financial services & insurance | 7% |
| Residential services | 5% |
| Education | 5% |
| Legal services | 4% |
| Government & public sector | 4% |
| Technology, media & telecom | 3% |
| Wholesale & distribution | 3% |
| Agriculture & agribusiness | 2% |
| Energy & utilities | 1% |
| Not classified | 1% |

_Source: billing records, clients billed July to August 2026 (n = 1,622)_

The typical client is small. About half have 10 seats or fewer, and the median client has 11. Seats count endpoints under contract, so employee headcount may run somewhat lower.

| Seats under contract | Share of managed clients |
| --- | --- |
| 1 to 10 | 50% |
| 11 to 25 | 30% |
| 26 to 50 | 12% |
| 51 to 100 | 5% |
| More than 100 | 3% |

Two-thirds of clients (67%) are in the Midwest, with 13% in the West, 10% in the South and 10% in the Northeast. The largest states are Minnesota (29%), North Dakota (13%), Michigan (9%), California (9%) and New Jersey (9%).

### 2b. What changed in how this edition measures

| Metric | Q2 method | Q3 method | Effect |
| --- | --- | --- | --- |
| Outages | A count with no documented method | Service-down patterns in ticket text across all boards; events under 15 minutes dropped; an estimate | Not comparable. Q3 counts far more events. |
| Backup coverage | Every backup documented for a client, whether bought from Corporate Technologies or not | Two measures: backup from any provider, as in Q2, and backup bought from Corporate Technologies | Comparable on the first measure (71% to 78.3%). The second is new and narrower. |
| MFA | Share of managed users | Clients with a paid or enhanced MFA product (Duo or a paid Entra ID plan) | Not comparable. Q2 counted users; Q3 counts clients with a paid product. |
| Endpoint protection | Any antivirus or endpoint protection product found on a device, from any vendor | Two measures: any endpoint protection product, as in Q2, and devices on the managed detection platform | Comparable on the first measure (98.6% to 99.2%). The second is new and narrower. |
| Help desk | All ticket boards | Support, network, security and branch boards | Broadly comparable, with a narrower scope. |
| SLA compliance | Not available | Resolution time against target, reported as a floor | New this edition. |
| Customer satisfaction | Not reported | Post-ticket ratings | New this edition. |

Not measured this quarter: firewall firmware status, backup frequency, offsite and immutable backup coverage, MFA as a share of users, and vulnerability assessment results. Application-control data is also left out while that tool is being replaced. This edition does not carry Q2 values forward as Q3 results.

### 2c. Limitations

- The data reflects a managed client base, which skews toward organizations that already invest in structured IT support. It should not be generalized to all U.S. small and mid-sized businesses.
- Outage figures are estimates built from ticket text, not from a monitoring log.
- The client base absorbed devices from acquired companies during the quarter. New devices arrive with lower patch compliance, which affects quarter-over-quarter comparisons (see [section 6](#6-pillar-4-operational-maturity)).
- All internal operational metrics were compiled from platform exports reviewed by the operations organization under Ben Silver, Chief Operating Officer. Financial figures were prepared by the finance organization under Sam Mahn, Chief Financial Officer.

### 2d. Why operational data, not surveys

Most technology benchmarks for small and mid-sized businesses rely on surveys, where people describe their own security and tend to overstate it. For example, 90% of security leaders say they can recover from an attack, yet only 28% of ransomware victims restore all their data (Veeam, 2026). This index uses records instead: a patch is applied or it is not, and a ticket closed when it closed. Where a stricter measure gives a less flattering number, this report publishes it and says how it was measured.

### 2e. How the index is organized

The index has five fixed pillars. They do not change between editions; the measurement behind them improves.

1. **Availability and downtime:** how often unplanned outages happen, how long they last and how fast service returns.
2. **Backup and disaster recovery readiness:** backup coverage, restore testing and documented recovery objectives.
3. **Cyber resilience:** MFA, endpoint protection and verified security incidents.
4. **Operational maturity:** patching and help desk responsiveness.
5. **Financial impact:** what businesses spend on managed IT and what downtime costs them.

**Pillar framework: How the index measures SMB resilience**

![Diagram showing the five-pillar framework for measuring SMB resilience: Pillar 1 Availability and downtime, Pillar 2 Backup and disaster recovery readiness, Pillar 3 Cyber resilience, Pillar 4 Operational maturity, and Pillar 5 Financial impact.]

- **Pillar 1 — Availability and downtime**
  - How often outages happen
  - How long they last
  - How fast service returns
- **Pillar 2 — Backup and disaster recovery readiness**
  - Backup coverage
  - Restore testing
  - Documented recovery objectives
- **Pillar 3 — Cyber resilience**
  - MFA
  - Endpoint protection
  - Verified security incidents
- **Pillar 4 — Operational maturity**
  - Patching
  - Help desk responsiveness
- **Pillar 5 — Financial impact**
  - What businesses spend on managed IT
  - What downtime costs them

---

## 3. Pillar 1: Availability and downtime

Two-thirds of clients recorded no outage of 15 minutes or longer during the quarter, and the typical outage was resolved in 90 minutes. Most outages (60%) happened outside business hours.

### Internal benchmark

| Measure | Q3 2026 |
| --- | --- |
| Outage events of 15 minutes or longer | 2,537 |
| Clients with at least one outage event | 612 of 1,781 (34%) |
| Average outage events per client, all clients | 1.42 |
| Median time to recover | 90 minutes |
| During business hours / after hours | 40% / 60% |

An outage event here is any unplanned service interruption picked up in a support ticket: a server or firewall going offline, a lost internet connection, an access point down, a stopped service, a power outage, or an outage reported by a user. Repeat alerts for the same device within an hour count once. Events shorter than 15 minutes are dropped as reboots and brief flaps.

Most interruptions are brief. Before the 15-minute cutoff, the quarter held 7,123 events with a median length of 7 minutes, so about two in three ended within a quarter of an hour.

The average duration is much longer than the median, at about 11 hours. Some tickets stay open for days after service returns, so the median is the more reliable figure.

### What changed from Q2

Q2 reported 499 outages, an average of 132 minutes each, all during business hours. Those figures came from a method that was not documented, so they cannot be compared with Q3. The Q3 count is higher because it captures every qualifying event on every ticket board, at any hour. It does not show that reliability declined.

The after-hours share is the most useful new reading. Last edition's conclusion that outages happen only during working hours does not hold under the fuller count. Systems fail around the clock, and a business that is only watched from 8 to 5 will find most of its outages the next morning.

### Industry benchmark

- 57% of data center operators said their most recent major outage cost more than $100,000 (Uptime Institute, 2026).
- 90% of organizations require at least 99.99% availability, about 52 minutes of unplanned downtime a year per server, yet only 39% say they can calculate their hourly cost of downtime (ITIC, 2024).
- Only 23% of ransomware victims recovered within a day, down from 39% a year earlier (Semperis, 2025).

> **Quick Fact:** Only 39% of businesses say they can calculate what an hour of downtime costs them (ITIC, 2024).

> "This quarter we counted every outage of 15 minutes or more, on every ticket board, at any hour," said Ben Silver, Chief Operating Officer. "The count is higher than last quarter's because the method is stricter, not because reliability slipped. It also showed us something the old count hid: most outages start after hours."

---

## 4. Pillar 2: Backup and disaster recovery readiness

Most clients have backup in place, but recovery remains the widest gap in the index. 78.3% of clients have a backup service or platform on record. Formal recovery objectives are not yet standard practice, and restores are tested on request rather than on a schedule.

### Internal benchmark

| Measure | Q3 2026 | Note |
| --- | --- | --- |
| Clients with backup in place, from any provider | 78.3% (1,491 of 1,904) | Billed by Corporate Technologies, included in an agreement, or a backup platform documented for the client. As of December 7, 2026. |
| Clients buying an automated backup service from Corporate Technologies | 46.7% (832 of 1,781) | Billed for a backup service, or backup included in their agreement, at September 30 |
| Documented recovery objectives (RPO and RTO) | Not yet standard practice | No standard policy requires them today |
| Restores tested in the last 90 days | Not tracked | Restores run on request, not on a schedule |
| Backup frequency, offsite and immutable coverage | Not re-measured | Q2 values are not carried forward |

The two figures use different client counts because they were read on different dates: 1,904 customers on December 7 and 1,781 at September 30. Both show who has backup. Neither confirms that the backup jobs complete or that a restore works.

### What changed from Q2

Q2 reported 71% of clients with automated backups, counting every backup documented for a client. On that same basis the figure is now 78.3%. Q2 also reported 5% each for documented recovery objectives and tested restores; those figures had no documented source and are not carried forward.

The conclusion is the same as in the last two editions, stated more plainly. Having a backup product is common. Knowing how much data the business can afford to lose, how fast systems must come back, and whether a restore works is rare. Nothing in day-to-day IT operations produces that knowledge by itself. It appears only when recovery objectives and restore tests are scheduled and tracked.

### Industry benchmark

- 90% of security leaders are confident they can recover from an attack, yet only 28% of organizations hit by ransomware restored their data in full (Veeam, 2026).
- Backup repositories were targeted in 89% of ransomware attacks, and only 32% of organizations use immutable backups (Veeam, 2025).
- More than 60% of organizations believe they can recover from downtime within hours, and 35% can (Kaseya, 2025).

> **Quick Fact:** Only 28% of organizations hit by ransomware restored all of their data, although 90% of security leaders were confident they could (Veeam, 2026).

> "A backup service on the invoice tells you who should have backup," said Ben Silver, Chief Operating Officer. "It doesn't tell you the backups complete or that a restore works. We report what our records can prove, and proving restores is the next thing we need to measure."

---

## 5. Pillar 3: Cyber resilience

The security platform detected 63% more threat signals than in Q2 and verified 285 incidents, up from 215. Most of that growth came from wider coverage. Relative to the number of devices and identities monitored, the incident rate rose only slightly.

**206,542 threat signals became 285 verified incidents and no ransomware**  
_Detection funnel, July 1 to September 30, 2026. Bar length is proportional to the count._

![Proportional bar chart of the detection funnel from July 1 to September 30, 2026, showing 206,542 threat signals detected narrowing to 2,028 investigated by an analyst, 285 verified incidents, and 0 ransomware detonations.]

- **206,542 — Threat signals detected:** Flagged automatically across 59,024 monitored devices and identities
- **2,028 — Investigated by an analyst:** About 1 in 100 signals
- **285 — Verified incidents:** 188 critical, 33 high, 64 low; 280 resolved at the report date
- **0 — Ransomware detonations:** 322,708 decoy files on 15,167 endpoints; none triggered

_Source: managed detection platform threat report, Q3 2026_

### Internal benchmark

| Measure | Q3 2026 | Q2 2026 | Change |
| --- | --- | --- | --- |
| Monitored devices and identities | 59,024 | 47,482 | +24% |
| Threat signals detected | 206,542 | 127,016 | +63% |
| Signals investigated by an analyst | 2,028 | 892 | +127% |
| Verified incidents | 285 | 215 | +33% |
| Verified incidents per 1,000 monitored | 4.8 | 4.5 | +7% |
| Critical incidents | 188 (66%) | 134 (62%) | |
| Incidents that began in identity systems | 175 (61%) | 126 (59%) | |
| Incidents resolved at the report date | 98.2% | 97.7% | |
| Ransomware detonations | 0 | 0 | |

The platform's quarterly report counts monitored devices and identities on its own basis, so the 59,024 above does not equal the quarter-end counts below. Three further readings from the quarter:

- **Identity first.** 175 of the 285 incidents started in Microsoft 365 accounts: stolen logins, suspicious sign-ins and changes to account settings. 109 started on a device, and 1 was found through log monitoring.
- **Malware blocked.** Managed antivirus blocked 28,336 malicious files. No comparable Q2 figure exists.
- **Coverage.** 99.2% of managed endpoints have endpoint protection installed: 31,942 of 32,215, read on December 1, 2026. That is a later reading, so its device total differs from the 31,283 managed at September 30. Q2 reported 98.6% on the same basis, and the number of unprotected endpoints fell from 439 to 273. Within that total, managed detection and response with analyst monitoring covers 17,162 endpoints, or 54.9% of the 31,283 devices managed at September 30, plus 43,857 Microsoft 365 identities. Customers of two recently acquired companies still use other detection tools and are outside the 54.9%, including the one whose monitoring tools have already moved (see [section 8](#8-special-note-acquired-client-bases-in-this-edition)).

**MFA.** 36.9% of clients (703 of 1,904) have a paid or enhanced MFA product, such as Duo or a paid Microsoft Entra ID plan, as of December 7, 2026. This counts paid products only. Clients that rely on the MFA built into Microsoft 365 at no extra cost are outside the figure, so the share using some form of MFA is higher. Q2's 63% measured users, not clients, and cannot be compared.

### What changed from Q2

The incident counts come from the same platform and the same pipeline as Q2, so the trend is real. Total events analyzed, the raw log volume behind the threat signals, is not reported as a trend, because a new log source joined the count this quarter.

Endpoint protection is now reported two ways. Q2's 98.6% counted any antivirus or endpoint protection product found on a device, from any vendor; on that same basis the figure is now 99.2%. The 54.9% is a second, narrower measure that is new this edition: devices on Corporate Technologies' managed detection platform, with analyst monitoring.

### Industry benchmark

- 79% of ransomware attacks begin with compromised identities (Sophos, 2026).
- Where victim size was known, 96% of ransomware victims were small and mid-sized businesses (Verizon DBIR, 2026).
- 73% of ransomware victims had a prior credential compromise, half of them within 95 days of the attack (Verizon DBIR, 2026).
- 56% of U.S. small businesses experienced at least one cyberattack in the past 12 months (Hiscox, 2026).
- 84% of ransomware attacks used AI in some way, and 44% of victims said attackers exploited their own AI agents or systems (Semperis, 2026).

> **Quick Fact:** 61% of this quarter's verified incidents began in Microsoft 365 identity systems, not on a device (Corporate Technologies data, Q3 2026).

---

## 6. Pillar 4: Operational maturity

The help desk handled 113,546 tickets in the quarter and resolved critical issues in an average of 5.8 hours, down from 8.5 in Q2. Average patch compliance slipped as devices from acquired companies joined the managed base.

### Help desk

| Priority | Tickets | Average resolution, Q3 | Average resolution, Q2 |
| --- | --- | --- | --- |
| P1 (critical) | 15,502 | 5.8 hours | 8.5 hours |
| P2 | 49,467 | 14.2 hours | 11.4 hours |
| P3 | 38,178 | 59.7 hours | 114.3 hours |
| P4 | 10,324 | 51.0 hours | 141.1 hours |
| All tickets | 113,546 | 31.7 hours | 39.0 hours |

- Median resolution was 26 minutes. Automated network alerts make up 54% of tickets and close quickly, which pulls the median down. A smaller number of complex and onsite issues run for days, which pulls the average up.
- 90.8% of tickets were resolved remotely, and 9.2% needed an onsite visit.
- Customer satisfaction was 89.8% positive across 2,135 post-ticket ratings (5.3% negative, 4.8% neutral). Ratings cover about 2% of tickets.

**SLA compliance, reported for the first time.** At least 81.8% of tickets were resolved within the service-level target for their priority (4 hours for P1, 8 hours for P2, 2 days for P3, 5 days for P4). For critical tickets the figure is 92.9%; a small number of long-running critical tickets raise the average above the 4-hour target. These are floors. The targets exclude time spent waiting on a customer or vendor, and the current export cannot remove that time, so true compliance is higher.

Q2 ticket figures covered every ticket board, and Q3 covers the support, network, security and branch boards. The comparison is close but not exact. The Q3 total includes 75 tickets with no priority assigned.

### Patching

| Measure, at September 30 | Desktops and laptops | Servers |
| --- | --- | --- |
| Devices | 27,661 | 3,622 |
| Average compliance with patching policy | 87.8% | 90.9% |
| Devices fully compliant with policy | 68.9% | 83.8% |
| Q2: within policy thresholds | 90% | 95% |
| Q2: strict, every patch current | 65.3% | 86.3% |

The number of managed servers rose by almost half during the quarter, from 2,439 to 3,622. Part of the rise comes from acquired companies, and new devices arrive with lower compliance, so part of the decline reflects onboarding and not a change at existing clients.

The median missing patch was 87 days old (measured November 10). 18% of missing patches were more than a year old, mostly on legacy systems.

### Industry benchmark

- Average ticket resolution time in Freshservice's 2025 benchmark was 21.96 hours, with resolution SLA adherence of 96.2% (Freshservice, 2025).
- 59% of organizations deploy patches within six days, up from 15% in 2023, and over 60% still rely on manual steps somewhere in the process (Adaptiva, 2026).
- Organizations using AI assistants on their service desks resolved tickets 76.6% faster (Freshservice, 2025).

> **Quick Fact:** Half of all help desk tickets this quarter were resolved within 26 minutes (Corporate Technologies data, Q3 2026).

---

## 7. Pillar 5: Financial impact

For the first time, this edition publishes what small and mid-sized businesses pay for managed IT, alongside a rebuilt model of what downtime costs them. The middle half of clients pay $57 to $110 per seat per month, with a median of about $80, and a 50-employee firm loses about $25,000 a year to routine IT disruption.

### What SMBs spend on managed IT

| Seats under contract | Share of clients | Typical monthly spend per client | Median per seat per month |
| --- | --- | --- | --- |
| 1 to 10 | 50% | $285 to $730 | $90 |
| 11 to 25 | 30% | $865 to $1,645 | $76 |
| 26 to 50 | 12% | $1,935 to $3,435 | $75 |
| 51 to 100 | 5% | $3,465 to $6,140 | $67 |
| More than 100 | 3% | $7,070 to $16,155 | $66 |

_Ranges show the middle half of clients in each band, as of September 2026. Spend is the recurring managed-services fee only. It excludes project labor, hardware, software licenses and hosting._

The smallest businesses pay the most per seat: a median of $90 for firms with 10 seats or fewer, against $66 for firms with more than 100. Fixed costs such as a server or a site fee are spread across fewer people.

Two more readings on how SMBs buy:

- **Clients stay a long time.** The implied average client relationship lasts 6.5 to 7.5 years.
- **Advanced security is still a minority purchase.** 30% of managed clients add the advanced security package. Among industries with at least 50 clients, adoption is highest in financial services (37%) and government (36%), and lowest in construction and education (24% each).

### The cost of downtime, modeled

This edition replaces the previous downtime model with one built from labor and revenue inputs that a business owner can check against their own numbers.

| Input | Value | Source |
| --- | --- | --- |
| Employees | 50 | Example firm |
| Loaded labor cost per employee hour | $46.89 | U.S. Bureau of Labor Statistics, June 2026 |
| Disruptive downtime per year | 14 hours | Assumption: one to two hours a month of outages, slowdowns and lockouts |
| Productivity lost during downtime | 50% | Assumption: staff shift to manual or offline work |
| Revenue per employee | $200,000 a year | Assumption |
| Revenue lost for good during downtime | 10% | Assumption: most SMB revenue is delayed, not lost |

With these inputs, a 50-employee firm loses about $23,000 a year: $16,400 in lost productivity and $6,700 in lost revenue. That is about $460 per employee. This report rounds to about $25,000, within a range of $20,000 to $35,000 depending on downtime hours and revenue per employee.

The Q2 edition reported $32,500 using a different method. Under the new model, that figure corresponds to about 20 hours of disruptive downtime a year. The two are consistent in scale, and the new model states its assumptions so readers can substitute their own.

The model covers routine disruption only: outages, slowdowns and lockouts. It does not include the cost of a security incident. A 50-employee firm is larger than about nine in ten clients in this index. For the median client with 11 seats, the same model gives about $5,000 a year.

### Industry benchmark

- Median ransom payments fell to $769,000 while average recovery costs rose 11% to $1.7 million (Sophos, 2026).
- Ransomware and business email compromise together touched nearly 64% of insurance claims from small and mid-sized businesses in 2025. Incidents that interrupted the business cost more than five times as much as those that did not (NetDiligence, 2026).
- The average cyber incident at a small or mid-sized business cost $264,000 (NetDiligence, 2025).
- 39% of U.S. small businesses hold less than one month of operating expenses in cash (Bluevine, 2025).
- The most common hourly downtime cost for small businesses is $1,000 to $5,000 (Calyptix/ITIC, 2025).

> **Quick Fact:** The smallest businesses pay about a third more per seat for managed IT than the largest: a median of $90 a month against $66 (Corporate Technologies data, September 2026).

> "We rebuilt the downtime model so a business owner can check it against their own numbers," said Sam Mahn, Chief Financial Officer. "For a 50-employee firm it comes to about $25,000 a year. Stating the assumptions behind a figure is what makes it credible."

---

## 8. Special note: acquired client bases in this edition

Two acquired client bases were being integrated during Q3. Together they bring 143 client organizations and about 5,900 endpoints. Their arrival explains several movements in this edition's numbers.

| Acquired client base | Clients | Endpoints | Status at September 30 | Treatment in this index |
| --- | --- | --- | --- | --- |
| A | 60 | About 3,900 | Service-desk system moved in Q3; monitoring tools move in December | Excluded from tool-coverage figures until the move is complete |
| B | 83 | About 2,000 | Monitoring tools moved in August | Included |

Integration does not mean replacing every tool an acquired provider's clients use. Each environment is reviewed, and services are replaced, kept or added case by case. The standard timeline is 90 to 120 days from closing to the move of monitoring tools. Both Q3 integrations ran longer because each added new scope.

Readers should keep this in mind when comparing quarters. The rise in managed servers, the dip in patch compliance, and the growth in monitored devices and identities all partly reflect new devices joining the base, not changes at long-standing clients.

> "Whether we onboard a new customer or integrate customers from an acquisition, we evaluate each environment and decide whether to replace, keep, or add services," said Katie Kelly, Director of Integration Services. "Integration does not mean replacing every tool. It means we review the customer's existing systems and identify technical debt. We stay vendor neutral, and we weigh how each change will affect the customer before we make a recommendation for change. As a result, we support a wide range of security and operational tools."

---

## 9. Key findings and trends

Six patterns run across this edition.

1. **Attack volume grew with coverage, and the hit rate held.** Signals rose 63% and verified incidents 33%, while monitored devices and identities rose 24%. Per 1,000 monitored, verified incidents moved from 4.5 to 4.8. Small businesses are targeted constantly, and the rate is steady.
2. **Identity remains the front door.** 61% of verified incidents began in Microsoft 365 accounts, up from 59%. In this client base, protecting logins now matters as much as protecting devices.
3. **The recovery gap is structural.** Three editions in, documented recovery objectives and scheduled restore tests are still not standard practice. Owning a backup product is common; proving that a restore works is not.
4. **Most outages are short and happen after hours.** Two in three interruptions end within 15 minutes, and 60% of longer ones start outside the working day. Round-the-clock monitoring is what turns a morning surprise into an overnight fix.
5. **Urgent work got faster, and SLA reporting sets a new baseline.** Critical tickets were resolved in 5.8 hours on average, against 8.5 in Q2. The first SLA reading, a floor of 81.8%, sits below the 96% industry benchmark and gives future editions a line to improve on.
6. **Small is normal, and small pays more per seat.** Half of the businesses in this index have 10 seats or fewer. They pay a median of $90 per seat per month, about a third more than the largest clients.

As in Q2, the largest movements in this edition come from better measurement, not from a changed environment. Leaders should ask of any reassuring IT metric what standard it is measured against.

> "Business owners keep asking us what AI will do for them," said Ugur Gulaydin, VP of Marketing at Corporate Technologies. "The first answer is in this report: AI can only work with data that is secure, backed up and available."

---

## 10. CEO perspective

Jim Griffith, CEO of Corporate Technologies, sees three requirements becoming non-negotiable for small and mid-sized businesses: network security, data integrity and round-the-clock access. This quarter's data shows where each one stands.

> "Technology services keep becoming more important to our customers. As AI use spreads among small and mid-sized businesses, they are beginning to understand that their data and IT network are the foundation it rests on. The SMB market increasingly understands that having the right IT partner matters more today than ever before. Network security, data integrity and 24/7 access for users have become essential to an SMB's success."  
> — Jim Griffith, CEO, Corporate Technologies

| What the CEO names | What this edition measured |
| --- | --- |
| Network security | 285 verified security incidents in the quarter and no ransomware. 61% of incidents began in a Microsoft 365 account, not on a device. |
| Data integrity | 78.3% of clients have backup in place, but formal recovery objectives are not yet standard practice. This is the widest gap in the index. |
| 24/7 access for users | 60% of outages lasting 15 minutes or more started outside business hours. The typical outage was resolved in 90 minutes. |

AI raises the stakes on all three. An AI assistant can only work with the data a business gives it, so data that is exposed, lost or unavailable limits what AI can do for that business.

---

## 11. What good looks like, and what to do next

The three-tier maturity model and the 90-day plan are unchanged from earlier editions, because the gaps they address did not move. The emphasis below reflects this quarter's data.

| Tier | What it means | Defining practices |
| --- | --- | --- |
| 1. Baseline | Survive an incident | Automated backups with an offsite copy; MFA on email and critical systems; patching within 30 days; a written incident response plan; cyber insurance |
| 2. Structured | Recover predictably | Documented recovery objectives; restore tests at least quarterly; managed detection on every endpoint with 24/7 monitoring; help desk measured by priority and SLA |
| 3. Resilient | Withstand and adapt | Immutable backups; MFA on 100% of users and systems; incident response tested with tabletop exercises; quarterly performance reviews |

**SMB maturity model: From survival to resilience**

![Stepped maturity model diagram titled "SMB maturity model: From survival to resilience" showing progression from Tier 1: Baseline (Survive an incident) to Tier 2: Structured (Recover predictably) to Tier 3: Resilient (Withstand and adapt).]

- **Tier 3: Resilient** — Withstand and adapt
- **Tier 2: Structured** — Recover predictably
- **Tier 1: Baseline** — Survive an incident

### The 90-day plan

#### Days 0 to 30: close the critical gaps

Key actions:

- Audit MFA as a coverage question. List every system that touches email, money or remote access, and find the ones outside MFA.
- Confirm that backups run on a schedule and that an offsite copy exists. Check; do not assume.
- Write down recovery objectives for each critical system, even as rough estimates: how much data loss is acceptable, and how fast it must be back.
- Ask your IT provider for a monthly report on patching, backups and monitoring, and ask what standard the numbers are measured against.

#### Days 31 to 60: build the structure

Key actions:

- Run a full system restore from backup and record how long it took and what was missing.
- Check whether your backups would survive an attack on the backup system itself, and price immutable storage.
- Write or update an incident response plan with steps for the first hour, the first four hours and the first day.
- Review cyber insurance against your documented controls.

#### Days 61 to 90: verify and sustain

Key actions:

- Run a tabletop exercise that includes a night or weekend scenario. Most outages in this edition started after hours.
- Set a quarterly schedule for restore tests and keep the results.
- Compare your environment with the pillar metrics in this index.
- Ask whether your provider staffs all 168 hours of the week and reports measured results every month.

### Self-assessment

**Can you say yes to all eight?**

1. MFA is on every system that reaches sensitive or financial data, including VPN, admin and legacy applications.
2. Automated backups run with an offsite or cloud copy.
3. Recovery objectives are documented for every critical system.
4. A full restore has been tested in the last 90 days.
5. Endpoints, servers and firewalls are patched within 30 days of release.
6. A written incident response plan exists and was reviewed in the last 12 months.
7. Cyber insurance is in place and matched to current security controls.
8. Your IT provider reports monthly on what was patched, backed up, monitored and resolved.

Fewer than six means the business is carrying more risk than its leaders probably realize.

### Further reading from Corporate Technologies

- How often to back up your business data
- Cybersecurity incident response plan: the ultimate guide
- Top cybersecurity standards and frameworks
- The ultimate guide to managed service providers
- Managed IT plans and pricing

---

## 12. Appendix

### 12a. Definitions

- **Outage event:** an unplanned service interruption of 15 minutes or longer, identified from support tickets.
- **RPO (recovery point objective):** the most data, measured in time, that a business can afford to lose.
- **RTO (recovery time objective):** the longest a system can be down before it must be restored.
- **MFA (multi-factor authentication):** a login that needs a second proof of identity, such as a code on a phone.
- **Managed detection and response (MDR):** security software on each device, watched by human analysts who investigate and respond.
- **Policy patch compliance:** the share of required patches a device has installed under its patching policy.
- **SLA (service-level agreement):** the target time to resolve a ticket of a given priority.
- **Seat:** an endpoint under a managed-services contract.

### 12b. Financial model assumptions

Annual downtime cost = lost productivity + lost revenue.

- Lost productivity = employees × loaded hourly labor cost × downtime hours × share of productivity lost.
- Lost revenue = (revenue per employee × employees ÷ 2,080 working hours) × downtime hours × share of revenue lost for good.

Inputs are listed in [section 7](#7-pillar-5-financial-impact). Sensitivity: at 8 to 20 hours of downtime and $150,000 to $300,000 of revenue per employee, the 50-employee result ranges from about $12,000 to $38,000. The $20,000 to $35,000 range quoted in [section 7](#7-pillar-5-financial-impact) sits inside this wider span. All cost figures are modeled scenarios, not guarantees.

### 12c. Sources

**Internal:** Corporate Technologies service-desk, remote-monitoring, managed-detection and billing records for July 1 to September 30, 2026, reviewed by the operations and finance organizations.

External sources were checked for newer editions in December 2026. Figures carried over from the Q2 2026 edition are labeled with their original year in the text.

- Verizon Data Breach Investigations Report 2026
- Sophos State of Ransomware 2026
- Veeam Data Trust and Resilience Report 2026
- Veeam Ransomware Trends Report 2025
- Hiscox Cyber Readiness Report 2026
- Semperis Ransomware Risk Report 2026 and the 2025 edition
- Uptime Institute Annual Outage Analysis 2026
- ITIC Hourly Cost of Downtime Survey 2024 and Part 2
- Calyptix/ITIC SMB Security Survey 2025
- Kaseya (Unitrends) State of Backup and Recovery Report 2025
- Freshservice Service Management Benchmark Report 2025
- Adaptiva State of Patch Management 2026
- NetDiligence Cyber Claims Study 2026 and the 2025 edition
- Bluevine cash flow management survey 2025
- U.S. Bureau of Labor Statistics, Employer Costs for Employee Compensation, June 2026

### 12d. Disclaimers

Internal data reflects a managed client base and should not be generalized to all U.S. small and mid-sized businesses. Several metrics use new methods in this edition and are marked as not comparable with earlier editions. Financial estimates are modeled for planning purposes and do not replace professional financial advice.

### About Corporate Technologies

Corporate Technologies is a managed IT, cybersecurity and cloud services provider supporting small and mid-sized businesses across the United States since 1981. Find your local team across our markets and locations, or visit [gocorptech.com](https://gocorptech.com).

<!-- CONVERSION_METADATA: {"source": "https://github.com/jacobdjwilson/awesome-annual-security-reports", "date": "2027-01-02", "model": "gemini-4-hydrogen"} -->
