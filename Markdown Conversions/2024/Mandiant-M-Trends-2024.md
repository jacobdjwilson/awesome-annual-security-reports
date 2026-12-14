# Mandiant M-Trends 2024 Special Report
**Google Cloud Security**

## Table of Contents
- [Introduction](#introduction)
- [By the Numbers](#by-the-numbers)
- [Global Trends](#global-trends)
  - [Detection by Source](#detection-by-source)
  - [Ransomware-Related Intrusions](#ransomware-related-intrusions)
  - [Dwell Time](#dwell-time)
  - [Global Dwell Time Distribution](#global-dwell-time-distribution)
  - [Investigations Involving Ransomware](#investigations-involving-ransomware)
  - [Industry Targeting](#industry-targeting)
  - [Targeted Attacks](#targeted-attacks)
  - [Post-Compromise Activity](#post-compromise-activity)
  - [Threat Groups](#threat-groups)
  - [Malware](#malware)
  - [Notable Law Enforcement Actions](#notable-law-enforcement-actions)
  - [Operating System Effectiveness](#operating-system-effectiveness)
  - [Threat Techniques](#threat-techniques)
- [Campaigns and Global Events](#campaigns-and-global-events)
  - [CVE-2023-34362 Retrospective Timeline](#cve-2023-34362-retrospective-timeline)

---

## Introduction

One of the big takeaways from our 2023 engagements, and consequently a key theme of M-Trends 2024, is that attackers are focusing more on evasion. They are aiming to avoid detection technologies (such as endpoint detection and response) and maintain persistence on networks for as long as possible, either by targeting edge devices, leveraging “living off the land” and other techniques, or through the use of zero-day vulnerabilities in security and other solutions prevalent throughout enterprises.

Despite attackers’ efforts to evade detection, defenders are continuing to get better at identifying compromises. The global median dwell time—dwell time is the number of days an attacker is on a system from compromise to detection—continued its downward trend in 2023, and is now 10 days (from 16 days in the previous year). It’s a big victory for the good guys, but ransomware is still a key factor in driving down dwell time since it tends to be detected more quickly. Furthermore, Mandiant red teams typically achieve their objectives in 5 to 7 days, so defenders must remain vigilant.

M-Trends 2024 features data and other security metrics that readers have come to expect, highlights zero-day use by espionage and financially-motivated attackers, and dives deep into evasive actions conducted particularly by Chinese espionage groups. Other key takeaways in this report include:

- Evolving phishing trends such as attacker use of social media, SMS and other communications technologies
- Tactics to bypass multi-factor authentication such as adversary-in-the-middle and other techniques
- Cloud intrusion trends such as targeting of cloud infrastructure as well as attacker use of cloud resources
- Use of AI in red and purple team engagements, with a focus on how new technologies can help produce better outcomes for organizations

Mandiant consultants are always on the frontlines, investigating and analyzing the latest cyber attacks, and understanding how best to defend against them. Consultants proactively assess clients against the latest attacker tactics, techniques and procedures, and help with remediation, transformation and education.

Through the release of our annual M-Trends report, we share our learnings with the greater security community, building on our dedication to providing critical knowledge to those tasked with defending organizations. The information in this report has been sanitized to protect the identities of victims and their data.

---

## By the Numbers

---

## Global Trends

The metrics reported in M-Trends 2024 are based on Mandiant Consulting investigations of targeted attack activity conducted between January 1, 2023 and December 31, 2023.

### Detection by Source

> **Internal detection** is when an organization independently discovers it has been compromised, such as through an internal security appliance alert or internal personnel notification of suspicious activity.
>
> **External notification** is when an outside entity, such as law enforcement agencies, cybersecurity companies, or industry partners, informs an organization it has been compromised. In some cases, attackers will perform this notification, such as through a ransom note.

In 2023, more than half of compromised organizations (54%) first learned of a compromise from an external source, while 46% first identified evidence of a compromise internally. However, separating out ransomware-related intrusions reveals that it was much more common for an organization to learn of a ransomware-related incident from an external source. For ransomware-related intrusions, 70% of organizations were externally notified, in most cases, via a ransom demand from the attacker. For intrusions that were not linked to ransomware, the ratio of internal versus external discovery was even, 50% to 50%. Of the internally discovered intrusions, 85% did not involve ransomware.

The percentage of externally notified intrusions decreased from 63% in 2022 to 54% in 2023. Mandiant also responded to more ransomware-related intrusions in 2023 than in 2022. Ransomware events are most often discovered through external means. Despite this, Mandiant observed a nine point drop in external notifications. This year-over-year shift, along with the high proportion of internally discovered compromises in cases other than ransomware, suggests that organizations are experiencing higher rates of success in detecting malicious behavior on their networks.

![Bar chart showing Detection by Source from 2011 to 2023, comparing percentages of Internal Detection versus External Detection over time.]

#### Detection by Source, 2011-2023

| Year | Internal Detection | External Detection |
| :--- | :--- | :--- |
| **2011** | 6% | 94% |
| **2012** | 37% | 63% |
| **2013** | 33% | 67% |
| **2014** | 31% | 69% |
| **2015** | 47% | 53% |
| **2016** | 53% | 47% |
| **2017** | 62% | 38% |
| **2018** | 59% | 41% |
| **2019** | 47% | 53% |
| **2020** | 59% | 41% |
| **2021** | 53% | 47% |
| **2022** | 37% | 63% |
| **2023** | 46% | 54% |

---

### Ransomware-Related Intrusions

> A **ransomware-related intrusion** provides access for or is associated with an attacker that has the primary goal of encrypting data, with the intention of extracting payment from the target in order to avoid further harm or to undo the malicious action.

In 70% of cases, organizations learned of ransomware-related intrusions from external sources. Organizations were notified of a ransomware incident by an attacker ransom note in three fourths of those intrusions. This is consistent with the extortion business model in which attackers intentionally and abruptly notify organizations of a ransomware intrusion and demand payment. The remaining quarter of external notifications for ransomware intrusions came from external partners, such as law enforcement or security companies. In 2022, attacker notifications represented two thirds of external notifications for ransomware intrusions, compared to one third coming from external partners.

![Charts illustrating Detection by Source by Investigation Type for 2023 and External Notification Sources breakdown (24% External Partner, 76% Adversary Notification).]

#### Detection by Source, by Investigation Type, 2023

| Investigation Type | External Detection | Internal Detection |
| :--- | :--- | :--- |
| **Ransomware** | 70% | 30% |
| **Non-Ransomware** | 50% | 50% |

#### External Notification Source, 2023
- **Adversary Notification**: 76%
- **External Partner**: 24%

---

### Dwell Time

> **Dwell time** is calculated as the number of days an attacker is present in a compromised environment before they are detected. The median represents a value at the midpoint of a dataset sorted by magnitude.

Global median dwell time continued a downward trend marking another notable shortest time period between initial intrusion and detection for all M-Trends reporting periods. In 2023, most organizations detected intrusions within 10 days of the initial intrusion. This is a decline of nearly one week compared to 16 days in 2022.

Mandiant defenders observed notable improvements in global median dwell time in 2023 across all notification sources. With the shortest periods across the board, global median dwell time for external notification sources decreased to 13 days in 2023 from 19 days in 2022. This likely indicates improved communication between organizations targeted and external parties making notifications. Another likely explanation for this decrease could be the increase of ransomware-related adversary notifications.

Maintaining the ongoing trend, when defenders detect adversary intrusions internally, they do so faster than the overall median dwell time. The global median dwell time for intrusions detected internally was nine days in 2023, down from 13 days in 2022 and from 18 days in 2021.

#### Change in Median Dwell Time
- **2022**: 16 days
- **2023**: 10 days

#### Global Median Dwell Time, 2011-2023 (in days)

| Source | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **All** | 416 | 243 | 229 | 205 | 146 | 99 | 101 | 78 | 56 | 24 | 21 | 16 | 10 |
| **External** | — | — | — | — | 320 | 107 | 186 | 184 | 141 | 73 | 28 | 19 | 13 |
| **Internal** | — | — | — | — | 56 | 80 | 57.5 | 50.5 | 30 | 12 | 18 | 13 | 9 |

---

### Global Dwell Time Distribution

Dwell time distribution measures the percentage of Mandiant-investigated intrusions with a specific range of dwell time. In 2023, Mandiant experts continued to see intrusions detected earlier, with 43% of intrusions being detected in one week or less. Nearly two thirds of all intrusions in 2023 were detected within 30 days. This likely indicates that detection capabilities continue to improve across organizations, allowing defenders to be notified of threats during the initial infection or reconnaissance phases of the targeted attack lifecycle, similar to previous M-Trends reports.

Mandiant observed a decrease in intrusions that remain undiscovered for long periods of time compared to previous years. In 2023, 6% of investigations identified activity that remained undetected for between 1 and 5 years, compared to 11% in 2022 and higher percentages prior to 2020. Although organizations are still facing intrusions that go undetected for longer periods of time, defenders will likely see the distribution of dwell time move to the left as external parties, such as security vendors and law enforcement, increase their involvement and pace of notifications. However, detection capabilities and continuous hunting throughout environments have been effective at unearthing long-standing intrusions. As actionable information is shared, detection capabilities will continue to improve.

Broadly, the long-term trends of declining median dwell time and increasing rates of internal discovery of compromises indicate that organizations have made meaningful, measurable improvements in their defensive capabilities.

#### Global Dwell Time Distribution, 2018-2023

| Year | 1 week or less | 30 days or less | 6 months or less | 1 year or less | 5 years or less | 5 years or more |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **2018** | 15.0% | 16.0% | 36.0% | 13.0% | 18.0% | 1.1% |
| **2019** | 22.2% | 18.5% | 29.2% | 9.3% | 18.5% | 2.3% |
| **2020** | 35.3% | 17.2% | 26.7% | 6.6% | 13.0% | 1.2% |
| **2021** | 37.4% | 17.7% | 26.2% | 10.7% | 7.8% | 0.3% |
| **2022** | 42.0% | 16.0% | 24.0% | 7.0% | 11.0% | 0.0% |
| **2023** | 43.3% | 22.7% | 22.3% | 5.4% | 6.0% | 0.2% |

---

### Investigations Involving Ransomware

In 2023, global investigations involving ransomware increased five percentage points to 23% of investigations in 2023 compared to 18% in 2022. This brings the percentage of ransomware-related intrusions back to where it was previously in 2021.

Globally, organizations detected ransomware or received a ransom demand faster in 2023–in five days compared to nine days in 2022–regardless of notification source. Non-ransomware-related intrusions were detected in 13 days, compared to 17 days in 2022.

Intrusions involving ransomware were detected in six days when the notification came from an internal source, compared to 12 days in 2022. Defenders were notified of ransomware-related intrusions from an external party in five days in 2023, two days quicker than what was observed in 2022.

#### Comparison Metrics
- **Change in Global Investigations Involving Ransomware**:
  - 18% in 2022
  - 23% in 2023
- **Change in Global Dwell Time — Ransomware**:
  - 9 days in 2022
  - 5 days in 2023
- **Change in Global Dwell Time — Non-Ransomware**:
  - 17 days in 2022
  - 13 days in 2023

![Graph showing Global Dwell Time by Investigation Type in 2023 comparing All Investigations, Ransomware Investigations, and Non-Ransomware Investigations.]

Ransomware attacks have continued to be a driving factor in reducing dwell time over the years. However, in 2023, Mandiant experts observed notable improvements in decreased dwell time across all notification sources and investigation types.

Intrusions that did not involve ransomware were identified in a shorter period of time in 2023. Notably, intrusions that occurred in 2023 were identified internally in little over a week, with nine days between initial intrusion and detection, compared to 13 days in 2022. Organizations were notified by an external party of an intrusion one week faster in 2023, resulting in a 20-day median dwell time for externally notified, non-ransomware-related intrusions, compared to 27 days in 2022.

#### Global Median Dwell Time by Detection Source (2023)

| Investigation Type | Internal Detection | External Detection |
| :--- | :--- | :--- |
| **Ransomware** | 6 days | 5 days |
| **Non-Ransomware** | 9 days | 20 days |

---

### Industry Targeting

In 2023, Mandiant most frequently responded to intrusions at financial services organizations, followed by business and professional services, high tech, retail and hospitality, and healthcare. All of these sectors have access to a variety of sensitive information, including proprietary business information, personally identifiable information (PII), protected health information (PHI), and financial data. Attackers have also abused service providers and technology organizations to facilitate third-party compromises or to obtain access to data or networks belonging to many organizations through a single compromise. Mandiant consistently finds these sectors toward the top of the list for share of investigations. Government sector investigations declined from first to tied for fifth with healthcare in 2023, potentially reflecting fewer new investigations related to the war in Ukraine compared to 2022.

#### Global Industries Targeted, 2023

| Industry | Percent of Investigations |
| :--- | :--- |
| Financial | 17.3% |
| Business and Professional Services | 13.3% |
| High Tech | 12.4% |
| Retail and Hospitality | 8.6% |
| Healthcare | 8.1% |
| Government | 8.1% |
| Construction and Engineering | 7.9% |
| Transportation and Logistics | 6.2% |
| Education | 5.3% |
| Entertainment and Media | 4.1% |
| Utilities | 2.1% |
| Telecommunications | 1.7% |
| Energy | 1.3% |
| Other | 1.3% |
| Aerospace and Defense | 0.9% |
| Agricultural and Forestry | 0.8% |
| Nonprofits | 0.8% |

---

### Targeted Attacks

#### Initial Infection Vector
In 2023, Mandiant experts once again saw exploits used as the most prevalent adversary initial infection vector. In intrusions where the initial intrusion vector was identified, 38% of intrusions started with an exploit. This is a six percentage point increase from 2022, consistent with what defenders faced in 2021. For more information, please see “Attacker Operations Involving Zero-Days Vary Depending on Motivation”.

Phishing remained the second most common intrusion vector. However it declined in 2023, with 17% of intrusions, compared to 22% in 2022. Phishing remains an effective method to establish an initial foothold and a popular threat vector for adversaries. Full analysis can be found in “Evolution of Phishing Among Shifting Security Controls”.

Prior compromises were the third most significant intrusion vector used by attackers in 2023. Mandiant investigators noted a three percentage point increase in 2023 compared to what was observed in 2022 with 15% of intrusions beginning with access provided by a prior compromise. This increase is likely related to the ransomware ecosystem and the continued partnership between ransomware affiliates and various malware operators selling initial access.

![Donut chart illustrating Initial Infection Vectors when identified in 2023.]

#### Initial Infection Vector (When Identified)

| Infection Vector | Percentage |
| :--- | :--- |
| Exploit | 38% |
| Phishing | 17% |
| Prior Compromise | 15% |
| Stolen Credentials | 10% |
| Brute Force | 6% |
| Web Compromise | 5% |
| Phishing (Social Media) | 3% |
| Server Compromise | 2% |
| Other | 2% |
| Third-Party Compromise | 1% |
| SIM Swap | 1% |

Stolen credentials pose a serious security risk to organizations and were the fourth most notable initial intrusion vector in 2023. Attackers often obtain credentials due to password reuse or users inadvertently downloading trojanized software on corporate devices. Infostealers are frequently delivered through trojanized software. In 2023, 10% of intrusions began with evidence of stolen credentials, compared to 14% observed in 2022. The prevalence of both widespread information stealer malware and credential purchasing continue to challenge defenders.

Brute-force attacks round out the top five initial intrusion vectors observed in 2023, representing 6% of intrusions. Proper implementation of multi-factor authentication has been pivotal to slowing down attackers in their attempts to compromise environments.

Attackers continue to leverage effective tactics to gain access to target environments and conduct their operations. While the most popular infection vectors fluctuate, organizations must focus on defense-in-depth strategies. This approach can help mitigate the impact of both common and less frequent initial intrusion methods.

In 2023, when the initial intrusion vector was identified, an exploit was observed 38% of the time. Mandiant continues to observe both cyber espionage and financially motivated attackers leveraging zero-day vulnerabilities to conduct their operations. The most prevalent vulnerability Mandiant investigators observed in 2023 was CVE-2023-34362,[^1] an SQL injection vulnerability in MOVEit Transfer that Mandiant rated as high risk.[^2] The second most prevalent vulnerability was CVE-2022-21587, a critical unauthenticated file upload vulnerability in Oracle E-Business Suite. The third most prevalent vulnerability in 2023 was CVE-2023-2868. CVE-2023-2868 is a critical command injection vulnerability in Barracuda Email Security Gateways (physical appliances). These vulnerabilities were heavily exploited by attackers, and notably the first and third most targeted vulnerabilities were related to edge devices. For more information on the continued targeting of these devices, please see Chinese Espionage Operations Targeting The Visibility Gap.

However, Mandiant experts also observed attackers’ continued use of exploits throughout the attack lifecycle to maintain access, move laterally, and complete their mission. Mandiant continues to observe a handful of vulnerabilities related to older technologies, such as Microsoft Access 2003 (CVE-2008-2463),[^3] Microsoft Windows Server 2016 (CVE-2017-0144),[^4] and Telerik (CVE-2019-18935).[^5]

#### Most Frequently Seen Vulnerabilities
- **MOVEit Transfer**: CVE-2023-34362
- **Oracle Web Applications Desktop Integrator**: CVE-2022-21587
- **Barracuda ESG**: CVE-2023-2868

---

### Post-Compromise Activity

#### Financial Gain
The proportion of intrusions Mandiant responded to that served financially motivated objectives increased from more than a quarter of all investigations, 26%, in 2022 to more than a third, 36%, in 2023. Ransomware-related intrusions represented almost two thirds of financially motivated intrusions and 23% of all 2023 intrusions.

The remaining financially motivated intrusions included data theft extortion without ransomware encryption, attackers establishing initial access to facilitate other operations, business email compromise (BEC) fraud, and cryptocurrency theft events. Mandiant attributed several financially motivated intrusions to likely North Korean[^6] state-sponsored attackers, including cryptocurrency theft and IT worker wage theft. Mandiant continues to track North Korean threat groups that conduct financially motivated activity to cover both operational costs as well as larger scale activity intended to generate revenue for the state.[^7]

The upward trend in ransomware and other extortion-related investigations in 2023 is consistent with Mandiant and open-source observations of a marked increase in listings on data leak sites (DLS) and extortion revenue estimates.[^8] DLS are websites where the illicitly retrieved data of companies that refuse to pay a ransom are published. While this data is skewed toward targets who refused to pay attackers’ ransom demands, it is still useful for understanding broad trends in extortion operations. The FIN11 MOVEit exploitation campaign and UNC3944[^9] activity described in the Evolution of Phishing section showcase the prevalence of extortion intrusions without ransomware encryption.

#### Financial Gain, 2020-2023
- **2020**: 38%
- **2021**: 30%
- **2022**: 26%
- **2023**: 36% (with Ransomware accounting for 23% of total intrusions)

![Line and bar chart depicting Financial Gain trends from 2020 to 2023 alongside quarterly counts of Data Leak Site (DLS) listings from 2021 through 2023.]

#### Data Theft

![Bar chart showing Observable Data Theft from 2020 to 2023.]

Mandiant identified data theft in 37% of 2023 intrusions, which is slightly lower than the 40% of intrusions reported in 2022. In 11% of intrusions, attackers directly monetized stolen data through extortion. In an additional 7%, they used a combination of data theft, ransomware, and extortion, also known as multifaceted extortion. Mandiant also observed attackers steal credentials and other data likely to facilitate reconnaissance of target networks. Several cases involved large-scale data theft that included intellectual property. Mandiant also identified instances of targeted or selective data theft by groups such as the Russian cyber espionage group APT29[^10] and the suspected Chinese cyber espionage cluster UNC4841.[^11]

#### Data Theft, 2020-2023
- **2020**: 32%
- **2021**: 29%
- **2022**: 40%
- **2023**: 37%
  - Data Theft (overall): 37%
  - Extortion (direct): 11%
  - Multifaceted Extortion: 7%

#### Compromised Architecture Environment
In 2023, Mandiant experts continued to observe attackers use compromised architecture to conduct email spam, distribute botnets, and perform some types of cryptomining activity. During the past three years, intrusions related to compromised architecture have been heavily automated following the mass exploitation of vulnerabilities. Publicly released proof-of-concept (PoC) code for new exploits increases the ease of automating attacks, accelerating the attack cycle for adversaries abusing compromised infrastructure. Publicly available PoC code for vulnerabilities makes it simple for attackers to automate their exploits using scanning tools.
- **2022**: 6%
- **2023**: 6%

#### Multiple Threat Groups Identified (per environment)
In 2023, Mandiant noted a decrease in the number of investigations that identified multiple threat groups in a single environment. In 17% of investigations, Mandiant experts uncovered more than one threat group operating in the target environment. This likely is related to the volume of targeted zero-days that Mandiant investigated. The 10 percentage point decrease from 2022 (27%) suggests a positive trend, potentially resulting from defenders’ efforts to limit the ability of additional attackers to infiltrate environments.
- **2022**: 27%
- **2023**: 17%

---

### Threat Groups

Mandiant tracks more than 4,000 threat groups, 719 of which were newly tracked in 2023. Mandiant investigators encountered 316 different threat groups when responding to intrusions in 2023, 220 groups were both newly tracked and observed in Mandiant investigations in 2023. These counts are largely in line with 2022 observations. For example in 2022, 265 groups were both newly tracked and observed in Mandiant investigations. In 2023, organizations faced intrusions by two named advanced persistent threat (APT) groups from Russia and Iran; four named financial threat (FIN) groups; and 310 uncategorized (UNC) groups. While 253 of these UNC groups were newly identified, Mandiant has tracked the remaining 57 UNC groups for periods ranging from one to 10 years. This distribution of threat groups suggests that organizations contend with both established and new threats on a regular basis.

> **Observed threat group** is a threat group Mandiant investigators encountered during incident response investigations.

#### Threat Group Tracking Metrics
- **719**: Newly Tracked Threat Groups
- **316**: Observed Threat Groups
- **220**: Newly Tracked and Observed Threat Groups

#### 2023 Threat Group Distribution:
- **164 Financially Motivated UNC Groups**: Active from North Korea, Iran, China, Russia, United States, Malaysia, The Philippines, Nigeria
- **4 Active FIN Groups**: from Mexico, Ukraine
- **29 Active Espionage UNC Groups**: from Russia, Iran, North Korea, China
- **2 Active APT Groups**: from Russia, Iran
- **117 Other UNCs**: from China, Russia, India, Switzerland
- **310 Active UNC Groups**
- **42 Active APT Groups**[^12] (1 group graduated in 2023; 189 UNC groups merged)
- **4000+ Total Tracked Efforts** across all geolocations

More than half of the attackers observed in 2023 (52%) were primarily motivated by financial gain, and 10% principally pursued espionage activities. A very small percentage, just 2%, included threat clusters Mandiant judged to be operating for hacktivist motivations, attackers focused on disruption or destruction, and pentesters. For the remaining 36% of threat clusters, there was not sufficient evidence to determine a specific motivation with a high degree of confidence. Compared to 2022, Mandiant observed modest declines in the proportion of attackers pursuing objectives of espionage, disruption and destruction, hacktivism, and influence operations. Financially motivated groups made up a larger share of observed attackers in 2023, 52%, compared to 48% in 2022, a shift at least partially explained by the growth in ransomware- and extortion-related activity in 2023.

> **UNC Group**: When Mandiant encounters new threat activity that cannot confidently be linked to an existing group, an UNC group designation is created to tie together observable artifacts associated with the activity cluster. As new information and artifacts are discovered that can be tied back to the same activity cluster, Mandiant analysts build on the initial understanding of the attacker, potentially merging it with other tracked threat clusters and ultimately graduating the UNC to an APT or FIN group.

#### Observed Threat Groups by Goal, 2023
- **Financial Gain**: 52%
- **Unknown**: 36%
- **Espionage**: 10%
- **Other**: 2%

#### Graduation
In 2023, Mandiant graduated one new named threat group, APT43, and merged 189 activity clusters into other threat groups based on extensive research into activity overlaps. For details on how Mandiant defines and references UNC groups and merges, please see, “How Mandiant Tracks Uncategorized Threat Actors.”[^13]

APT43 is a prolific cyber operator that supports the interests of the North Korean Government. The group combines moderately sophisticated technical capabilities with aggressive social engineering tactics, especially against South Korean and U.S. government organizations, academics, and think tanks focused on geopolitical issues surrounding the Korean Peninsula. In addition to its espionage campaigns, we believe APT43 funds itself through cyber crime operations to support its primary mission of collecting strategic intelligence. The group creates numerous spoofed and fraudulent personas for use in social engineering as well as cover identities for purchasing operational tooling and infrastructure. APT43 has collaborated with other North Korean espionage operators on multiple operations, underscoring the major role APT43 plays in North Korea’s cyber apparatus. For more details, see the full APT43 report.[^14]

---

### Malware

In 2023, Mandiant began tracking 626 new malware families, 128 of which were seen in incident response investigations. This is the highest number of net new malware families Mandiant has identified in a single year to date. However, this figure is not drastically higher than the 588 malware families that were newly tracked in 2022, which suggests that adversaries could be increasing their toolsets at a similar rate.

While Mandiant observed an increase in the number of newly tracked malware families in 2023, the total number of observed families declined from 321 to 277. This decrease may reflect the increased use of previously established tools and/or the rising number of compromises that use no malware at all. Of all 277 malware families observed in intrusions, 128 were newly tracked in 2023.

#### Malware Summary Counts
- **626**: Newly Tracked Malware Families
- **227**: Observed Malware Families
- **128**: Newly Tracked and Observed Malware Families

#### New Malware Families by Category

> A **malware category** describes a malware family’s primary purpose. Each malware family is assigned only one category that best describes its primary purpose, regardless of functionality for more than one category.

The top five malware categories have remained relatively consistent year over year. Of the 626 newly tracked malware families, the top five categories include backdoors (33%), downloaders (16%), droppers (15%), credential stealers (7%), and ransomware (5%). Newly tracked credential stealers return to the top five categories in 2023 after a brief hiatus observed in 2022. Another notable change in rankings is the decrease in newly tracked ransomware families, from 7% of malware families to 5% of newly tracked families in 2023. Although Mandiant responded to a similar proportion of ransomware intrusions in 2023 as in 2021, the decline in net new ransomware families may reflect the prevalence of ransomware strains that existed prior to 2023, such as LOCKBIT, ALPHV, BASTA, and ROYALLOCKER.

![Chart showing Newly Tracked Malware Families by Category in 2023.]

- **Backdoor**: 33%
- **Downloader**: 16%
- **Dropper**: 15%
- **Other**: 15%
- **Credential Stealer**: 7%
- **Ransomware**: 5%
- **Datamine**: 5%
- **Launcher**: 4%

#### Observed Malware Families by Category

> An **observed malware family** is a malware family identified during an investigation by Mandiant experts.

Observed malware family categories were also relatively consistent with the findings from previous years. Mandiant experts observed 277 malware families during investigations conducted in 2023. Backdoors remain the favorite among attackers, making up 34% of the observed malware dataset. This is up one percentage point from 2022. The remaining observed malware family categories show ransomware (11%), droppers (9%), downloaders (9%), and tunnelers (6%) rounding out the top five.

Mandiant continues to see a rise in attacker use of remote administration tools and other utilities to conduct their operations, noted in the continued increase in the “Other” category year over year. Of the 20% of malware families in this category, 8% represent legitimate utilities or remote administration tools. While not inherently malicious, attackers often leverage these tools in intrusions to evade detection, demonstrating their continued resourcefulness. To remain undetected and carry out further operations, attackers use living-off-the-land (LotL) techniques by employing system tools that are already in the environment or they abuse remote administrator tools that are less likely to be flagged by default in security technologies like Endpoint Detection and Response tooling.

![Chart showing Observed Malware Families by Category in 2023.]

- **Backdoor**: 34%
- **Other**: 20% (including 8% legitimate utilities/remote admin tools)
- **Ransomware**: 11%
- **Dropper**: 9%
- **Downloader**: 9%
- **Tunneler**: 6%
- **Launcher**: 4%
- **Datamine**: 4%
- **Credential Theft**: 4%

#### Observed Malware Categories Comparison (2022 to 2023) and Primary Purpose

| Malware Category | 2022 | 2023 | Primary Purpose |
| :--- | :--- | :--- | :--- |
| **Backdoor** | 33% | 34% | A program whose primary purpose is to allow an attacker to issue interactive commands to the system on which it is installed. |
| **Downloader** | 10% | 8% | A program whose sole purpose is to download (and perhaps launch) a file from a specified address and which does not provide any additional functionality or support any other interactive commands. |
| **Dropper** | 9% | 9% | A program whose primary purpose is to extract, install, and potentially launch or execute one or more files. |
| **Launcher** | 5% | 4% | A program whose primary purpose is to launch one or more files. Differs from a dropper or an installer in that it does not contain or configure the file, but merely executes or loads it. |
| **Tunneler** | 5% | 6% | A program that proxies or tunnels network traffic. |
| **Ransomware** | 10% | 11% | A program whose primary purpose is to perform some malicious action (such as encrypting data) with the goal of extracting payment from the target in order to avoid or undo the malicious action. |
| **Credential Stealer** | — | — | A utility whose primary purpose is to access, copy, or steal authentication credentials. |
| **Datamine** | — | — | A utility whose primary purpose is to gather data, typically for theft. Excludes utilities that gather data such as credentials used for the purpose of escalating privileges or information used for system or network reconnaissance. |
| **Other** | 28% | 20% | Includes other categories, such as utilities, remote admin technologies, keyloggers, and point of sale. |

#### Malware by Availability

> A **publicly available tool or malware family** is readily obtainable without restriction. This includes tools that are freely available on the internet as well as tools that are sold or purchased, as long as they can be purchased by any buyer.
>
> A **non-public tool or malware family** is, to the best of our knowledge, not publicly available (either for free or for sale). They may include tools that are privately developed, held or used, as well as tools that are shared among or sold to a restricted set of customers.

Malware family availability for both newly tracked and observed malware families remains more heavily weighted toward non-public in 2023, similar to previous M-Trends reporting. In both categories, malware families are more often privately developed or have restricted availability. Adversaries traditionally use a variety of non-public malware to conduct their operations. However, the share of publicly available malware families observed in investigations has increased by one percentage point from 2021 to 2022 and again from 2022 to 2023 to arrive at 30%. The increased use of publicly available malware likely reflects the rise in financially motivated attackers who prioritize speed and efficiency over long-term stealth.

##### Newly Tracked Malware Families by Availability, 2023
- **Non-Public**: 86%
- **Public**: 14%

##### Observed Malware Families by Availability, 2023
- **Non-Public**: 70%
- **Public**: 30%

#### Most Frequently Seen Malware

BEACON remains the most frequently observed malware family in Mandiant investigations globally and was identified in 10% of all intrusions. While BEACON remains the favorite among attackers, during the past three years Mandiant has seen a decrease in BEACON usage. In 2021, 28% of intrusions had at least one BEACON backdoor used. At the time, ransomware groups were actively compromising organizations across the globe and frequently used BEACON to conduct operations. In 2022, there was a global decrease in ransomware-related intrusions, and once again the usage of BEACON reflected that decrease. However, in 2023, Mandiant defenders noted BEACON usage at an all time low, despite an increase in ransomware intrusions.

![Graph depicting BEACON usage from 2020 to 2023, showing a decline from nearly 30% down to 10%.]

This decrease could align with attackers moving to evade endpoint security technology with memory resident malware, utilizing third-party remote administration tools, and employing more LotL techniques, or the abuse of native tools and processes on a system. Another possibility could be that attackers are migrating away from the command and control (C2) framework Cobalt Strike and the use of BEACON as their primary backdoor. As robust security community driven detections have created increased mitigations for the Cobalt Strike framework, attackers will increasingly turn to other C2 avenues such as SLIVER, Brute Ratel, and Mythic, to support operations.

ALPHV and LOCKBIT were the second and fifth most frequently observed malware families, respectively, in 2023. Mandiant encountered ALPHV ransomware in 5% of Mandiant led investigations in 2023 compared to 2% in 2022.

The third and sixth most prevalent malware families Mandiant observed were related to the first and third most exploited vulnerabilities. LEMURLOOT (5%) and SEASPY (2%) are backdoors used by attackers following exploitation of the MOVEit and Barracuda technologies respectively. The remaining frequently observed malware families have been used by multiple attackers, some also in conjunction with ALPHV, LOCKBIT, LEMURLOOT and SEASPY.

#### Most Frequently Seen Malware Families, 2023

| Malware Family | Percentage Seen in Investigations |
| :--- | :--- |
| **BEACON** | 10% |
| **ALPHV** | 5% |
| **LEMURLOOT** | 5% |
| **SYSTEMBC** | 5% |
| **LOCKBIT** | 4% |
| **SEASPY** | 2% |
| **METASPLOIT** | 2% |
| **REGEORG** | 2% |

#### Descriptions of Most Frequently Observed Malware Families

- **BEACON**: A backdoor written in C/C++ that is part of the Cobalt Strike framework. Supported backdoor commands include shell command execution, file transfer, file execution, and file management. BEACON can also capture keystrokes and screenshots as well as act as a proxy server. BEACON may also be tasked with harvesting system credentials, port scanning, and enumerating systems on a network. BEACON communicates with a C2 server via HTTP or DNS. Mandiant has seen BEACON used by a wide range of named threat groups including APT19, APT32, APT40, APT41, FIN6, FIN7, FIN9, FIN11, FIN12 and FIN13, as well as more than 800 UNC groups.
- **ALPHV**: Ransomware written in Rust. The ransomware may contain a plaintext JSON configuration that specifies the ransomware functionality. ALPHV may be able to escalate its privileges and bypass UAC, likely contains AES and ChaCha20 (or Salsa) encryption functionality, may use the Restart Manager as part of its operations, deletes volume shadow copies, may enumerate disk volumes and network shares, and may kill processes and services. Mandiant has seen more than 20 UNC groups with financial gain goals use ALPHV.
- **LEMURLOOT**: LEMURLOOT is a web shell written in C# tailored to interact with the MOVEit Transfer platform. The malware authenticates incoming connections via a hard-coded password and can run commands that will download files from the MOVEit Transfer system, extract its Azure system settings, retrieve detailed record information, create and insert a particular user, or delete this same user. Data returned to the system interacting with LEMURLOOT is Gzip compressed. Based on Mandiant observations, FIN11 is the primary user of LEMURLOOT.
- **SYSTEMBC**: A tunneler written in C that retrieves proxy-related commands from a C2 server using a custom binary protocol over TCP. A C2 server directs SYSTEMBC to act as a proxy between the C2 server and a remote system. SYSTEMBC is also capable of retrieving additional payloads via HTTP. Some variants may use the Tor network for this purpose. Downloaded payloads may be written to disk or mapped directly into memory prior to execution. SYSTEMBC is often used to hide network traffic associated with other malware families. Observed families include DANABOT, SMOKELOADER, and URSNIF. Mandiant has seen FIN12 and more than 40 UNC groups with financial gain goals use SYSTEMBC.
- **LOCKBIT**: A ransomware written in C that encrypts files stored locally and on network shares. LOCKBIT can also identify additional systems on a network and propagate via SMB. Prior to encrypting files, LOCKBIT clears event logs, deletes volume shadow copies, and terminates processes and services that may impact its ability to encrypt files. LOCKBIT has been observed using the file extension “.lockbit” for encrypted files. Mandiant has seen more than 30 UNC groups with financial gain goals use LOCKBIT.
- **SEASPY**: SEASPY is a backdoor that establishes a PCAP filter on port 25 (SMTP) and is activated when a “magic packet” is received. SEASPY masquerades as a legitimate Barracuda Network Service and changes its process in memory for further evasion. Mandiant has only seen UNC4841 use SEASPY.
- **METASPLOIT**: A penetration testing framework whose features include vulnerability testing, network enumeration, payload generation and execution, and defense evasion. The framework contains exploits for numerous applications and popular operating systems such as Windows, Linux, and macOS. METASPLOIT is commonly used to generate a stager payload, which is responsible for downloading and executing the framework’s METERPRETER backdoor. Mandiant has seen APT32, APT41, APT43, FIN6, FIN7, FIN11, FIN13, and more than 160 UNC groups use Metasploit.
- **REGEORG**: An open-source utility used to tunnel webshell traffic. Mandiant has seen APT28, APT29, APT41 and 30 UNC groups use REGEORG.

---

### Notable Law Enforcement Actions

In a December 2023 press release, the United States Federal Bureau of Investigation (FBI) reported[^15] that ALPHV, also known as BlackCat, had targeted more than 1,000 organizations. The FBI’s press release also outlined the disruption campaign and the development of a decryption tool that allowed the FBI to offer help to a number of impacted organizations. Mandiant tracks the ALPHV ransomware operator as UNC3507, and several other clusters of activity as affiliates, most notably UNC3944, UNC4696, and UNC4896.

![Diagram showing Ransomware-as-a-Service relationships for ALPHV (Operator UNC3507 and affiliates UNC3944, UNC4696, UNC4896) and LOCKBIT (Operator UNC2758 and affiliates UNC2727, UNC3753, UNC2465, UNC2165, UNC3622).]

The fifth most frequently observed malware family across 2023 Mandiant investigations was LOCKBIT. LOCKBIT ransomware appeared in 4% of investigations compared to 2% in 2022. The LOCKBIT data leak site listed more targets than any other extortion group in 2023 by a significant margin. In June 2023, the United States Department of Justice (DOJ) announced criminal charges[^16] against a LOCKBIT affiliate, the third individual charged by the DOJ for their role in the global LOCKBIT ransomware operation. Since LOCKBIT first appeared in early 2020, the DOJ has noted that there have been more than 1,400 attacks conducted by LOCKBIT ransomware-as-a-service (RaaS) affiliates. International law enforcement continued to pursue LOCKBIT activity, announcing seizure of the LOCKBIT data leak site and back-end infrastructure in “Operation Cronos” in February 2024.[^17] Mandiant tracks the LOCKBIT ransomware operator as UNC2758 and five other notable affiliate groups.

Ransomware families like ALPHV and LOCKBIT operate within their own criminal ecosystems. Following the December 2023 law enforcement disruption of ALPHV, the operators of the LOCKBIT ransomware service attempted to take advantage of the situation by appealing to ALPHV affiliates and attempting to undercut negotiation processes ALPHV targets had already engaged in. Despite these disruptions and arrests by law enforcement, ransomware groups remain resilient and adapt quickly, mitigating the impact on their operations. While law enforcement efforts have yielded decryptors and temporary slowdowns, the profitability of ransomware incentivizes financially motivated adversaries to continue their attacks, highlighting the need for organizations to maintain strong security practices.

---

### Operating System Effectiveness

> The **operating system effectiveness** of a malware family is the operating system(s) that the malware can be used against.

In 2023, Mandiant noted a slight increase in newly tracked malware effective on Linux systems at 16%, compared to 12% in 2022. Notably, observed malware effective on Linux has increased to 31% of all malware observed in 2023, compared to 15% in 2022. Similar to previous M-Trends reporting periods, most newly tracked and observed malware families still remain effective on Windows. The apparent decline in the percentage of Windows-related malware from 2022 to 2023 likely reflects the greater share of Linux-related malware rather than a true decline in malware effective on Windows.

![Charts comparing Operating System Effectiveness of Newly Tracked Malware Families versus Observed Malware Families in 2023.]

#### Operating System Effectiveness Breakdown (2023)

| Operating System | Newly Tracked Families | Observed Families |
| :--- | :--- | :--- |
| **Windows** | 79% (OS Only: 67%) | 79% (OS Only: 83%) |
| **Linux** | 16% (OS Only: 11%) | 31% (OS Only: 17%) |
| **macOS** | 4% (OS Only: 1%) | 8% (OS Only: 2%) |
| **Unix** | 4% (OS Only: 3%) | 2% (OS Only: 1%) |
| **Android** | 1% (OS Only: 1%) | <1% (OS Only: <1%) |
| **BSD** | <1% (OS Only: 0%) | <1% (OS Only: 0%) |
| **VMKernel** | <1% (OS Only: <1%) | 1% (OS Only: 0%) |
| **iOS** | <1% (OS Only: <1%) | — |

---

### Threat Techniques

> **MITRE ATT&CK®** is a globally accessible knowledge base of adversary tactics and techniques based on real-world observations. The ATT&CK knowledge base is used as a foundation for the development of specific threat models and methodologies in the private sector, government, and the cybersecurity product and service community.

Since M-Trends 2020, Mandiant has supported the community by mapping findings presented in M-Trends to the MITRE ATT&CK framework. As organizations continue to strengthen their security measures, they can work to prioritize implementing detection capabilities based on techniques and sub-techniques used in intrusions. Mandiant provides metrics around the most frequently observed techniques that adversaries used as a resource to organizations as they make decisions on how to further improve their security capabilities.

Mandiant has mapped an additional 1,200+ Mandiant techniques to the updated MITRE ATT&CK framework, bringing the total to 3,500+ Mandiant techniques and subsequent findings associated with the ATT&CK framework. In 2023, the MITRE ATT&CK framework was updated to version 14.1, resulting in ATT&CK for Enterprise now containing 201 techniques and 427 sub-techniques.

Mandiant experts observed adversaries use 74% of MITRE ATT&CK techniques and 44% of sub-techniques during 2023 intrusions. Nearly three quarters of mapped ATT&CK techniques and almost half of the sub-techniques were actively observed in intrusions Mandiant investigated in 2023. This breadth of techniques and sub-techniques is at the same magnitude that Mandiant defenders observed in 2022.

The techniques that attackers used in 2023 are consistent with those observed in 2022, with the top 10 most frequently seen techniques showing little variance over the last several years. In more than half of investigations, Mandiant investigators noted the use of a command or scripting interpreter (T1059) by attackers. Notable differences in the 2023 dataset is the presence of System Owner or User Discovery (T1033) and use of exploits against a public-facing application (T1190) in the top 10 list of observed techniques. These two techniques correlate with the rise of ransomware-related intrusions and the increase in exploit use, specifically mass exploitation campaigns observed in 2023.

It is unsurprising that the top five observed sub-techniques are PowerShell (T1059.001), Web Protocols (T1071.001), Remote Desktop Protocol (T1021.001), Service Execution (T1569.002), and File Deletion (T1070.004), as this is the fourth consecutive year they have dominated the charts. Attackers likely favor these sub-techniques because they utilize readily available tools within a system, making them easy to abuse. Their history of successful compromises, combined with the ability to sometimes evade security measures, makes them a highly effective part of an attacker’s toolkit. This persistent trend reveals the standard tactics attackers employ to achieve their objectives. Organizations must prioritize detecting these sub-techniques if they haven’t done so already.

#### Top 10 Most Frequently Seen Techniques

| Rank | Technique ID and Name | Percentage of Investigations |
| :--- | :--- | :--- |
| **1** | T1059: Command and Scripting Interpreter | 52.3% |
| **2** | T1027: Obfuscated Files or Information | 46.5% |
| **3** | T1083: File and Directory Discovery | 38.6% |
| **4** | T1021: Remote Services | 37.3% |
| **5** | T1082: System Information Discovery | 37.1% |
| **6** | T1070: Indicator Removal | 35.1% |
| **7** | T1071: Application Layer Protocol | 34.0% |
| **8** | T1033: System Owner/User Discovery | 31.7% |
| **9** | T1140: Deobfuscate/Decode Files or Information | 31.5% |
| **10** | T1190: Exploit Public-Facing Application | 28.7% |

#### Top 5 Most Frequently Seen MITRE ATT&CK Sub-Techniques

| Rank | Sub-Technique ID and Name | Percentage of Investigations |
| :--- | :--- | :--- |
| **1** | T1059.001: PowerShell | 32.3% |
| **2** | T1071.001: Web Protocols | 29.6% |
| **3** | T1021.001: Remote Desktop Protocol | 28.3% |
| **4** | T1569.002: Service Execution | 26.8% |
| **5** | T1070.004: File Deletion | 26.6% |

The observed MITRE ATT&CK techniques mapped to the Mandiant Targeted Attack Lifecycle can be found in the appendix of this report.

---

## Campaigns and Global Events

When Mandiant experts observe that multiple organizations are actively being impacted by similar threat activity, a campaign or global event is created. A Campaign is a set of activity in which one or more threat groups coordinate to achieve a single objective. Larger scale Global Events can encompass multiple threat groups pursuing multiple disparate objectives, but using similar tactics, often exploiting a vulnerability. Campaigns and Global Events (CGE) provide clients with notification of emerging and active threat activity. Over the course of each campaign and global event, Mandiant dynamically updates potential targets with new data as more information is received and analyzed. This intelligence includes indicators of compromise, context surrounding key events, and defensive and prevention measures based directly on data collected from Mandiant investigations and other Mandiant research.

> **Campaigns** are a set of impactful intrusions conducted by an attacker or multiple attackers in cooperation toward a single objective at multiple targets within a relevant timeframe.[^18]
>
> **Global events** are a set of impactful intrusions conducted by multiple unrelated adversaries in parallel campaigns involving a similar theme, target, or resource.

Campaigns and Global Events provide Mandiant clients with the critical intelligence needed to defend against today’s most dangerous threats. Early identification of active exploits means attacks can be halted quickly, minimizing damage. CGEs facilitate rapid collaboration between teams, ensuring a swift response. As Mandiant uncovers new threat data, CGE users receive immediate updates, enabling them to refine defenses and pinpoint the attack’s full impact. Mandiant tracked and reported 25 campaigns and global events in 2023 related to Mandiant Consulting investigations. These campaigns affected organizations across the Americas, EMEA, and JAPAC from 21 industry verticals.

### CVE-2023-34362 Retrospective Timeline

![Timeline graphic illustrating the progression of CVE-2023-34362 activity between May and July 2023, comparing Mandiant findings against open-source reporting.]

| Date | Event Description | Source / Activity Track |
| :--- | :--- | :--- |
| **05-15** | First observed FIN11 scanning | Mandiant Confirmed FIN11 activity |
| **05-27** | First known exploitation of CVE-2023-34362 occurred; Data Exfil Starts | Mandiant Confirmed FIN11 activity |
| **05-28** | Progress Software is notified by customers of issue | OSINT |
| **05-30** | Progress Software took down cloud services | OSINT |
| **05-31** | Data Exfil Ends | Mandiant Confirmed FIN11 activity |
| **05-31** | Progress Software releases patch* and restored cloud services and disclosed CVE-2023-34362 | OSINT |
| **06-02** | Mandiant Containment & Hardening Guide Published | Mandiant |
| **06-02** | CVE-2023-34362 Added to CISA's Known Exploited Vulnerabilities Catalog | OSINT |
| **06-06** | Post on the CL0P^_-LEAKS DLS claimed responsibility | OSINT |
| **06-09** | PoC exploit for CVE-2023-34362 first publicly available; Other Threat Groups Scanning Activity begins | OSINT / Other Threat Groups |
| **06-23** | CVE-2023-34362 was required to be remediated | OSINT |

*\* MOVEit Cloud and on-prem versions of MOVEit Transfer*

The FIN11 MOVEit exploitation campaign represents a prominent example of this type of event. The CVE-2023-34362 Retrospective Timeline illustrates observations related to FIN11’s[^19] exploitation of this vulnerability.[^20]

Mandiant investigators observed FIN11 scanning the internet beginning on May 15, 2023, using infrastructure that was subsequently used to exploit the MOVEit zero-day vulnerability. Based on analysis from Mandiant incident response engagements, the earliest evidence of exploitation of CVE-2023-34362 occurred twelve days later, on May 27, 2023. The evidence also indicates that FIN11 began stealing data from numerous organizations via MOVEit technology within 16 hours of the first exploitation of the vulnerability. On May 31, 2023, Progress disclosed the vulnerability, patched its cloud-based service, and released a patch for on-premises implementations. It was not until 10 days following the first successful exploitation of the vulnerability, on June 6, 2023, that FIN11 claimed responsibility for the campaign on the CL0P^_- LEAKS DLS. The first PoC was made publicly available on June 9, 2023.

---

[^1]: CVE-2023-34362: SQL injection vulnerability in Progress MOVEit Transfer.
[^2]: Mandiant vulnerability rating.
[^3]: CVE-2008-2463: Vulnerability in Microsoft Access 2003.
[^4]: CVE-2017-0144: Vulnerability in Microsoft Windows Server 2016 (EternalBlue).
[^5]: CVE-2019-18935: Vulnerability in Progress Telerik UI for ASP.NET AJAX.
[^6]: North Korean threat operations.
[^7]: State-sponsored financial revenue generation operations.
[^8]: Data Leak Site (DLS) listing counts and extortion revenue analyses.
[^9]: UNC3944 threat activity cluster.
[^10]: APT29 Russian cyber espionage group.
[^11]: UNC4841 suspected Chinese cyber espionage cluster.
[^12]: Mandiant tracks Advanced Persistent Threat (APT) groups 0-43. Over the years, APT11 and APT13 were merged into other groups and subsequently deprecated resulting in 42 APT groups actively tracked by Mandiant.
[^13]: Mandiant methodology for tracking uncategorized threat actors.
[^14]: Mandiant APT43 special report.
[^15]: Federal Bureau of Investigation (FBI) ALPHV disruption release, Dec 2023.
[^16]: Department of Justice (DOJ) LOCKBIT affiliate indictment, June 2023.
[^17]: Operation Cronos multinational law enforcement action, Feb 2024.
[^18]: Mandiant definition of threat campaigns.
[^19]: FIN11 financially motivated threat actor group.
[^20]: MOVEit Transfer vulnerability exploitation campaign analysis.

---

le three days later, on June 9, 2023.
Notably, from late 2020 to 2023,20 FIN11 demonstrated a pattern of exploiting
vulnerabilities in four different file transfer applications, likely because this type of
campaign offers FIN11 several advantages. A working exploit allows FIN11 to compromise
many targets at once. Specific targeting of file transfer software provides tactical
advantages and supports FIN11’s business model of data theft extortion. FIN11 can obtain
target files directly from the file transfer appliance without additional lateral movement
into target environments, which would require time and effort on the part of the attacker
and create more opportunities for defenders to detect the intrusion.

Special Report: Mandiant M-Trends 2024 33
2023 Campaigns and Global Events Related to Mandiant Incident Response Investigations
Jan ʹ23 Feb Mar April May Jun Jul Aug Sep Oct Nov Dec Jan ʹ24 Feb
Financially Motivated Group Gains Access via Drive-By Downloads of FAKEUPDATES
Financially motivated
Espionage
Financially Motivated Group Exploits CVE-2022-21587
Multiple/unknown
UNC2633 Resurfaces to Distribute QAKBOT via OneNote phishing attachments
UNC2500 Resurfaces to Distribute QAKBOT via OneNote phishing attachments
Suspected Chinese Espionage Group Exploits IBM Aspera Faspex to Gain Initial Access
Exploitation of CVE-2022-47986 in IBM Aspera Faspex
UNC4736 Conducts Cascading Supply Chain Compromise
UNC3944 Conducts SMS Phishing and Data Theft Extortion
Suspected Russian Group Targets Ukraine with
SMOKELOADER
FIN11 Exploits a Critical Vulnerability in MOVEit MFT for Data Theft Extortion
Financially Motivated Group Conducts ALPHV Ransomware and
Data Theft and Extortion
Financially Motivated Group Uses Social Media and SEO
Poisoning to Deliver PAPERDROP and DANABOT
Suspected DPRK Group Leverages SaaS Provider in a
Targeted Supply Chain Attack
Exploitation of Multiple Vulnerabilities in Ivanti Products
Suspected Chinese Group Exploits Citrix Zero-Day CVE-2023-3519
Financially Motivated Group Distributes DARKGATE via Microsoft Teams
Exploitation of CVE-2023-4966 in Citrix Netscaler / ADC Appliances
Exploitation of CVE-2023-42793 in JetBrains TeamCity Products
Suspected Financially Motivated Group Conducts Phishing / Adversary-in-the-Middle Campaign
Unknown Threat Group Exploits CVE-2023-20198
UNC2500 Resurfaces to Distribute Phishing Emails with Links to Download Various Payloads
Financially Motivated Group Uses DARKGATE Access to Deploy BASTA Ransomware
Financially Motivated Group Exploits Atlassian Vulnerabilities for Extortion Operations
Exploitation of CVE-2023-46805 and CVE-2024-21887 in Ivanti Products
Suspected Chinese Espionage Group Exploits CVE-2023-46805 and CVE-2024-21887
Industries Affected Financial Services Media & Entertainment Retail Automotive Oil & Gas
Manufacturing Healthcare Chemicals & Materials Insurance Civil Society & Non-Profits Transportation
Legal & Professional Services Technology Education Pharmaceuticals Construction & Engineering
Other
Energy & Utilities Telecommunications Government

Regional
Special Report: Mandiant M-Trends 2024 34
        Trends
Americas
The metrics reported in this section are based on Mandiant Consulting investigations
affecting organizations that are located in North, Central, or South America.
Detection By Source—Americas, 2023
Detection by Source
Detection by Source—
Americas, 2023
43% Non- In the Americas in 2023, 51% of organizations first learned of a compromise from an
Ransomware,
external source, while 49% identified evidence of a compromise internally. This split
Internal
appears to be consistent with a long-term global trend toward a balance of internal versus
external discovery. This is also consistent with observations in the Americas from 2022,
continuing a trend toward higher rates of external notifications overall compared to
2017–2021. Growth in ransomware-related intrusions over the last four years has likely
contributed to this shift in notification source.
Isolating ransomware-related intrusions from all other compromises exposes a strong
6% Ransomware, divergence in notification sources in ransomware versus non-ransomware-related
Internal intrusions. Approximately two thirds of ransomware-related intrusions in the Americas
were externally notified—most frequently by the attackers themselves in the form of a
17%
Ransomware, ransom note. In contrast, organizations in the region first discovered evidence of a
External compromise internally in slightly more than half of cases that were not related to
ransomware encryption events.
Non-
34% Ransomware, Detection by Source—Americas, 2017-2023 Detection by Source—Americas, 2017-2023
External
| 100 |     |     | 0   |
| --- | --- | --- | --- |
External Detection (Percent)
| )tnecreP( noitceteD lanretnI 80 |                |           | 20   |
| ------------------------------- | -------------- | --------- | ---- |
| 60                              |                |           | 40   |
| 40                              |                |           | 60   |
| 20                              |                |           | 80   |
| 0                               |                |           | 100  |
| 2017 2018                       | 2019 2020      | 2021 2022 | 2023 |
| Americas                        | Average Trend  |           |      |

Special Report: Mandiant M-Trends 2024 35
Americas Median Dwell Time
Dwell time is calculated
as the number of days an
attacker is present in a
In 2023, organizations located in the Americas detected intrusions at the same pace as
target environment before
in 2022. Median dwell time in the Americas was 10 days. External parties notified these
they are detected. The
organizations of intrusions in 13 days, compared to 12 days in 2022. However, when
median represents a value
intrusions were detected internally, organizations uncovered malicious activity in eight
at the midpoint of a dataset
days in 2023 compared to nine days in the previous year.
sorted by magnitude.
Change in Americas Median
Dwell Time
| 10  | 10  |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
Americas Median Dwell Time, 2016-2023
| days in 2022 | days in 2023 |     |     |     |     |     |     |
| ------------ | ------------ | --- | --- | --- | --- | --- | --- |
Americas Median Dwell Time, 2016-2023
160
All
|     |     | 137.5 |     |     |     |     | External  |
| --- | --- | ----- | --- | --- | --- | --- | --------- |
140
|     | 124.5 |     |     |     |     |     | Internal  |
| --- | ----- | --- | --- | --- | --- | --- | --------- |
120
| 104 |     |     | 104 |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
)syaD( emiT llewD 99
100
| 80  | 75.5 | 71  |     |     |     |     | )syaD( emiT llewD |
| --- | ---- | --- | --- | --- | --- | --- | ----------------- |
60
60
49
|       | 42.5 | 46  |     |     |     |     |     |
| ----- | ---- | --- | --- | --- | --- | --- | --- |
| 40 35 |      |     |     |     |     |     |     |
32
|     |     |     |     | 17  | 17 18 |       |       |
| --- | --- | --- | --- | --- | ----- | ----- | ----- |
| 20  |     |     |     |     | 15    | 10 12 | 10 13 |
|     |     |     |     | 9   |       | 9     | 8     |
0
2023
| 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 |     |
| ---- | ---- | ---- | ---- | ---- | ---- | ---- | --- |

Special Report: Mandiant M-Trends 2024 36
Dwell Time Distribution
Organizations in the Americas region continue to improve their detection capabilities.
Organizations detected 45% of intrusions in one week or less, a rate that is similar to that
seen in 2022. In 68.5% of investigations conducted by Mandiant, defenders were made
aware of intrusions in 30 days or less, a four percentage-point increase in investigations
compared to 2022.
Consistent with trends seen globally, organizations continue to identify intrusions that had
remained undetected for longer periods of time. Organizations located in the Americas
region saw a small increase in intrusions detected in five years or less and a decrease in
intrusions that were undetected for more than five years.
Americas Dwell Time Distribution by Investigation Type, 2021-2023
Americas Dwell Time Distribution, 2021-2023
2021 38.8% 18.0% 28.2% 11.1% 3.6% 0.4%
2022 44.5% 19.4% 26.2% 4.5% 2.6% 2.8%
2023 45.0% 23.5% 22.3% 4.8% 4.2% 0.3%
1 week or less 30 days or less 6 months or less 1 year or less 5 years or less 5 years or more

Special Report: Mandiant M-Trends 2024 37
Change in Americas Investigations  Investigations Involving Ransomware
Involving Ransomware
Organizations located in the Americas detected overall intrusions related to ransomware in
| 22% | 23% |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- |
six days compared to five days seen in the previous M-Trends reporting period. This could
be explained by the slight increase in investigations involving ransomware, or it could be
a slight variation in the ransomware attackers’ ability to conduct operations. In intrusions
in 2022 in 2023
related to ransomware, targeted organizations detected malicious activity internally in
seven days, compared to six days when an external party made organizations aware of
Change in Americas Median Dwell
an intrusion.
Time—Ransomware
In intrusions that did not involve ransomware, internal detection remained the fastest
5 6
way for organizations to be notified of an intrusion, with a dwell time of eight days. When
they did not detect an intrusion internally, organizations in the Americas were notified of
intrusions within a median of 19 days by an external party.
| days in 2022 | days in 2023 |     |     |     |     |     |
| ------------ | ------------ | --- | --- | --- | --- | --- |
Change in Americas Median Dwell
| Time—Non-Ransomware |     |     |     | AMERICAS |     |     |
| ------------------- | --- | --- | --- | -------- | --- | --- |
| 12                  | 12  |     |     |          |     |     |
Americas Dwell Time by Investigation Type, 2023
Americas Dwell Time by Investigation Type, 2023
| days in 2022 | days in 2023 | 0   |     |     |     |     |
| ------------ | ------------ | --- | --- | --- | --- | --- |
10
Americas Median Dwell Time
| Ambyer iDcaest Mecedtiiaonn D Swoeull rTcimee by Detection Source |     | 20  |     |     |     |     |
| ----------------------------------------------------------------- | --- | --- | --- | --- | --- | --- |
| erawmosnaR                                                        | 7   | 30  |     |     |     |     |
6
snoitagitsevnI fo tnecreP
40
| erawmosnaR -noN |     |     |     |     |     | 7 Days |
| --------------- | --- | --- | --- | --- | --- | ------ |
7 Days
8
|     |     |     | 10  | 6   | 12  |     |
| --- | --- | --- | --- | --- | --- | --- |
50
19
14
|     |     |     | Median Days | Median Days | 7 Days Median Days |     |
| --- | --- | --- | ----------- | ----------- | ------------------ | --- |
14
| 0   | 5 10 15 20 25 |     |     |     |     |     |
| --- | ------------- | --- | --- | --- | --- | --- |
60
Dwell Time (Days)
| Internal Detection |     |     |     |     |     | 30  |
| ------------------ | --- | --- | --- | --- | --- | --- |
|                    |     |     | 30  |     | 14  |     |
70
External Detection
30
80
90
90
150
|     |     | 90  | 150 |     |     | 200 |
| --- | --- | --- | --- | --- | --- | --- |
|     |     |     | 200 |     | 90  |     |
400
400
400
|     |     |     | 700 |     |     | 700 |
| --- | --- | --- | --- | --- | --- | --- |
100
|     |     |     | All            | Ransomware     | Non-Ransomware |     |
| --- | --- | --- | -------------- | -------------- | -------------- | --- |
|     |     |     | Investigations | Investigations | Investigations |     |

Special Report: Mandiant M-Trends 2024 38
Americas
Most Frequently Seen Initial Infection Vectors by Region
Targeted Attacks
Initial Infection Vector
Organizations in the Americas faced threats similar to those experienced by organizations
across the globe. In 41% of intrusions that had an initial infection vector identified, an
exploit was the source of attacker activity in the region. Phishing was used as an initial
vector in 18% of intrusions. Rounding out the top three, attackers leveraged prior
compromised access gained from another threat group or malware in 14% of intrusions.
AMERICAS
Exploit
41%
Threat Groups
Phishing
18%
Prevalent Threat Group Targeting Americas
Prior Compromise
14%
The most frequently observed attacker in the Americas in 2023 was FIN11, a financially
motivated threat group. The majority of FIN11 intrusions Mandiant investigated were
related to the widespread campaign exploiting CVE-2023-34362 in the MOVEit Transfer
secure managed file transfer (MFT) software.21 Mandiant also investigated intrusions in
which FIN11 exploited CVE-2023-0669 in GoAnywhere MFT. Although FIN11 has deployed
the CLOP ransomware in the past, in these campaigns the attacker focused on data theft
extortion with no ransomware encryption. Counts of listings from the CL0P^_- LEAKS DLS
corroborate Mandiant’s investigative findings and demonstrate the scale FIN11 was able to
achieve through these focused vulnerability exploitation campaigns.
Listings Posted to CL0P^_- LEAKS DLS, 2023
150
100
50
0
sgnitsiL
Listings Posted to CL0P^_- LEAKS DLS, 2023
200 CVE-2023-34362 disclosed
MOVEit Transfer secure MFT
CVE-2023-0669 disclosed
GoAnywhere MFT
Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec

Special Report: Mandiant M-Trends 2024 39
JAPAC
The metrics reported in this section are based on Mandiant Consulting investigations
affecting organizations in Japan and Asia Pacific (JAPAC).
Detection By Source—JAPAC, 2023
Detection by Source—  Detection by Source
JAPAC, 2023
24% Non- For intrusions in the JAPAC region in 2023, organizations were notified of compromises
Ransomware, from external sources in 69% of cases, while 31% of intrusions were discovered internally.
Internal
This continues a long-term trend in JAPAC of internal detections representing a declining
proportion of overall notification sources.
7% In line with global numbers, organizations located in JAPAC were notified more often
Ransomware,
Internal of intrusions via external notifications. In 2023 in JAPAC, organizations learned of
ransomware-related infections from external sources in three forths of cases.
| 26% Ransomware, | Detection by Source—JAPAC, 2017-2023 |     |     |     |
| --------------- | ------------------------------------ | --- | --- | --- |
Detection by Source—JAPAC, 2017-2023
External
|     | 100 |     |     | 0   |
| --- | --- | --- | --- | --- |
)tnecreP( noitceteD lanretnI External Detection (Percent)
|      | 80  |     |     | 20  |
| ---- | --- | --- | --- | --- |
|      | 60  |     |     | 40  |
| Non- | 40  |     |     | 60  |
43% Ransomware,
External
|     | 20             |                |           | 80   |
| --- | -------------- | -------------- | --------- | ---- |
|     | 0              |                |           | 100  |
|     | 2017 2018      | 2019 2020      | 2021 2022 | 2023 |
|     | JAPAC Internal | Average Trend  |           |      |

Special Report: Mandiant M-Trends 2024 40
JAPAC Median Dwell Time
Change in JAPAC Median
Dwell Time
| 33  | 9   |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
Organizations in the JAPAC region continued to detect intrusions more quickly year over
year. This was true for both notification sources. Median dwell time in JAPAC achieved its
quickest time of nine days from initial infection to detection, compared to 33 days in 2022.
| days in 2022 days in 2023 |     |     |     |     |     |     |     |
| ------------------------- | --- | --- | --- | --- | --- | --- | --- |
Organizations identified an intrusion internally in six days in JAPAC, compared to 19 days
seen in 2022. Organizations received external notifications of malicious activity in nine
days, just over one week, compared to nearly two months in 2022.
JAPAC Median Dwell Time, 2016-2023
JAPAC Median Dwell Time, 2016-2023
| 1100 | 1088 |     |     |     |     |     |     |
| ---- | ---- | --- | --- | --- | --- | --- | --- |
1000
All
| 498 |     |     |     |     |     |     | External  |
| --- | --- | --- | --- | --- | --- | --- | --------- |
500
Internal
450
EMEA
400
| 350 | 320.5 |     |     |     |     |     |     |
| --- | ----- | --- | --- | --- | --- | --- | --- |
300
262
250
204
200
172
158
| 150 |     |     |     | 137 |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
131
100
76
|     |     |     | 54  |     |     | 58  |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
50
|     |     |     | 18  | 33  | 21 22 | 33 19 |       |
| --- | --- | --- | --- | --- | ----- | ----- | ----- |
|     |     |     |     |     | 16    |       | 9 9 6 |
0
| 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 |
| ---- | ---- | ---- | ---- | ---- | ---- | ---- | ---- |

Special Report: Mandiant M-Trends 2024 41
Dwell Time Distribution
In 2023, targeted attacker activity was detected in 48% of intrusions in JAPAC in one
week or less. Continuing with observations both globally and year over year in the region,
the number of intrusions detected sooner continues to increase, showing the resilience
of defenders. Over the past three years, Mandiant has seen fewer intrusions remain
undetected for longer periods of time in the JAPAC region.
JAPAC Dwell Time Distribution by Investigation Type, 2021-2023
JAPAC Dwell Time Distribution, 2021-2023
| 2021 36.4% | 23.6% | 20.0% | 3.6% | 3.6%  | 12.7% |
| ---------- | ----- | ----- | ---- | ----- | ----- |
| 2022 37.7% | 11.7% | 21.6% | 8.4% | 16.7% | 5.0%  |
2023
| 48.1% | 18.5% | 20.4% | 7.4% | 5.6% | 0.0% |
| ----- | ----- | ----- | ---- | ---- | ---- |
1 week or less 30 days or less 6 months or less 1 year or less 5 years or less 5 years or more

Special Report: Mandiant M-Trends 2024 42
Change in JAPAC Investigations  Investigations Involving Ransomware
Involving Ransomware
JAPAC saw little movement in the volume of ransomware-related intrusions, with a
| 32% | 33% |     |     |     |     |
| --- | --- | --- | --- | --- | --- |
small increase to 33% of investigations conducted in the region in 2023. However, dwell
time for ransomware-related intrusions declined to three days compared to 19 days in
2022. This sharp decrease is likely a cause of the quick moving ransomware families
| in 2022 | in 2023 |     |     |     |     |
| ------- | ------- | --- | --- | --- | --- |
used in intrusions over the years. Mandiant has observed ransomware-related intrusions
balance speed and thoroughness of compromise. Attackers who deploy ransomware want
to move fast enough to reduce the chance of detection, but also be meticulous enough
Change in JAPAC Median Dwell
Time—Ransomware
to ensure potential damage that is sufficient to increase the likelihood of maximum
| 19  | 3   | ransom payment.  |     |     |     |
| --- | --- | ---------------- | --- | --- | --- |
Organizations detected non-ransomware-related intrusions quicker in 2023 in slightly
more than half the time observed in 2022. The median dwell time in the JAPAC region for
| days in 2022 | days in 2023 |     |     |     |     |
| ------------ | ------------ | --- | --- | --- | --- |
non-ransomware-related intrusions was 26 days in 2023. Organizations were notified of
an intrusion in six days by an internal security product or team member. Externally,
however, organizations were notified of an intrusion 37 days after the malicious activity
Change in JAPAC Dwell Time—
| Non-Ransomare |     | initially began. |     |     |      |
| ------------- | --- | ---------------- | --- | --- | ---- |
|               |     | APAC             |     |     | EMEA |
| 60            | 26  |                  |     |     |      |
JAPAC Dwell Time by Investigation Type, 2023
JAPAC Dwell Time by Investigation Type, 2023
| days in 2022 | days in 2023 | 0   |     |     |     |
| ------------ | ------------ | --- | --- | --- | --- |
10
JAPAC Median Dwell Time
20
JbAyP ADCe Mteecdtiaion nD wSeollu Trimcee by Detection Source
| erawmosnaR |     | 30  |     |     |     |
| ---------- | --- | --- | --- | --- | --- |
11 7 Days
| 2   |     | snoitagitsevnI fo tnecreP |     |     |     |
| --- | --- | ------------------------- | --- | --- | --- |
40
erawmosnaR -noN 14
6
|     |     |     | 9   | 3   | 26  |
| --- | --- | --- | --- | --- | --- |
7 Days
50
37
|         |             |     | Median Days | Median Days | Median Days |
| ------- | ----------- | --- | ----------- | ----------- | ----------- |
| 0 10 20 | 30 40 50 60 | 60  |             |             |             |
Dwell Time (Days)
30
Internal Detection
70
External Detection
150
80
7 Days
90
150
90
30 400
400
100
|     |     |     | All            | Ransomware     | Non-Ransomware |
| --- | --- | --- | -------------- | -------------- | -------------- |
|     |     |     | Investigations | Investigations | Investigations |

Special Report: Mandiant M-Trends 2024 43
Most Frequently Seen Initial Infection Vectors by Region
Targeted Attacks
Initial Infection Vector
Mandiant investigators identified that organizations in JAPAC were impacted by exploits
in 39% of investigations when an initial infection vector was identified. In nearly a fifth
(18%) of investigations, attackers leveraged brute-force techniques to gain initial access
in the region. Rounding out the top three most seen initial infection vectors in the region
was the use of access obtained by a prior compromise. In 15% of intrusions, Mandiant
investigators identified evidence that an attacker leveraged access originally obtained by
another attacker through either purchased access or by leveraging unsecured backdoor
JAPAC access. The increase in prior compromise usage is likely representative of the inner
workings of the criminal ransomware ecosystem.
Exploit
39%
Phishing
Threat Groups
18%
Prior Compromise
15%
Prevalent Threat Group Targeting JAPAC
In the Japan and Asia Pacific region in 2023, Mandiant investigators most often
encountered suspected Chinese cyber espionage cluster UNC4841.
Beginning in at least October 2022, UNC4841 exploited a zero-day vulnerability, CVE-2023-
2868, in Barracuda Email Security Gateway (ESG) appliances in a campaign targeting
public and private organizations worldwide.22 In several cases, Mandiant observed
evidence of UNC4841 searching for and exfiltrating data relevant to Chinese political or
strategic interests. In the set of entities that UNC4841 selected for focused data theft,
Mandiant uncovered shell scripts that targeted email domains and users from Ministries
of Foreign Affairs of ASEAN member nations as well as individuals within foreign trade
offices and academic research organizations in Taiwan and Hong Kong.
In this campaign, UNC4841 took a number of steps to disguise its activity. For example,
it inserted malware in or used the names of legitimate Barracuda modules and phishing
messages that were designed to be intercepted by spam filters and avoid further
investigation by security teams. Notably, after the initial vulnerability disclosure and
remediation efforts, UNC4841 responded aggressively, rapidly altering its malware,
deploying additional persistence mechanisms, and moving laterally to maintain access to
target environments. Further analysis on this can be found in Attacker Operations Involving
Zero-Days Vary Depending on Motivation.

Special Report: Mandiant M-Trends 2024 44
EMEA
The metrics reported in this section are based on Mandiant Consulting investigations
affecting organizations in Europe, the Middle East, and Africa (EMEA).
Detection By Source—EMEA, 2023
Detection by Source—  Detection by Source
EMEA, 2023
In cases Mandiant investigated in 2023 in EMEA, organizations first discovered evidence
32% Non-
Ransomware, of a compromise internally 46% of the time, while organizations were externally notified
Internal of compromises in 54% of intrusions. This split matches global numbers for 2023 and
reverses a long-term trend toward declining rates of internal notifications for the region.
Organizations in EMEA identified ransomware-related intrusions internally slightly more
frequently than through external notifications such as a ransom note. The majority of non-
13% Ransomware, ransomware-related intrusions were identified by external security partners.
Internal
Ransomware,
9% External
Detection by Source—EMEA, 2017-2023
Detection by Source—EMEA, 2017-2023
| 100 |     |     | 0   |
| --- | --- | --- | --- |
)tnecreP( noitceteD lanretnI External Detection (Percent)
| 80  |     |     | 20  |
| --- | --- | --- | --- |
| 60  |     |     | 40  |
Non-
| 40  |     |     | 60  |
| --- | --- | --- | --- |
46% Ransomware,
External
| 20            |                |           | 80   |
| ------------- | -------------- | --------- | ---- |
| 0             |                |           | 100  |
| 2017 2018     | 2019 2020      | 2021 2022 | 2023 |
| EMEA Internal | Average Trend  |           |      |

Special Report: Mandiant M-Trends 2024 45
| Change in EMEA Median Dwell Time |     |     | EMEA Median Dwell Time |     |     |     |     |     |
| -------------------------------- | --- | --- | ---------------------- | --- | --- | --- | --- | --- |
| 20                               |     | 22  |                        |     |     |     |     |     |
Organizations in EMEA detected intrusions in 22 days in 2023 compared to 20 days in
2022. Dwell time for intrusions detected externally decreased to just under two weeks, at
| days in 2022 |     | days in 2023 |     |     |     |     |     |     |
| ------------ | --- | ------------ | --- | --- | --- | --- | --- | --- |
12 days in 2023 compared to 18 seen in 2022. Organizations detected intrusions internally
in 23 days in 2023 compared to 33 days in 2022.
Over the years, dwell time has varied across detection sources in EMEA. The general trend
shows that median dwell time continues to decrease year over year, with median dwell
time in 2022 resulting in the shortest time period seen in the region. The small variation
seen in 2023 could be the result of regional data normalizing, following the notable portion
EMEA Median Dwell Time, 2016-2023
of Mandiant’s work in Ukraine in 2022.
EMEA Median Dwell Time, 2016-2023
500
474
All
450
External
| 400 |     |     |     |     |     |     |     | Internal  |
| --- | --- | --- | --- | --- | --- | --- | --- | --------- |
350
| )syaD( emiT llewD |     | 305 |     |     |     |     |     |     |
| ----------------- | --- | --- | --- | --- | --- | --- | --- | --- |
301
300
250
225
| 200 |     | 175 | 177 |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
150
128
106
| 100 | 83  |      |     |     |     |     |       |       |
| --- | --- | ---- | --- | --- | --- | --- | ----- | ----- |
|     |     |      | 61  |     | 66  | 60  |       |       |
|     |     |      |     | 54  |     | 48  |       |       |
| 50  |     |      |     |     |     |     | 33    |       |
|     |     | 24.5 |     | 23  | 29  |     | 20 18 | 22 23 |
|     |     |      |     |     |     | 13  |       | 12    |
0
|     | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 |
| --- | ---- | ---- | ---- | ---- | ---- | ---- | ---- | ---- |

Special Report: Mandiant M-Trends 2024 46
Dwell Time Distribution
This year in EMEA, organizations saw intrusions go undetected for longer periods of time
compared to previous years, with 14% of investigations conducted in the region remaining
undetected for up to five years. However, in 2023, organizations saw less than 1% of
investigations go undetected for more than five years.
EMEA Dwell Time Distribution by Investigation Type, 2021-2023
EMEA Dwell Time Distribution, 2021-2023
| 2021 33.0% | 14.0% | 22.0% | 12.0% | 14.0% | 6.0% |
| ---------- | ----- | ----- | ----- | ----- | ---- |
| 2022 41.6% | 12.2% | 17.7% | 10.2% | 11.5% | 7.0% |
| 2023 35.9% | 20.5% | 23.1% | 6.4%  | 14.1% | 0.0% |
1 week or less 30 days or less 6 months or less 1 year or less 5 years or less 5 years or more

Special Report: Mandiant M-Trends 2024 47
Change in EMEA Investigations  Investigations Involving Ransomware
Involving Ransomware
7% 22% Organizations working with Mandiant in EMEA saw ransomware-related intrusions return
to a volume previously seen in 2021. Nearly a quarter of the investigations conducted in
the region were ransomware-related, 22% in 2023 compared to 7% in 2022.
| in 2022 | in 2023 |     |     |     |
| ------- | ------- | --- | --- | --- |
The median dwell time for ransomware-related intrusions decreased in the region.
Ransomware intrusions were detected in little more than one week, with eight days
compared to 33 days in 2022. Internal detection of ransomware intrusions in EMEA took 3
Change in EMEA Median Dwell
Time—Ransomware days, compared to 20 days for external notifications.
| 33  | 8   |     |     |     |
| --- | --- | --- | --- | --- |
Intrusions not related to ransomware were detected in 31 days in 2023, compared to 19
days in 2022. Non-ransomware-related intrusions remain undetected for longer periods of
time if they are detected by an internal source.
| days in 2022 | days in 2023 |     |     |     |
| ------------ | ------------ | --- | --- | --- |
Change in EMEA Dwell Time—
Non-Ransomare
| 19  | 31  |     |     |     |
| --- | --- | --- | --- | --- |
EMEA Dwell Time by Investigation Type, 2023 EMEA Dwell Time by Investigation Type, 2023
| days in 2022 | days in 2023 | 0   |     |     |
| ------------ | ------------ | --- | --- | --- |
10
20
EMEA Median Dwell Time
EMEA Median Dwell Time by Detection Source
| by Detection Source |     | 30  |     |     |
| ------------------- | --- | --- | --- | --- |
7 Days
| erawmosnaR |     | 7 Days                    |     |     |
| ---------- | --- | ------------------------- | --- | --- |
| 3          |     | snoitagitsevnI fo tnecreP |     |     |
40
20 14
|                 |     | 22  | 8   | 31  |
| --------------- | --- | --- | --- | --- |
| erawmosnaR -noN |     | 14  |     |     |
50
|     | 50  | 30          |             |             |
| --- | --- | ----------- | ----------- | ----------- |
|     |     | Median Days | Median Days | Median Days |
10
60
14 Days
90
| 0 10 20           | 30 40 50 60 |     |     |     |
| ----------------- | ----------- | --- | --- | --- |
| Dwell Time (Days) |             | 70  |     |     |
150
90 200
Internal Detection
150
External Detection
|     |     | 80 200 |     |     |
| --- | --- | ------ | --- | --- |
30 400
400
90 700
700
100
|     |     | All            | Ransomware     | Non-Ransomware |
| --- | --- | -------------- | -------------- | -------------- |
|     |     | Investigations | Investigations | Investigations |

Special Report: Mandiant M-Trends 2024 48
EMEA
Most Frequently Seen Initial Infection Vectors by Region
Targeted Attacks
Initial Infection Vector
In EMEA, Mandiant investigators noted intrusions began with an exploit in 36% of
intrusions when an initial infection vector was identified. Organizations in EMEA also faced
attackers abusing prior access in 21% of intrusions and phishing in 16% of intrusions.
EMEA
Exploit
37% Threat Groups
Prior
Compromise
21% Prevalent Threat Group Targeting EMEA
Phishing Mandiant investigated a variety of intrusions in EMEA in 2023, including compromises
16%
attributed to UNC4393. UNC4393 is a financially motivated threat cluster that has
monetized access by deploying BASTA ransomware. This cluster does not work alone
but rather relies on other attackers to obtain initial access into target environments.
Throughout most of 2023, Mandiant found that UNC2500 and UNC2633 QAKBOT
infections consistently preceded UNC4393 activity in target environments. In August 2023,
an international law enforcement effort disrupted the QAKBOT botnet,23 which forced
UNC2500 to shift to alternative malware payloads to continue operations. Starting in mid-
September 2023, Mandiant observed UNC2500 begin distributing DARKGATE payloads,
which UNC4393 leveraged to ultimately deploy BASTA ransomware.
Mandiant regularly observes evidence that multiple attackers were involved in different
stages of a compromise, and prior compromise was the third most common initial access
vector for 2023 Mandiant incident responses. The complexity of multi-attacker intrusions
and the speed with which attacker tactics, techniques, and procedures (TTPs) evolve
underscores the importance of implementing defense-in-depth strategies to minimize the
impact of an attacker gaining a foothold in an environment.

MITRE
Special Report: Mandiant M-Trends 2024 49
  ATT&CK
Techniques Related to
Mandiant Targeted
Mandiant’s Targeted Attack Lifecycle is the
Attack Lifecycle, 2023
predictable sequence of events cyber attackers use
to carry out their attacks.
Initial Reconnaissance
Reconnaissance
T1595: Active Scanning 1.1% T1595.001: Scanning IP Blocks 0.6%
|     | T1595.002: Vulnerability Scanning | 0.6% |
| --- | --------------------------------- | ---- |
Resource Development
T1608: Stage Capabilities 12.8% T1608.003: Install Digital Certificate 6.6%
|     | T1608.005: Link Target    | 2.6% |
| --- | ------------------------- | ---- |
|     | T1608.001: Upload Malware | 2.1% |
|     | T1608.002: Upload Tool    | 0.9% |
|     | T1608.006: SEO Poisoning  | 0.9% |
T1583: Acquire Infrastructure 5.4% T1583.003: Virtual Private Server 5.4%
| T1584: Compromise Infrastructure | 3.2% |     |
| -------------------------------- | ---- | --- |
T1587: Develop Capabilities 2.3% T1587.002: Code Signing Certificates 1.3%
|     | T1587.003: Digital Certificates | 0.9% |
| --- | ------------------------------- | ---- |
T1588: Obtain Capabilities 1.5% T1588.004: Digital Certificates 1.1%
|     | T1588.003: Code Signing Certificates | 0.4% |
| --- | ------------------------------------ | ---- |
T1585: Establish Accounts 0.2% T1585.002: Email Accounts 0.2%
Initial Compromise
Initial Access
| T1190: Exploit Public-Facing Application | 28.7% |     |
| ---------------------------------------- | ----- | --- |
| T1133: External Remote Services          | 20.3% |     |
T1566: Phishing 16.3% T1566.001: Spearphishing Attachment 5.1%
|                            | T1566.002: Spearphishing Link        | 3.2% |
| -------------------------- | ------------------------------------ | ---- |
|                            | T1566.004: Spearphishing Voice       | 1.9% |
|                            | T1566.003: Spearphishing via Service | 0.8% |
| T1078: Valid Accounts      | 11.3% T1078.004: Cloud Accounts      | 2.1% |
|                            | T1078.001: Default Accounts          | 0.2% |
| T1189: Drive-by Compromise | 3.4%                                 |      |
T1195: Supply Chain Compromise 0.8% T1195.002: Compromise Software Supply Chain 0.6%
| T1199: Trusted Relationship                | 0.8% |     |
| ------------------------------------------ | ---- | --- |
| T1091: Replication Through Removable Media | 0.6% |     |
| T1200: Hardware Additions                  | 0.2% |     |

Special Report: Mandiant M-Trends 2024 50
Establish Foothold
Persistence
T1543: Create or Modify System Process 28.3% T1543.003: Windows Service 16.7%
|     | T1543.002: Systemd Service | 0.9% |
| --- | -------------------------- | ---- |
|     | T1543.004: Launch Daemon   | 0.4% |
|     | T1543.001: Launch Agent    | 0.2% |
T1098: Account Manipulation 18.6% T1098.005: Device Registration 2.1%
|     | T1098.004: SSH Authorized Keys          | 1.7% |
| --- | --------------------------------------- | ---- |
|     | T1098.001: Additional Cloud Credentials | 0.4% |
T1053: Scheduled Task/Job 18.0% T1053.005: Scheduled Task 14.8%
|                              | T1053.003: Cron                        | 1.7% |
| ---------------------------- | -------------------------------------- | ---- |
| T1003: OS Credential Dumping | 16.9% T1003.003: NTDS                  | 7.1% |
|                              | T1003.001: LSASS Memory                | 5.4% |
|                              | T1003.002: Security Account Manager    | 3.0% |
|                              | T1003.008: /etc/passwd and /etc/shadow | 2.4% |
|                              | T1003.006: DCSync                      | 0.4% |
|                              | T1003.004: LSA Secrets                 | 0.2% |
T1505: Server Software Component 14.4% T1505.003: Web Shell 14.3%
|                       | T1505.001: SQL Stored Procedures  | 0.2% |
| --------------------- | --------------------------------- | ---- |
|                       | T1505.004: IIS Components         | 0.2% |
| T1136: Create Account | 11.8% T1136.001: Local Account    | 5.4% |
|                       | T1136.002: Domain Account         | 1.1% |
|                       | T1136.003: Cloud Account          | 0.6% |
T1574: Hijack Execution Flow 10.3% T1574.011: Services Registry Permissions                         8.6%
                     Weakness
|     | T1574.002: DLL Side-Loading              | 1.1% |
| --- | ---------------------------------------- | ---- |
|     | T1574.001: DLL Search Order Hijacking    | 0.4% |
|     | T1574.008: Path Interception by Search   | 0.4% |
Order Hijacking
|     | T1574.006: Dynamic Linker Hijacking | 0.2% |
| --- | ----------------------------------- | ---- |
T1547: Boot or Logon Autostart Execution 9.6% T1547.001: Registry Run Keys / Startup Folder 7.1%
|     | T1547.009: Shortcut Modification | 2.6% |
| --- | -------------------------------- | ---- |
|     | T1547.004: Winlogon Helper DLL   | 0.4% |
|     | T1547.011: Plist Modification    | 0.2% |
T1552: Unsecured Credentials 8.8% T1552.002: Credentials in Registry  2.4%
|                       | T1552.004: Private Keys             | 1.7% |
| --------------------- | ----------------------------------- | ---- |
|                       | T1552.001: Credentials In Files     | 1.3% |
|                       | T1552.003: Bash History             | 0.9% |
|                       | T1552.006: Group Policy Preferences | 0.8% |
|                       | T1555.005: Password Managers        | 0.8% |
| T1056: Input Capture  | 8.1% T1056.001: Keylogging          | 7.5% |
|                       | T1056.002: GUI Input Capture        | 0.6% |
|                       | T1056.003: Web Portal Capture       | 0.2% |

Special Report: Mandiant M-Trends 2024 51
| T1110: Brute Force | 7.3% T1110.001: Password Guessing  | 2.8% |
| ------------------ | ---------------------------------- | ---- |
|                    | T1110.003: Password Spraying       | 1.1% |
|                    | T1110.004: Credential Stuffing     | 0.8% |
T1555: Credentials from Password Stores 5.4% T1555.003: Credentials from Web Browsers  3.2%
|     | T1555.004: Windows Credential Manager       | 2.8% |
| --- | ------------------------------------------- | ---- |
|     | T1555.006: Cloud Secrets Management Stores  | 0.9% |
|     | T1555.005: Password Managers                | 0.8% |
|     | T1555.001: Keychain                         | 0.2% |
T1546: Event Triggered Execution 3.4% T1546.003: Windows Management Instrumentation  2.8%
Event Subscription
|                                                 | T1546.008: Accessibility Features           | 0.4% |
| ----------------------------------------------- | ------------------------------------------- | ---- |
|                                                 | T1546.010: AppInit DLLs                     | 0.2% |
|                                                 | T1546.015: Component Object Model Hijacking | 0.2% |
| T1111: Multi-Factor Authentication Interception | 3.2%                                        |      |
T1558: Steal or Forge Kerberos Tickets 3.2% T1558.003: Kerberoasting 1.7%
T1556: Modify Authentication Process  1.7% T1556.006: Multi-Factor Authentication 1.1%
|     | T1556.002: Password Filter DLL              | 0.2% |
| --- | ------------------------------------------- | ---- |
|     | T1556.003: Pluggable Authentication Modules | 0.2% |
T1037: Boot or Logon Initialization Scripts  0.9% T1037.004: RC Scripts 0.6%
| T1187: Forced Authentication                       | 0.8% |     |
| -------------------------------------------------- | ---- | --- |
| T1539: Steal Web Session Cookie                    | 0.8% |     |
| T1649: Steal or Forge Authentication Certificates  | 0.4% |     |
T1557: Adversary-in-the-Middle 0.2% T1557.00: LLMNR/NBT-NS Poisoning and SMB  0.2%
Relay
| T1621: Multi-Factor Authentication Request   | 0.2% |     |
| -------------------------------------------- | ---- | --- |
Generation

Special Report: Mandiant M-Trends 2024 52
Escalate Privileges
Privilege Escalation
T1543: Create or Modify System Process 28.3% T1543.003: Windows Service 16.7%
|     | T1543.005: Scheduled Task  | 14.8% |
| --- | -------------------------- | ----- |
|     | T1543.002: Systemd Service | 0.9%  |
|     | T1543.004: Launch Daemon   | 0.4%  |
|     | T1543.001: Launch Agent    | 0.2%  |
T1055: Process Injection 25.1% T1055.003: Thread Execution Hijacking 1.3%
|                          | T1055.004: Asynchronous Procedure Call    | 0.9% |
| ------------------------ | ----------------------------------------- | ---- |
|                          | T1055.001: Dynamic-link Library Injection | 0.8% |
|                          | T1055.002: Portable Executable Injection  | 0.4% |
|                          | T1055.012: Process Hollowing              | 0.4% |
| T1053 Scheduled Task/Job | 18% T1053.003: Cron                       | 1.7% |
T1134: Access Token Manipulation 13.7% T1134.001: Token Impersonation/Theft 4.9%
|     | T1134.004: Parent PID Spoofing | 0.6% |
| --- | ------------------------------ | ---- |
T1547: Boot or Logon Autostart Execution 9.6% T1547.001: Registry Run Keys/Startup Folder 7.1%
|     | T1547.009: Shortcut Modification | 2.6% |
| --- | -------------------------------- | ---- |
|     | T1547.004: Winlogon Helper DLL   | 0.4% |
|     | T1547.011: Plist Modification    | 0.2% |
T1546: Event Triggered Execution 3.4% T1546.003: Windows Management Instrumentation  2.8%
Event Subscription
|     | T1546.008: Accessibility Features           | 0.4% |
| --- | ------------------------------------------- | ---- |
|     | T1546.010: AppInit DLLs                     | 0.2% |
|     | T1546.015: Component Object Model Hijacking | 0.2% |
T1484: Domain Policy Modification 1.5% T1484.001: Group Policy Modification 1.5%
T1037: Boot or Logon Initialization Scripts 0.9% T1037.004: RC Scripts 0.6%
T1548: Abuse Elevation Control Mechanism 0.8% T1548.002: Bypass User Account Control 0.8%
| T1068: Exploitation for Privilege Escalation | 0.6% |     |
| -------------------------------------------- | ---- | --- |

Special Report: Mandiant M-Trends 2024 53
Internal Reconnaissance
Discovery
| T1083: File and Directory Discovery | 38.6% |     |
| ----------------------------------- | ----- | --- |
| T1082: System Information Discovery | 37.1% |     |
| T1033: System Owner/User Discovery  | 31.7% |     |
T1087: Account Discovery 28.1% T1087.002: Domain Account 15.0%
|                       | T1087.001: Local Account  | 10.5% |
| --------------------- | ------------------------- | ----- |
|                       | T1087.004: Cloud Account  | 0.8%  |
| T1012: Query Registry | 24.8%                     |       |
T1016: System Network Configuration Discovery 23.5% T1016.001: Internet Connection Discovery 5.3%
| T1622: Debugger Evasion      | 21.8%                                   |      |
| ---------------------------- | --------------------------------------- | ---- |
| T1057: Process Discovery     | 18.9%                                   |      |
| T1003: OS Credential Dumping | 16.9% T1003.003: NTDS                   | 7.1% |
|                              | T1003.001: LSASS Memory                 | 5.4% |
|                              | T1003.002: Security Account Manager     | 3.0% |
|                              | T1003.008: /etc/passwd and /etc/shadow  | 2.4% |
|                              | T1003.006: DCSync                       | 0.4% |
|                              | T1003.004: LSA Secrets                  | 0.2% |
T1518: Software Discovery 16.3% T1518.001: Security Software Discovery  1.3%
T1614: System Location Discovery 15.9% T1614.001: System Language Discovery 9.6%
T1069: Permission Groups Discovery 14.8% T1069.002: Domain Groups 11.1%
|                               | T1069.001: Local Groups  | 1.3% |
| ----------------------------- | ------------------------ | ---- |
|                               | T1069.003: Cloud Groups  | 1.1% |
| T1482: Domain Trust Discovery | 12.6%                    |      |
T1497: Virtualization/Sandbox Evasion 12.2% T1497.001: System Checks 10.1%
| T1007: System Service Discovery | 11.4% |     |
| ------------------------------- | ----- | --- |
T1552: Unsecured Credentials 8.8% T1552.002: Credentials in Registry  2.4%
|                                             | T1552.004: Private Keys             | 1.7% |
| ------------------------------------------- | ----------------------------------- | ---- |
|                                             | T1552.001: Credentials In Files     | 1.3% |
|                                             | T1552.003: Bash History             | 0.9% |
|                                             | T1552.006: Group Policy Preferences | 0.8% |
| T1049: System Network Connections Discovery | 8.1%                                |      |
| T1056: Input Capture                        | 8.1% T1056.001: Keylogging          | 7.5% |
|                                             | T1056.002: GUI Input Capture        | 0.6% |
|                                             | T1056.003: Web Portal Capture       | 0.2% |
| T1110: Brute Force                          | 7.3% T1110.001: Password Guessing   | 2.8% |
|                                             | T1110.003: Password Spraying        | 1.1% |
|                                             | T1110.004: Credential Stuffing      | 0.8% |
| T1010: Application Window Discovery         | 7.1%                                |      |

Special Report: Mandiant M-Trends 2024 54
T1135: Network Share Discovery 6.8%
T1555: Credentials from Password Stores 5.4% T1555.003: Credentials from Web Browsers 3.2%
T1555.004: Windows Credential Manager 2.8%
T1555.006: Cloud Secrets Management Stores 0.9%
T1555.005: Password Managers 0.8%
T1555.001: Keychain 0.2%
T1046: Network Service Discovery 3.4%
T1111: Multi-Factor Authentication Interception 3.2%
T1558: Steal or Forge Kerberos Tickets 3.2% T1558.003: Kerberoasting 1.7%
T1018: Remote System Discovery 2.8%
T1556: Modify Authentication Process 1.7% T1556.006: Multi-Factor Authentication 1.1%
T1556.002: Password Filter DLL 0.2%
T1556.003: Pluggable Authentication Modules 0.2%
T1580: Cloud Infrastructure Discovery 1.5%
T1124: System Time Discovery 1.3%
T1619: Cloud Storage Object Discovery 1.3%
T1040: Network Sniffing 0.8%
T1615: Group Policy Discovery 0.8%
T1187: Forced Authentication 0.8%
T1539: Steal Web Session Cookie 0.8%
T1526: Cloud Service Discovery 0.6%
T1120: Peripheral Device Discovery 0.4%
T1201: Password Policy Discovery 0.4%
T1538: Cloud Service Dashboard 0.4%
T1649: Steal or Forge Authentication Certificates 0.4%
T1217: Browser Bookmark Discovery 0.2%
T1557: Adversary-in-the-Middle 0.2% T1557.001: LLMNR/NBT-NS Poisoning and SMB 0.2%
Relay
T1621: Multi-Factor Authentication Request 0.2%
Generation

Special Report: Mandiant M-Trends 2024 55
Lateral Movement
Lateral Movement
T1021: Remote Services 37.3% T1021.001: Remote Desktop Protocol 28.3%
T1021.004: SSH 10.3%
T1021.002: SMB/Windows Admin Shares 10.1%
T1021.006: Windows Remote Management 1.3%
T1021.005: VNC 0.8%
T1570: Lateral Tool Transfer 2.3%
T1563: Remote Service Session Hijacking 2.1% T1563.002: RDP Hijacking 0.4%
T1550: Use Alternate Authentication Material 1.7% T1550.001: Application Access Token 1.1%
T1550.002: Pass the Hash 0.6%
T1550.004: Web Session Cookie 0.2%
T1534: Internal Spearphishing 0.6%
T1091: Replication Through Removable Media 0.6%
T1072: Software Deployment Tools 0.2%
T1080: Taint Shared Content 0.2%

Special Report: Mandiant M-Trends 2024 56
Maintain Presence
Persistence
T1027: Obfuscated Files or Information 46.5% T1027.009: Embedded Payloads 9.6%
|     | T1027.002: Software Packing             | 8.6% |
| --- | --------------------------------------- | ---- |
|     | T1027.010: Command Obfuscation          | 3.9% |
|     | T1027.004: Compile After Delivery       | 1.3% |
|     | T1027.005: Indicator Removal fromTools  | 0.4% |
|     | T1027.001: Binary Padding               | 0.2% |
|     | T1027.003: Steganography                | 0.2% |
|     | T1027.008: Stripped Payloads            | 0.2% |
T1070: Indicator Removal  35.1% T1070.004: File Deletion  26.6%
|     | T1070.009: Clear Persistence                     | 9.0% |
| --- | ------------------------------------------------ | ---- |
|     | T1070.006: Timestomp                             | 7.1% |
|     | T1070.001: Clear Windows Event Logs              | 5.6% |
|     | T1070.007: Clear Network Connection History and  | 3.4% |
Configurations
|                                                 | T1070.005: Network Share Connection Removal  | 1.1% |
| ----------------------------------------------- | -------------------------------------------- | ---- |
|                                                 | T1070.003: Clear Command History             | 0.6% |
|                                                 | T1070.002: Clear Linux or Mac System Logs    | 0.4% |
|                                                 | T1070.008: Clear Mailbox Data                | 0.2% |
| T1140: Deobfuscate/Decode Files or Information  | 31.5%                                        |      |
T1543: Create or Modify System Process  28.3% T1543.003: Windows Service  16.7%
|                         | T1543.002: Systemd Service               | 0.9%  |
| ----------------------- | ---------------------------------------- | ----- |
|                         | T1543.004: Launch Daemon                 | 0.4%  |
|                         | T1543.001: Launch Agent                  | 0.2%  |
| T1112: Modify Registry  | 26.5%                                    |       |
| T1564: Hide Artifacts   | 19.5% T1564.003: Hidden Window           | 14.8% |
|                         | T1564.001: Hidden Files and Directories  | 4.7%  |
|                         | T1564.008: Email Hiding Rules            | 2.1%  |
|                         | T1546.008: Accessibility Features        | 0.4%  |
|                         | T1564.011: Ignore Process Interrupts     | 0.2%  |
T1562: Impair Defenses  18.6% T1562.001: Disable or Modify Tools  13.3%
|                            | T1562.004: Disable or Modify System Firewall  | 7.9% |
| -------------------------- | --------------------------------------------- | ---- |
|                            | T1562.002: Disable Windows Event Logging      | 4.3% |
|                            | T1562.010: Downgrade Attack                   | 0.9% |
|                            | T1562.003: Impair Command History Logging     | 0.9% |
|                            | T1562.009: Safe Mode Boot                     | 0.2% |
| T1053: Scheduled Task/Job  | 18.0%                                         |      |

Special Report: Mandiant M-Trends 2024 57
T1218: System Binary Proxy Execution 16.1% T1218.011: Rundll32 12.9%
T1218.010: Regsvr32 1.7%
T1218.005: Mshta 1.3%
T1218.007: Msiexec 0.9%
T1218.014: MMC 0.4%
T1218.001: Compiled HTML File 0.2%
T1036: Masquerading 11.8% T1036.001: Invalid Code Signature 6.8%
T1036.008: Masquerade File Type 0.8%
T1036.005: Match Legitimate Name or Location 0.8%
T1036.003: Rename System Utilities 0.2%
T1547: Boot or Logon Autostart Execution 9.6% T1547.001: Registry Run Keys / Startup Folder 7.1%
T1547.009: Shortcut Modification 2.6%
T1547.004: Winlogon Helper DLL 0.4%
T1547.011: Plist Modification 0.2%
T1202: Indirect Command Execution 8.6%
T1620: Reflective Code Loading 8.6%
T1222: File and Directory Permissions 7.9% T1222.002: Linux and Mac File and Directory 4.1%
Modification Permissions Modification
T1222.001: Windows File and Directory Permissions 1.1%
Modification
T1546: Event Triggered Execution 3.4% T1546.003: Windows Management Instrumentation 2.8%
Event Subscription
T1564.010: Process Argument Spoofing 0.2%
T1546.010: AppInit DLLs 0.2%
T1546.015: Component Object Model Hijacking 0.2%
T1556: Modify Authentication Process 1.7% T1556.006: Multi-Factor Authentication 1.1%
T1556.002: Password Filter DLL 0.2%
T1556.003: Pluggable Authentication Modules 0.2%
T1037: Boot or Logon Initialization Scripts 0.9% T1037.004: RC Scripts 0.6%
T1006: Direct Volume Access 0.8%
T1553: Subvert Trust Controls 0.8% T1553.002: Code Signing 0.6%
T1553.005: Mark-of-the-Web Bypass 0.2%
T1578: Modify Cloud Compute Infrastructure 0.6% T1578.002: Create Cloud Instance 0.6%
T1578.005: Modify Cloud Compute Configurations 0.2%
T1207: Rogue Domain Controller 0.4%
T1014: Rootkit 0.4%
T1480: Execution Guardrails 0.2%
T1601: Modify System Image 0.2% T1601.001: Patch System Image 0.2%
T1647: Plist File Modification 0.2%
T1127: Trusted Developer Utilities Proxy Execution 0.2% T1127.001: MSBuild 0.2%
T1220: XSL Script Processing 0.2%

Special Report: Mandiant M-Trends 2024 58
Mission Completion
Collection
T1213: Data from Information Repositories 16.7% T1213.002: Sharepoint 8.4%
|     | T1213.001: Confluence         | 0.4% |
| --- | ----------------------------- | ---- |
|     | T1213.003: Code Repositories  | 0.2% |
T1560: Archive Collected Data 14.6% T1560.001: Archive via Utility 7.5%
|                       | T1560.002: Archive via Library     | 0.8% |
| --------------------- | ---------------------------------- | ---- |
| T1056: Input Capture  | 8.1% T1056.001: Keylogging         | 7.5% |
|                       | T1056.002: GUI Input Capture       | 0.6% |
|                       | T1056.003: Web Portal Capture      | 0.2% |
| T1074: Data Staged    | 5.4% T1074.001: Local Data Staging | 4.7% |
|                       | T1074.002: Remote Data Staging     | 0.4% |
| T1115: Clipboard Data | 5.3%                               |      |
| T1113: Screen Capture | 4.7%                               |      |
| T1125: Video Capture  | 3.9%                               |      |
T1114: Email Collection 2.4% T1114.002: Remote Email Collection 0.6%
|                                        | T1114.001: Local Email Collection | 0.2% |
| -------------------------------------- | --------------------------------- | ---- |
| T1039: Data from Network Shared Device | 1.7%                              |      |
| T1005: Data from Local System          | 0.8%                              |      |
| T1530: Data from Cloud Storage         | 0.6%                              |      |
T1602: Data from Configuration Repository 0.4% T1602.002: Network Device Configuration Dump 0.4%
| T1119: Automated Collection | 0.2% |     |
| --------------------------- | ---- | --- |
| T1123: Audio Capture        | 0.2% |     |
T1557: Adversary-in-the-Middle 0.2% T1557.001: LLMNR/NBT-NS Poisoning and SMB  0.2%
Relay
Exfiltration
T1567: Exfiltration Over Web Service 5.6% T1567.002: Exfiltration to Cloud Storage 2.4%
|                                     | T1567.003: Exfiltration to Text Storage Sites | 0.2% |
| ----------------------------------- | --------------------------------------------- | ---- |
| T1041: Exfiltration Over C2 Channel | 3.6%                                          |      |
| T1020: Automated Exfiltration       | 1.1%                                          |      |
T1052: Exfiltration Over Physical Medium 0.2% T1052.001: Exfiltration over USB 0.2%

Special Report: Mandiant M-Trends 2024 59
Impact
| T1486: Data Encrypted for Impact | 25.5% |     |
| -------------------------------- | ----- | --- |
| T1489: Service Stop              | 15.9% |     |
| T1657: Financial Theft           | 7.9%  |     |
| T1529: System Shutdown/Reboot    | 6.9%  |     |
| T1490: Inhibit System Recovery   | 5.8%  |     |
| T1485: Data Destruction          | 2.8%  |     |
| T1496: Resource Hijacking        | 2.3%  |     |
T1565: Data Manipulation 2.3% T1565.001: Stored Data Manipulation 2.3%
| T1531: Account Access Removal | 1.7%                                |      |
| ----------------------------- | ----------------------------------- | ---- |
| T1491: Defacement             | 1.1% T1491.002: External Defacement | 0.2% |
| T1561: Disk Wipe              | 0.6% T1561.001: Disk Content Wipe   | 0.4% |
T1498: Network Denial of Service 0.2% T1498.001: Direct Network Flood 0.2%
| T1499: Endpoint Denial of Service | 0.2% |     |
| --------------------------------- | ---- | --- |

SPECIAL REPORT: MANDIANT M-TRENDS 2023 60
Articles O
G
R
A
B
M
E

Special Report: Mandiant M-Trends 2024 61
Chinese Espionage Operations
Targeting The Visibility Gap
Endpoint detection and response (EDR) platforms have become commonplace among companies seeking to expand the visibility
into endpoint activity necessary to provide a baseline of security monitoring. This increase in visibility has forced attackers to
evolve in order to maintain operational efficacy. While some attackers have invested in EDR bypass techniques, others have,
instead, chosen to focus on areas of the corporate environment where in-depth visibility remains uncommon. While EDR agents
have become a standard part of security deployments, many specialized appliances that either segment or host assets critical to
the organization often lack similar levels of visibility. These systems have become a new preferred safe haven for attackers as it
enables them to maintain long-term persistence with lower risk of detection due to the gap in visibility.
Common examples of devices that rarely support EDR deployment are firewalls, email filtering products, virtualization platforms,
and virtual private network (VPN) solutions. To further complicate matters, the platforms on which these appliances are built
may be proprietary or otherwise locked down, such that forensic analysis efforts are hindered. Exploits for these devices are
exceedingly valuable to attackers, primarily because they typically require no user interaction to succeed, which helps to minimize
the chance of detection. If an attacker possesses an exploit for a zero-day vulnerability on these devices, they are often able to
gain access to a target environment and remain undetected for an extended period of
Zero-day: Vulnerabilities time. Furthermore, the attacker can use the exploit to gain access to additional targets or
disclosed before patches are reestablish access to the same target if it is disrupted.
made available.
Mandiant observed a range of attackers targeting devices that matched this profile in 2023.
Sandworm24 continued to leverage access via compromised network edge infrastructure to
enable their wartime operations in Ukraine. The financially motivated group FIN1125 exploited
N-day: Vulnerabilities first
a zero-day in MOVEit Transfer software to steal data as part of their data theft extortion
exploited after patches were
operations. In the past year alone, Mandiant has investigated several high-profile cases of
made available.
suspected Chinese espionage operations leveraging zero-day and n-day vulnerabilities to
target systems where visibility has been difficult to instrument.
Custom Malware for Remaining Undetected
Edge Devices In general, custom malware may go undetected for long
periods of time since there is unlikely to be specific detections
in place for the malware. This is particularly true for edge
Security and networking devices that sit at the logical
devices, where network defenders may have little to no means
perimeter of a network and host services on the internet are
for monitoring and detection of malware activity. Malware
often referred to as “edge devices.” Mandiant has observed
authors may also take special care to ensure that the malware
a trend in which China-nexus attackers have gained access
hinders forensic investigation by circumventing or clearing
to edge devices via exploitation of vulnerabilities, particularly
logging systems in place on the device. Even after the malware
zero-days, and subsequently deployed custom malware
has been discovered and exposed by the security community,
ecosystems. These malware ecosystems have typically
it is often a non-trivial task for a device owner to identify if
consisted of several distinct code families that attackers
they have been impacted, since off-the-shelf security products
operate in unison, and are usually custom developed or tailored
typically will not support edge devices. Furthermore, it is
for the target edge device and underlying operating system.
sometimes the case that exploitation attempts of zero-day
Developing malware for these managed appliances is a non-
vulnerabilities leave little or no reliable evidence behind.
trivial task. Vendors typically do not enable direct access to
This is often exacerbated by the fact that the attack may have
the operating system or filesystem for appliance device
occurred months or even years prior to detection. Additionally,
owners or users. In order to operationalize attacks within this
there are often challenges with traditional forensic techniques
class of platform, attackers must maintain a resource intensive
as these devices are typically kept under tight control by
malware development lifecycle that, by necessity, maintains
manufacturers, adding to the already complex nature of
flexibility and a high degree of technical acumen. While this
investigating these types of compromises.
process requires a substantial investment, it also produces
clear results when leveraged successfully by attackers.

Special Report: Mandiant M-Trends 2024 62
Example: BOLDMOVE Example: THINCRUST
BOLDMOVE is a backdoor used by suspected Chinese During an UNC3886 compromise, Mandiant discovered a
espionage groups that has both Windows and Linux variants backdoor deployed to FortiAnalyzer and FortiManager devices
containing a core set of features. Mandiant identified a custom named THINCRUST, which disguised its command and control
variant of the Linux version of BOLDMOVE, which contained (C2) communications as legitimate API calls to the devices.
an extended set of features to remain undetected on Fortinet UNC3886, a suspected Chinese espionage group, appended the
devices. This variant of BOLDMOVE disabled the `miglogd` and Python-based backdoor code into legitimate web framework
`syslogd` logging daemons on the appliance, and contained files that were responsible for providing the API interface for
a command to patch memory address space for these the appliance. This gave UNC3886 the ability to harness the
logging functions.These customizations of the BOLDMOVE native API implementation to access and send commands to
backdoor are suspected to have enabled the attacker to remain THINCRUST by simply interacting with a new endpoint URL, which
undetected for a longer period of time than they would have they had added. By leveraging existing capabilities built into the
otherwise been able to through traditional means. appliance, UNC3886 was able to simplify their malware while
maintaining the reliability necessary for continued operations.
Reduced Complexity,
Increased Reliability Tailored Capabilities and
Smaller Footprint
Edge devices such as email security gateway appliances and
VPNs are typically high-availability devices that run for months Custom malware for edge devices may only include the
or years at a time without being rebooted. As such, many of capabilities required to achieve the attacker’s mission
these devices are put through rigorous testing regimes by the objectives. Malware used to exploit vulnerabilities may never be
manufacturer during development to ensure their stability. used again once the vulnerabilities are discovered and patched,
China-nexus malware developers take advantage of the as the cost to maintain and repurpose the code often outweighs
built-in functionality included in these systems, which benefits the benefits. By developing relatively simple malware that serves
them in several ways. In general, leveraging native capabilities only to provide the attackers with the desired functionality on
will enable attackers to reduce the overall complexity of the the target device, attackers are able to achieve their goals
malware by instead weaponizing existing features within that while minimizing their overall footprint. In the same vein, the
have been rigorously tested by the organization. For example, requirement for complex obfuscation is likely lessened since
for devices that use proprietary software components such the primary objective of the attacker is to remain undetected
as custom file formats or configuration files, attackers may entirely, rather than hinder the analysis of the malware once it
be able to leverage built-in functions to parse or process has been discovered. By the time the malware is discovered, the
these files rather than developing their own implementation. vulnerability and campaign would have already been exposed,
This concept is analogous to living-off-the-land, and is and the attacker’s operations typically come to a close.
particularly effective
on edge devices since Example: TABLEFLIP
Living off the land: Attacker
these native device
use of legitimate, pre-installed operations are likely After losing access to a FortiManager device during one
tools and software within a not being monitored incident due to access control lists change, UNC3886 adapted
target environment, notably to by network defenders to the situation by deploying a network traffic redirection utility
evade detection. and, as such, may named TABLEFLIP. TABLEFLIP passively listens on all active
go unnoticed. interfaces for specialized command packets that contain an
XOR encoded IP address and port to redirect traffic to using
iptables commands. UNC3886 deployed TABLEFLIP alongside
the publicly available REPTILE rootkit to act as a reverse shell,
and successfully gained access back to the FortiManager
device. The ability to produce purpose-built malware in response
to changes in an ongoing operation places defenders at a
disadvantage when facing capable and agile attackers with
nation-state backing.

Special Report: Mandiant M-Trends 2024 63
Activity after internet access restrictions implemented In-Depth Knowledge of Edge Devices
to FortiManager
Mandiant has observed several instances where China-nexus
attackers demonstrated a high level of in-depth knowledge when
Attacker
targeting edge devices. The degree of knowledge spanned not
only the malware used during the attack, but also the zero-day
Attacker was unable 1 vulnerabilities used to gain access to these devices.
to connect directly to
FortiManager from
internet due to newly Example: DEPTHCHARGE
implemented restrictions
4 Attacker interacted with
DEPTHCHARGE is a passive backdoor that Mandiant observed
TABLEFLIP to implement
2 Attacker interacted Iptables traffic redirection UNC4841 begin to deploy about one week after Barracuda’s
with THINCRUST on the rules to REPTILE port
FortiManager via initial public notification of the ESG zero-day campaign.
CASTLETAP on a
compromised FortiGate This was followed by more rapid deployment to what
Mandiant assessed were high-value targets, once Barracuda
announced plans to replace affected devices. The timing of
Firewall REPTILE connected 5
back to C2 providing the accelerated deployment suggests that UNC4841 may have
a reverse shell to
FortiManager anticipated this, and was prepared for remediation efforts
Attacker installed TABLEFLIP
with tooling and tactics, techniques and procedures (TTPs)
traffic redirection tool and
REPTILE backdoor on designed to enable them to continue operations in the face of
FortiManager to bypass
3 internet access restrictions attempts to disrupt their access to target networks.
Several aspects of DEPTHCHARGE and its execution chain
FortiManager
demonstrated an intimate knowledge of the Barracuda
ESG device and its software components. Most notable
was that the attacker had identified a method for malware
persistence inside the configuration database for the
Attribution Challenges
appliance, which would result in it being present in exported
Custom malware developed for edge devices may stifle backup configurations. This meant that device owners looking
attribution for cyber threat intelligence analysts. These to set up a clean device would unknowingly export backup
malware families, and potentially the entire ecosystem, configurations containing DEPTHCHARGE persistence, and
could be almost entirely unique when compared to existing in-turn infect their clean appliances when attempting to
malware because of the target operating system and tailored restore their configuration.
capabilities. As such, they may not contain code or other
Perhaps an even more intricate display of UNC4841’s
overlaps analysts traditionally find between related malware
knowledge of the inner workings of the appliance was the
families that contribute to the technical attribution analysis.
method through which DEPTHCHARGE achieved command
execution from a trigger inside the MySQL configuration
Example: SEASPRAY and WHIRLPOOL
database after it had been imported. UNC4841 understood
that completely separate components of the ESG’s codebase
SEASPRAY is a launcher written in Lua that UNC4841 injected
accessed files using the two-argument form of Perl’s open()
into legitimate Barracuda Email Security Gateway (ESG)
function, and that they could craft a special filename that
modules. SEASPRAY registers an event handler for incoming
would result in commands being executed on the appliance.
emails, and launches an external binary, which Mandiant
By having the MySQL trigger drop a file that induces this
tracks as WHIRLPOOL, when certain markers are present.
command execution, UNC4841 was able to chain these
WHIRLPOOL is a simple TLS reverse shell utility that receives
techniques together to have DEPTHCHARGE dropped and
a C2 IP address and port to connect to from SEASPRAY
executed upon import of a backup configuration on a new
at runtime. Because SEASPRAY was a relatively simple
appliance. This effectively enabled UNC4841 to survive
implementation that consisted of a few lines of code that
through a complete device replacement in the small number
were specific to the Barracuda ESG appliances, it did not offer
of cases where this occurred.
much value in terms of attribution. Similarly, WHIRLPOOL was
a simple and generic TLS reverse shell that did not contain
any embedded C2 server information that could be analyzed.
Usage of such malware on edge devices presented significant
challenges for analysts performing attribution analysis.

Special Report: Mandiant M-Trends 2024 64
| ESG  | MySQL Trigger Drops |     |              | Contains | DEPTHCHARGE  |     |     |
| ---- | ------------------- | --- | ------------ | -------- | ------------ | --- | --- |
|      |                     |     | TAR Archive  |          | Backdoor     |     |     |
Configuration
|          |     |     | /var/tmp/r |     | /usr64/llb/ |                       |     |
| -------- | --- | --- | ---------- | --- | ----------- | --------------------- | --- |
| Database | M   |     |            |     | llbutll.so  | Executes via Pre-load |     |
ySQ
|     | L Trigger D |      |              | C ontains |     |          |     |
| --- | ----------- | ---- | ------------ | --------- | --- | -------- | --- |
|     |             | rops | Decompresses |           |     | Installs |     |
SMTP
|     |     |     | Launcher Script  |          |                  |                      | Configuration  |
| --- | --- | --- | ---------------- | -------- | ---------------- | -------------------- | -------------- |
|     |     |     |                  | Executes |                  | Installs Persistence |                |
|     |     |     | /root/machine    |          | Installer Script |                      | /home/product/ |
|     |     |     | ‛echo -n         |          | /var/tmp/run.sh  |                      | code/firmware/ |
erl
|     |     |      | Y2htb2... |     |     |     | c ur r e n t /sb in / |
| --- | --- | ---- | --------- | --- | --- | --- | --------------------- |
|     |     | g  P |           |     |     |     | sm t p c t i          |
a r C
|     |     | w o- o d |     |     |     | reates |     |
| --- | --- | -------- | --- | --- | --- | ------ | --- |
  t t h
|     |  v ia         | m e |     |     |     |         | P e r i o d i c a lly  Installs  |
| --- | ------------- | --- | --- | --- | --- | ------- | -------------------------------- |
|     | s (           | )   |     |     |     | Creates |                                  |
|     | Execute e n   |     |     |     |     |         | P e r s is t e n c e             |
o p
|     |     |     |     |     | Launcher Script  |     | Persistence  |
| --- | --- | --- | --- | --- | ---------------- | --- | ------------ |
Other
|     |     |     | Executes |     | /etc/barracuda/ | Executes | Script |
| --- | --- | --- | -------- | --- | --------------- | -------- | ------ |
components of
| the Barracuda  |     |     |     |     | systemctl/   |     | /usr64/share/ |
| -------------- | --- | --- | --- | --- | ------------ | --- | ------------- |
|                |     |     |     |     | S92badlocks_ |     | gdb/syscalls/ |
ESG codebase
|     |     |     |     |     | notify |     | l686-linux.xml |
| --- | --- | --- | --- | --- | ------ | --- | -------------- |
Custom Malware for
hosts present in the virtualized environment. While the client/
server communication socket has connection-oriented and
Hypervisors connectionless variants very similar to TCP and UDP, it is
invisible to commonly used networking tools such as tcpdump,
netstat, nmap, and Wireshark without custom configurations,
As cloud computing has grown in popularity over the years,
hypervisors have subsequently become commonplace  as it belongs to a different socket address family.
within modern infrastructures. However, while instrumenting
UNC3886 used a novel persistence technique to deploy the
endpoint visibility on the guest virtual machines is relatively
VIRTUALPITA backdoor using vSphere Installation Bundles
easy, instrumenting visibility on the hypervisor itself can
(“VIBs”). Mandiant had not previously observed this technique
present substantial challenges. As with network edge devices,  for deploying malware or persistence, which suggests
Type 1 hypervisors commonly run on operating systems
UNC3886 spent significant resources to understand the
versions that are rarely supported by EDR vendors. Not
inner workings of VMware technologies, especially the VMCI
surprisingly, given the low visibility yet excessively high target
sockets for circumventing security restrictions. Furthermore,
value of a hypervisor, Mandiant has observed China-nexus
VIRTUALPITA was used to pass arbitrary commands to guest
attackers targeting hypervisors as well.  VMs without being logged on the host. These commands then
Hypervisor technologies, such as VMware’s ESXi, use Virtual  get executed on the guest VM with the vmtoolsd.exe process
where they are then observed in the Windows event logs.
Machine Communication Interface (VMCI) sockets to facilitate
communication between the bare-metal host and the guest  VIRTUALPITA also sets the HISTFILE to 0, which would remove
operating systems. Mandiant has observed attackers leverage  any terminal history on the host system, leaving behind little
forensics evidence.
VMCI sockets for lateral movement and continued persistence
within targeted environments. UNC3886 utilized backdoors
such as VIRTUALPITA, and took advantage of VMCI-based  ESXi Hypervisors vmtoolsd.exe
channels to communicate from the ESXi host to the guest
virtual machines (VM). Since the traffic over the virtualized
layer is localized to the bare metal machine, there are no  VIRTUALPITA  Command Execution
security mechanisms restricting any guest VM or ESXi host  and VIRTUALPIE  Guest machines
|     |     |     |     | samples listening  |     | VISUALIZATION LAYER | running under  |
| --- | --- | --- | --- | ------------------ | --- | ------------------- | -------------- |
from initiating a connection with the other, essentially  for inbound  EXSi Hypervisors
bypassing any network segmentation. Additionally, traffic  connections File Transfer
cannot be monitored outside of the guest VMs and ESXi

Special Report: Mandiant M-Trends 2024 65
Recommendations Outlook
The most critical strategy for protecting against such attacks Despite the amount of resourcing required, Chinese espionage
is maintaining proper patch management to mitigate the risk groups are almost certainly going to continue investing in the
of exploitation of known vulnerabilities. Applying the most acquisition of zero-day exploits and platform-specific tooling.
recent patch is the best way to limit any unexpected tampering Mandiant expects that we will continue to see targeting of
or modification of the appliance. For zero-day vulnerabilities, edge devices and platforms that traditionally lack EDR and
where exploitation is unlikely to be detected, a defense-in-depth other security solutions due to the challenges associated with
approach provides the best chances of surfacing evidence of discovery and investigation of compromise. Exploitation of
the malicious activity further in the attack lifecycle. these devices will continue to be an attractive initial access
vector for Chinese espionage groups to remain undetected and
If an organization has identified that they were operating
maintain persistence into target environments.
vulnerable devices and may have been compromised,
Mandiant recommends performing an investigation and It is also likely that we will continue to see the deployment
hunting activities within their networks. An investigation of custom malware ecosystems by Chinese espionage
may include, but is not limited to, the following: groups that are tailored for the device and operation at hand.
This approach provides several advantages such as the
• Scanning potentially impacted devices with publicly
increased ability to remain undetected, reduced complexity
available tools such as IOC scanners to identify evidence
and increased reliability, and a reduced malware footprint.
of compromise.
Additionally, it presents challenges to technical attribution
• Sweeping the entire environment for known IOCs. being performed by threat intelligence analysts.
• Reviewing network logs for signs of data theft and lateral Organizations must remain vigilant and ensure that they’re
movement. not only monitoring their networks at the operating system
• Reviewing network logs for abnormal logins or internal layer, but also continue to patch, maintain and, where possible,
traffic from edge devices. monitor the appliances that are running the underlying
infrastructure of their networks.
• Capturing a forensic image of the impacted appliance and
conducting a forensic analysis.
• Applying any malware signatures (e.g. YARA rules) to
appliance images to assist forensic investigators.
Organizations should also consider implementation of security
controls detailed in architecture hardening guidance provided
by security vendors. Mandiant has previously provided such
documentation for the Barracuda ESG event.26

Special Report: Mandiant M-Trends 2024 66
Attacker Operations Involving Zero-Days
Vary Depending on Motivation
In the ever-evolving landscape of cybersecurity, zero-day exploits remain a potent weapon
Zero-day: Vulnerabilities
in the hands of attackers. These vulnerabilities, unknown to software vendors, can provide
disclosed before patches
attackers with a stealthy means to gain unauthorized access to systems and sensitive data.
are made available.
In 2023, we tracked a combined total of 97 unique zero-day vulnerabilities exploited in-the-wild,
surpassing the volume tracked in 2022 by nearly 56%. People’s Republic of China (PRC) cyber espionage groups were the most
prolific attackers to exploit zero-days in 2023, and demonstrated a focus on stealth in their zero-day exploitation campaigns. The
state-sponsored groups tracked by Mandiant primarily utilize zero-days for intelligence gathering and strategic advantage.
Another consistent component of cyber espionage Two case studies, derived from frontline Mandiant
exploitation has been the rise of commercial commercial engagements, exemplify the varying behavior of attackers
surveillance vendors selling what are often turnkey or off-the- when driven by distinct objectives. The financially motivated
shelf capabilities. In many instances, these vendors offer not campaign that exploited Progress Software’s MOVEit Transfer
just the technical expertise to build an exploit chain, but also demonstrates the adaptability and speed of financially
the subsequent tools necessary to identify and exfiltrate data motivated attackers. In contrast, the espionage-driven
from the targeted victim. The growth of these capabilities campaign that targeted the Barracuda Email Security Gateway
suggests internal expertise is no longer required to exploit (ESG) highlights the persistence and sophistication of state-
zero-day vulnerabilities. This expands the access to zero- sponsored groups. These case studies exemplify the varied
day exploits for attackers, even if they lack the technical tactics, techniques, and procedures (TTPs) of two groups
sophistication to conduct zero-day research. that have distinctly different objectives, but prosecute those
objectives with similar ingenuity and adaptability.
At the same time, financially motivated attackers have
continued to embrace zero-days, aiming to infiltrate systems
and steal valuable data for financial gain. During 2023,
Cybercrime Campaign
financially motivated attackers and espionage groups appear
to represent roughly the same proportion of total zero-
Case Study: MOVEit
days exploited as they had in the previous two years. FIN11,
a financially motivated group active since at least 2016,
exploited two zero-days in 2023 in widespread campaigns. In May 2023, Mandiant observed the exploitation of CVE-2023-
FIN11’s investment in developing zero-days demonstrates their 34362,27 a zero-day vulnerability in Progress’s managed file
continued sophistication. Zero-day vulnerability research is a transfer solution MOVEit Transfer. This vulnerability, affecting
time and resource intensive process, and FIN11’s exploitation all MOVEit Transfer versions prior to May 31, 2023, allowed
of multiple zero-day vulnerabilities indicates the group has attackers to gain unauthorized access to MOVEit Transfer’s
consistent access to both. Notably, FIN11 has frequently database, potentially leading to data breaches and financial
targeted file transfer applications, which can provide quick losses. To exploit CVE-2023-34362, the attacker had to send
and efficient access to large amounts of sensitive data a specially crafted request to a vulnerable server, which
without the need for lateral movement within a victim network. injected malicious SQL statements into application queries on
the vulnerable systems. After gaining access to a vulnerable
The diverse motivations of attackers translate into distinct
application’s database, the attacker could perform additional
approaches to the utilization of zero-day exploits. Espionage
actions to gain elevated privileges and execute arbitrary
groups prioritizing stealth and long-term access may employ
code, including accessing, modifying or deleting data within
zero-days sparingly, and meticulously craft exploits to
the database. Mandiant investigated 31 attacks related to
minimize detection. Financially motivated attackers, on the
this vulnerability, providing valuable insights into the TTPs
other hand, often prioritize speed and efficiency, potentially
employed by FIN11, to which we’ve attributed all exploitation.
sacrificing stealth for quicker returns and wider exploitation.
Mandiant’s analysis revealed a pattern of automated attacks,
during which FIN11 appeared to focus on speed and efficiency
of exploitation. FIN11’s approach to campaigns has evolved
to become more sophisticated, and pose greater risks to
targeted organizations.

Special Report: Mandiant M-Trends 2024 67
FIN11’s Attack Campaign Chinese cyber espionage activity, targeted Barracuda ESGs
through a remote command injection vulnerability (CVE-2023-
FIN11 emerged as the key player exploiting the MOVEit 2868), which was publicly disclosed in May 2023. However,
Transfer zero-day. Mandiant’s investigations revealed that Mandiant investigations identified evidence of exploitation
FIN11 began testing the vulnerability as early as April 2022. dating back to at least October 2022. UNC4841 exploited ESG
However, public reporting indicates testing might have begun appliances by taking advantage of a flaw in the parsing logic for
even earlier. Testing likely continued until a reliable exploit and processing of TAR files. By formatting TAR files in a particular
means for data exfiltration was developed. way, UNC4841 was able to trigger a remote command injection
attack that enabled them to execute system commands.
Beginning in May 2023, FIN11’s attack methodology primarily
UNC4841 carefully crafted their attack strategy, employing
involved the deployment of web-based backdoors, data
emails cleverly designed to appear as low quality spam, and
enumeration, and data theft. Upon gaining initial access,
including malicious TAR archive attachments. The filenames
FIN11 deployed a web-based backdoor, which Mandiant
included in the TAR archive email attachments contained
tracks as LEMURLOOT, on compromised systems. These
malicious commands, which were leveraged to establish
backdoors masqueraded as legitimate software components,
a foothold on vulnerable appliances. After gaining access,
and provided functionality for the enumeration and theft of
UNC4841 deployed a wide range of second-stage backdoors
data. FIN11 executed commands through LEMURLOOT to
specifically tailored to Barracuda ESGs to establish long-term
enumerate files and folders, retrieve configuration information,
access, enabling them to conduct their espionage activities
and create or delete a user with a hard-coded name.
undetected for more than eight months.
Impact and Remediation
Stealing Sensitive Data with Precision
Nearly 2,600 organizations across various sectors and
With long-term access firmly established, UNC4841 focused
industries were targeted by FIN11 during this campaign.
on quietly stealing sensitive data from targeted organizations.
The scale of the attacks further indicates that FIN11 relied on
Their tactics centered on harvesting email from the ESG’s
automated methods, as it would be impractical for them to
temporary mail storage component, which enabled them to
engage in hands-on-keyboard intrusions on such a broad scale.
conduct broad email collection on compromised appliances.
Based on data posted on the FIN11 data leak site , FIN11 stole
UNC4841 also targeted email collection through shell scripts,
terabytes of potentially sensitive data during their campaign.
which targeted specific email domains and users deemed to
Mandiant did not identify evidence of lateral movement during be of strategic importance to China. Additionally, Mandiant
any of the investigations related to FIN11’s use of the MOVEit observed UNC4841 targeting email being sent to Barracuda
Transfer vulnerability. It is likely that FIN11’s primary objective appliances for collection as they may originate from sources
was the immediate theft of data rather than establishing long- of particular intelligence value. The staging file naming
term persistence or compromising additional systems within conventions utilized by UNC4841 throughout the campaign
the target networks. Access to file transfer appliances likely were indicative of a large-scale espionage operation.
provided FIN11 with sufficient access to sensitive data they UNC4841 primarily staged data in the /mail/tmp/ directory
could use to extort victims without needing to move laterally in and utilized a consistent file naming convention containing
the network. three letters corresponding to the victim organization followed
by a number.
Remediation efforts surrounding FIN11’s targeting of MOVEit
Transfer appliances involved applying a sequence of patches
Targeting Trends
released by Progress Software. Organizations were urged
to prioritize patching and to implement robust cybersecurity
UNC4841’s targeting patterns evolved over the campaign,
measures to safeguard against similar attacks.
which lasted longer than eight months. While initially
focusing on government organizations, as the campaign
progressed, UNC4841 expanded their reach to include
Espionage Campaign organizations in the information technology sector, as well
as a wide range of others. After the public notification of the
Case Study: Barracuda vulnerability, UNC4841 prioritized government agencies and
high-tech organizations for deployment of specific malware
PRC cyber espionage groups conducted multiple high-profile families. UNC4841 deployed a series of backdoors across
zero-day exploitation campaigns in 2023. One of the most organizations in the post notification period in order to
notable, and likely the most widespread, was a campaign maintain access and continue operation.
targeting Barracuda ESG appliances.28 UNC4841, a cluster of

Special Report: Mandiant M-Trends 2024 68
Mitigating the Threat
suspicious activity stemming from edge appliances. While
On May 31, 2023, Barracuda strongly advised organizations defenders cannot anticipate a zero-day, these measures can
to replace all compromised ESGs immediately regardless help expose other security flaws that could allow an attacker
of patch level. This incident underscores the importance to more easily move throughout a network or escalate
of proactive cybersecurity measures, including prompt privileges. Limiting the damage and breadth of an attack from
vulnerability patching, regular security audits, and continuous undisclosed vulnerabilities helps limit the risks organizations
monitoring of networks for attempted lateral movement or face as attackers evolve.
A Comparative Analysis: Lessons Learned and the
Evolving Threat Landscape
The campaigns targeting MOVEit Transfer and Barracuda ESG vulnerabilities highlight the evolving threat landscape, and the
stark differences between how financially motivated and espionage-driven attackers operationalize the use of zero-day exploits.
FIN11 prioritized a fast and efficient approach to its exploitation of MOVEit, targeting a large number of organizations for brief but
efficient access to sensitive data.
Feature Financially Motivated Espionage
Quantity vs Quality of Victims Vastly more victims (reportedly over 2,600) Relatively few victims (~5% of vulnerable
appliances)
Approach to Weaponization o f CVE Quick monetization Sustained intelligence gathering
Impact Loss of PII, potential exposure of trade Implications to national security, targeted
secrets, impact on personal privacy and attacks on government organizations
business operations
Response/Containment Requires minimizing data exfiltration and Requires thorough understanding of the
preventing ransomware deployment compromise, attacker tactics, and malware
detection
Meanwhile, UNC4841 exhibited a more meticulous and Organizations that have an existing incident response plan
targeted approach during its Barracuda ESG exploitation, and broad environmental monitoring are often better prepared
seeking long-term, surreptitious access to sensitive data for to assess the potential impact of a vulnerability on their
intelligence purposes. environment. Layering network segmentation and logging
with advanced endpoint detection and response solutions
The means through which various attackers have historically
provides organizations with an efficient means through which
acquired and leveraged zero-day exploits should inform the
investigations can be started and brought to a swift close.
decision-making and prioritization for organizations that may
become future targets. While there is no reliable way to defend Similarly, thoroughly evaluating the security practices and
against zero-day exploits, organizations can mitigate risk network requirements for vendors prior to deploying hardware
by working to protect and segregate critical systems, while or software into the environment allows defenders to build a
also ensuring they have the visibility needed for continued quality baseline of what should be considered “normal” use.
monitoring of suspicious activity. Vendor vetting also allows for the creation of comprehensive
detection mechanisms as the definition of non-standard
Organizations traditionally prioritize patching by risk scores,
use is clarified. Any detections for non-standard use within
with a higher risk score often getting patched prior to
the context of a vendor’s product should be prioritized and
those with lower risk scores. However, evidence of active
investigated to ensure the legitimacy of the actions on which
exploitation of a vulnerability should escalate patching
the detection fired. A blending of policy, threat intelligence,
priority,29 and affected organizations should launch an
and active monitoring can act as an early warning system for
immediate investigation into impact.
attackers leveraging zero-day vulnerabilities.

Special Report: Mandiant M-Trends 2024 69
Conclusion
Zero-day exploitation is no longer a niche capability accessible
to only a handful of attackers, and Mandiant anticipates
that the growth we have seen across the last few years will
continue. The rise of zero-day exploitation by ransomware
and data theft extortion groups, continued state-sponsored
exploitation, and the growth of turnkey or off-the-shelf
capabilities that can be purchased from commercial
commercial surveillance vendors will continue to drive the
identification of zero-day vulnerabilities and exploits that
target them. By understanding the motivations and TTPs of
attackers, organizations can build defensive strategies that
prioritize the types of threats that are most likely to impact
their environments. Strengthening cybersecurity posture,
adopting robust vulnerability management practices, and
fostering a culture of security awareness are key steps in
safeguarding against zero-days. The MOVEit and Barracuda
campaigns offer a stark reminder that cyber threats are not
merely a nuisance, but a threat that demands our attention
and action. Defenders must adopt a proactive approach to
cybersecurity, recognizing that zero-day vulnerabilities are a
reality and that preparation reduces their impact.

Special Report: Mandiant M-Trends 2024 70
Evolution of Phishing Amid Shifting
Security Controls
In 2022, Microsoft moved to block by default the execution of macros in Office documents. This change effectively impeded
attackers’ ability to leverage this technique for code execution following initial access. Since then, Mandiant has observed
attackers moving to adopt new methods of initial access involving expanded payload selection, and highly effective social
engineering tactics. To circumvent security controls, attackers have begun to experiment with a variety of payload types,
including LNK files and weaponized Microsoft Office documents. Attackers also sought to move out of the traditional bounds
of targeting, and began to engage on platforms beyond email such as social media, SMS messaging, and other common
communications platforms. Mandiant also observed attackers exploit trusted relationships and communications through
techniques such as conversation hijacking, and by simply masquerading as internal users. These contemporary phishing
techniques challenge traditional security paradigms that have focused on user education, email gateway filtering, and multi-factor
authentication (MFA). When targeting users in 2023, attackers leveraged multiple types of phishing payloads and techniques
that fell outside of historical norms. Mandiant observed attackers leveraging code obfuscation, remote payload hosting, placing
dropper scripts within archive files, and bypassing email filtering controls.
Malware Delivery: led to the deployment of multiple backdoor types following
initial compromise, and have provided access for multiple
Old, Borrowed, and attackers as a precursor to ransomware operations. Beginning
in September 2023, the LNK files weaponized by UNC2500
New Techniques contained commands that leveraged the built-in cURL utility
to download and execute a Visual Basic script hosted at a
When targeting users in 2023, attackers leveraged multiple malicious URL leading to the deployment of various backdoors.
types of phishing payloads and techniques that fell outside of
Another threat group, UNC4814, sent spear-phishing emails
historical norms. Mandiant observed attackers leveraging code
to government and critical infrastructure targets in Ukraine
obfuscation, remote payload hosting, placing dropper scripts
between April and May 2023. These emails included
within archive files, and bypassing email filtering controls.
attachments that contained an obfuscated JavaScript
downloader. UNC4814 targeted organizations with a lure
Compressed Archive Files
referencing a convention hosted by the PAX organization
based in the Netherlands. Launching the obfuscated
Compressed archives such as the ZIP and RAR file formats
JavaScript downloader resulted in the execution of a
can be used as a container for malicious dropper files, and
PowerShell command, which installed a downloader.
provide password-based encryption capabilities that can
circumvent automated detection. Email security and firewall
Microsoft Office Documents
technologies can decompress specific archive file formats
to perform content inspection and policy enforcement during
When Microsoft announced their intent to block VBA Macros,
file transfer. However, sandbox analysis of unencrypted
Mandiant observed malware distribution methods shift to
archives may not occur rapidly enough to prevent the delivery
new delivery mechanisms within the ecosystem of Microsoft
of a malicious file to an end user. Similarly, archive files that
applications. Beginning in late January 2023, UNC2633
are encrypted using password protection, in effect, bypass
leveraged malicious OneNote files to distribute QAKBOT
automated file scanning. Following Microsoft’s move to
malware. These OneNote files would drop and execute a
disable macros by default in 2022, Mandiant observed multiple
Windows Script File to run additional malicious commands.
threat groups shift towards the inclusion of compressed
In February, Mandiant also observed FIN6 use CV-themed
archives as a means to bypass initial detection.
OneNote lures to distribute a payload consisting of a
UNC2500 moved away from macro-enabled Office documents downloader embedded in LNK files.
to other file types, including OneNote and LNK files, contained
Despite Microsoft blocking office macros by default, Mandiant
within password-protected ZIP archives. These files were
continued to observe attackers leverage Office documents
commonly delivered as attachments to emails or downloaded
to target users in 2023. Continued use of malicious macros
from OneDrive links, Google Drive URLs, and compromised
may reflect that some organizations maintain policies that
websites. UNC2500 phishing distribution campaigns have

Special Report: Mandiant M-Trends 2024 71
keep macros enabled due to reliance on macros for legitimate and exploitation away from email and perimeter network
business purposes. Since at least February 2023, the Russia- monitoring, where detections are most heavily focused.
nexus attacker Turla, tracked by Mandiant as UNC638, has likely Notably, they focused on areas where visibility is considerably
targeted Ukrainian military personnel using spear-phishing less common, including infiltrating target environment
emails containing Excel documents. The spreadsheets communication and messaging platforms, connecting over
attached to the emails contained embedded macros to install social media, and phishing mobile devices.
a .net backdoor on targeted machines. In April 2023, UNC1151
targeted Ukrainian government entities with a RAR archive Communication and
containing an Excel spreadsheet with a malicious macro that Messaging Platforms
dropped an embedded .net downloader payload.
Mandiant observed multiple attackers attempting to send
Hyperlinks in Email Body phishing messages to Microsoft Teams users by leveraging
and Attachments compromised internal accounts and external accounts.
In April 2023, UNC3944 used compromised internal O365
Mandiant has observed attackers leverage a notable technique accounts to target other internal users over Microsoft Teams.
in their attempts to bypass email security solutions. Instead The attackers pretended to be members of the organization’s
of including a malicious attachment, which may be defeated Human Resources department in order to persuade targeted
by scanning, attackers have started to include hyperlinks to users to access a spoofed O365 login page hosted on a
second-stage payloads. In some cases the hyperlinks are domain that included the name of the organization. The
included in innocuous attachments, whereas, in others, the attacker provided guidance to the users on how to access the
links are included in the message bodies. Email security login form, and provide their MFA code. Once the attacker was
solutions vary in how far they will follow hyperlinks and the authenticated as the compromised users, they registered new
depth of the scanning performed. MFA methods or updated the user’s phone number used to
receive MFA SMS codes.
Beginning in February 2023, Mandiant observed APT29
conduct multiple phishing campaigns against diplomatic In September 2023, UNC5051 used an external O365 tenant
entities using hyperlinks to host second-stage payloads. In account to target users with a Microsoft Teams chat request
one particular phishing campaign, APT29 attached a PDF that contained a malicious URL. Once accessed, the user was
masquerading as a wine-tasting event invite, which contained prompted to download a ZIP archive stored on an attacker-
a malicious embedded URL. In a separate instance targeting controlled SharePoint site. The ZIP archive contained a
diplomatic entities, APT29 embedded the URL directly in the LNK dropper masquerading as a PDF file that, when executed,
email body. Once a targeted user clicked on a URL within the launched a Visual Basic script downloader that used the built-
phishing email or PDF, an HTML dropper attachment, which in Windows cURL utility to download and execute a pre-
Mandiant tracks as ROOTSAW, would be downloaded to disk. compiled AutoIT script leading to installation of the
ROOTSAW leverages HTML smuggling in order to launch DARKGATE backdoor. Mandiant has identified multiple threat
JavaScript to decode and further execute embedded malware clusters incorporating the DARKGATE backdoor into their
within the attachment. Beginning in October 2023, Mandiant operations, including those that have provided initial access
observed FIN6 also leveraging this technique through social for ransomware intrusions.
media phishing messages containing a resume or job-themed
PDF. Once a targeted user opened the PDF, the user was Social Media
presented with a fake error message, which included a URL
Social media platforms provide attackers with additional
to an attacker-controlled domain.
data collection and phishing opportunities against users of
Social Engineering: target organizations. LinkedIn is a particularly popular choice
for attackers, which they use to target employees of specific
Leveraging Alternative companies. Due to LinkedIn’s status as a business-oriented
platform and the visibility it provides into employee names,
Platforms job titles, and responsibilities, attackers were able to build
more plausible lures for phishing campaigns.
As new technologies are created and deployed to defend In 2023, Mandiant identified multiple attackers adopting
against email-based phishing, attackers have undertaken fake LinkedIn personas and engaging with users of target
a natural process of identifying, trialing, and ultimately organizations over private messages. Beginning in May 2023,
leveraging new platforms to deliver lures to targets. Attackers UNC2970 used the LinkedIn platform to conduct spear-
have employed a variety of methods to move user interaction phishing operations using varied payload types, including

Special Report: Mandiant M-Trends 2024 72
container files, to compromise employees of target Between September and October 2023, UNC5092 used
organizations. Post-compromise activity included the compromised third-party email accounts to send phishing
execution of backdoors, and the targeted theft of information emails with an image file containing a QR code. The QR
in support of suspected espionage operations. In late June code contained an encoded URL that directed the user’s
2023, UNC4962 targeted users through LinkedIn private mobile device browser to a spoofed Microsoft login page for
messaging using themes related to corporate development credential theft. Mandiant subsequently observed UNC5092
projects and job roles. Message recipients were directed to conducting session token theft via adversary-in-the-middle
download a ZIP archive, hosted on cloud storage services, attacks to obtain additional authentication information.
that contained a Visual Basic script payload. That payload UNC5092 leveraged the obtained cloud access to conduct
executed a Windows Installer (MSI) package, and resulted in a wide variety of activities, including registering external
the execution of the DARKGATE backdoor. In October 2023, devices to enable MFA, accessing corporate email accounts
FIN6 also used the LinkedIn platform to send a URL to HR to scrutinize data, creating new email inbox rules, acquiring
recruiters of a target organization, which prompted them files from SharePoint, and sending fraudulent fund transfer
to download a PDF file hosted on a fake resume site. FIN6 phishing emails to internal users.
restricted access to the URL using filtering requirements,
including specific User-Agent strings and geofencing. Users SMS Phishing (“Smishing”)
who met the criteria
attackers can target users through SMS phishing (smishing),
were served a ZIP
Geofencing: Virtual boundaries which is a technique that takes advantage of the internet-
archive containing a
around specific geographic connected nature of mobile devices to load web content such
malicious LNK file,
locations that attackers will as spoofed login pages for credential theft. In 2023, Mandiant
which, in turn, led to
use to only target individuals in responded to multiple incidents involving SMS phishing.
the instantiation of
certain regions.
both a downloader In one October 2023 instance, a attacker, masquerading as
and a backdoor. Helpdesk members of a third-party financial institution, sent
SMS messages that directed recipients to a spoofed web
QR Code Phishing (“Quishing”)
page from their corporate systems. Users who accessed
the malicious web page were prompted to install AnyDesk
Quick Response codes (QR codes) are a type of barcode
remote access software on their corporate systems. Once
containing encoded data, such as URLs, that can be scanned
the attacker gained remote access to targeted systems, they
with mobile devices. Web browser usage on mobile devices is
navigated to multiple web pages related to the users’ third-
not commonly collected or monitored, which makes it difficult
party financial institution account with the intent of registering
to determine when users interact with a phishing website. By
new mobile application access, and stealing money through
encoding a malicious URL in a QR code image and embedding it
funds transfers.
within a phishing email, attackers can circumvent email security
scanning that relies on detecting hyperlinks within the email Mandiant has also observed UNC3944 use SMS phishing
message body. Users may also find it challenging to confirm campaigns against employees of targeted organizations to
the authenticity of a URL or web page when viewing it through obtain credentials in order to gain and escalate access to
a mobile device browser compared to a desktop browser client. the environments. Starting in mid-2023, Mandiant identified
In 2023, attackers included QR codes in phishing emails by UNC3944 leveraging a new phishing kit that delivers phishing
embedding them within an attached PDF or image file, and pages designed to appear as if they belong to the targeted
prompting the email recipient to scan the barcode to retrieve organization, and using registered domains that include the
information such as an invoice or a document. targeted organization name in combination with “-sso” or
“servicenow” in the domain. Follow-on access by UNC3944
Since September 2023, Mandiant has observed UNC5103
has typically involved targeting of cloud resources to
leveraging QR codes to direct phishing email recipients to
establish a foothold for data theft and monetization, but in
websites masquerading as the State Taxation Administration
2023 this attacker shifted tactics to include data extortion
(STA) of the People’s Republic of China. The attacker attached
and ransomware.
a Microsoft Word document to the phishing email that, when
opened, would display a malicious QR code with instructions
Detection and Mitigation
to begin a tax refund application. Users who visited the
spoofed STA website from a mobile device were prompted When user credentials are successfully compromised
to provide personal information, including name, personal through alternative platform phishing such as involving
identification number, and bank account information. SMS or QR codes, the initial discovery of compromise can
often involve cloud security alerts for risky sign-in events,

Special Report: Mandiant M-Trends 2024 73
mailbox rule creation, suspicious MFA device registration, sent over Microsoft Teams under the MessageURLs field
or internal and external users reporting suspicious emails within the MessageCreatedHasLink Operation. Common
originating from a compromised user account within the mitigation approaches to reduce the threat of alternative
organization. Detection strategies may include generating platform phishing include specifying which Microsoft 365
alerts for the aforementioned activity. Platform logs may organizations are trusted and allowed to chat with internal
also record messages or URLs transmitted between users users over Microsoft Teams, deploying phishing-resistant
that could be proactively analyzed for suspicious content. MFA methods, and other recommendations detailed within
For example, the Microsoft 365 audit log can record URLs Microsoft security guides.30
Detection Detection
Pseudocode Description MITRE
Opportunity Name
File File Logsource = Web Proxy Alert when anomalous, executable file T1566.002
downloads— Download— Eventtype = file download extensions are observed being downloaded.
Web Proxy Executable Filetype = [exe, lnk, vb, …]
File File Logsource = Web Proxy Even when password protected, many T1566.002
downloads— Download— archives still expose a directory of their
Eventtype = file download
Web Proxy Container contents. Some tools may include archive
contains Filetype = [zip, rar…] contents in their log event metadata. Alert
Executable when an archive contains executable files.
Archive_Contents = [exe, vb,
com, bat, js, …]
File File Download Logsource = Web Proxy If your organization rarely interacts with T1566.002
downloads— from External other organizations through cloud storage,
Eventtype = file download
Web Proxy Cloud Storage alert to use of external org’s cloud storage.
Sourcedomain = [*.onedrive. Mark as informational downloads from
com, drive.google.com, approved domains.
*.sharepoint.com, …]
File write— Creation of Logsource = endpoint Look for the creation of LNK files that would T1566.002
Endpoint suspicious be used to execute scripting environments
Eventtype = file creation
LNK file or launch tools that download contents from
Filetype = lnk the internet. Some endpoint detection and
response tools and Sysmon can provide this
Contents contain (cscript or
insight.
wscript or cmd or powershell or
curl or wget or bitsadmin or …)
File write— Creation of Logsource = endpoint Eventtype WSF files may be rare in your environment. If T1059
Endpoint WSF files = file creation so, alert to the creation of any such files.
Filetype = wsf

Special Report: Mandiant M-Trends 2024 74
Continued
Detection Detection
Pseudocode Description MITRE
Opportunity Name
File write— Creation Logsource = endpoint Most organizations no longer use the T1566.001
Endpoint of office antiquated office document format. Alert
Eventtype = file creation
files that when these file types are written to disk. Also
may include Filetype = [doc, docm, xls, xlsm, alert when macro specific document types
macros …] are written.
Email Email contains Logsource = email Most organizations no longer use the T1566.001
Security office files antiquated office document format. Macro
Eventtype = email
Gateway that may oriented attachments should be blocked,
include Attachment=true otherwise alert and investigate.
macros
Filetype = [doc, docm, xls, clsm, …]
Endpoint Use of cURL Logsource = endpoint Alert to highly anomalous use of cURL on T1204.002
Execution on non power Windows endpoints in the organization.
Eventtype = process start
user endpoint
Filename = curl.exe
NOT user = [list of power users…]
Endpoint Use of MSI Logsource = endpoint Alert to execution of MSI files. T1204.002
Execution packages
Eventtype = process start
Filename = *.msi
Teams Suspicious Logsource = M365 Alert to urls sent over teams that are likely T1534
Messages link sent referencing a lookalike domain in order to
Eventtype =
between capture more accounts.
MessageCreatedHasLink
Teams users
MessageURL contains [strings
similar to org’s domain]
Network Network Logsource = [dns, webproxy] Alert to dns queries or web traffic to domains T1583.001
Connection traffic to a domain contains [strings similar with suspicious strings. E.g. ex4mple[.]com
lookalike to org’s domain] instead of example.com.
domain
MFA Changes Change or Logsource = MFA Changes to a user’s phone number in their T1098.005
addition to MFA profile should be rare. Alert and verify
Eventtype = [change phone, add
user’s MFA with the user.
phone]
Conclusion stricter technical controls for authentication, and the detection
of suspicious access. Often, an infection chain can involve
more than one attacker, with separate groups responsible for
Attackers have advanced the effectiveness of their techniques
the initial phishing access and control of a backdoor, and only a
beyond the scope of what is covered by traditional anti-phishing
brief overlap in operations. Having a comprehensive detection
guidance. User awareness concepts such as “only interact
and threat hunting strategy focused on behavioral indicators
with emails from trusted senders” are no longer effective
across all stages of the intrusion lifecycle can lead to faster
against attackers’ use of compromised third-party accounts,
identification of novel initial access methods. Early detection of
conversation hijacking, internal phishing, and interactive social
intrusion activity and rapid system containment are critical to
engineering. User devices outside the visibility of organizations
limiting impact from security incidents.
are also being targeted, which drives the need for implementing

Special Report: Mandiant M-Trends 2024 75
How Attackers Leverage AiTM to
Overcome MFA
Mandiant has observed an increase in compromises against cloud-based identities configured with multi-factor authentication
(MFA). As the adoption of MFA becomes commonplace across organizations, attackers are becoming proficient in methodologies
capable of overcoming weaknesses in widely-adopted MFA methods. Most notable is the increasing adoption of web proxy or
adversary-in-the-middle (AiTM) phishing pages, which are capable of rendering most MFA implementations ineffective by stealing
sensitive login session tokens.
Common MFA Methods
MFA solutions often provide a variety of mechanisms for the management and approval of authentication requests. While
mechanisms exist that are resistant to AiTM phishing, they often require additional infrastructure and overhead. However, the
most commonly employed MFA mechanisms are the ones that are susceptible to attackers leveraging AiTM phishing.
MFA Type Description
Push notification Phone call or mobile application based prompt that only requires a user to accept a phone app push
notification or press a key on their mobile device. Push notifications often lack context about the
resource being accessed and can enable MFA fatigue attacks, in which users are sent repeated
requests until the prompt is approved.
One-time password (OTP) / Code from a SMS or email message, or a time-bound code generated by a mobile application
Time-based one-time or hardware device that is input along with a username and password during or following
password (TOTP) authentication. SIM swapping and credential harvesting webforms are common methods of stealing
these codes, but they are also susceptible to exposure from seed theft or takeover of an account with
access to cloud-synced TOTP codes.
Push notification with number A push notification prompt generated on a user's mobile device that can only be accepted upon
matching verification inputting a code generated by the logon portal. This addresses abuse mechanisms associated with
MFA fatigue as well as TOTP code and seed theft.
Certificate-based
Authentication requiring X.509 certificate to be installed on devices. Resistant to AiTM phishing attacks.
authentication (CBA)
Hardware keys Physical devices compatible with the FIDO2 or U2F standard, which use public-key cryptography with
supported cloud authentication services. This standard requires the server requesting a key to match
the server tied to that key, therefore making it resistant to AiTM phishing attacks.

Special Report: Mandiant M-Trends 2024 76
Credential Harvesting
Detection and Mitigation
Evolved: Adversary-in- While AiTM phishing represents an evolution of attacker
capabilities in the face of stronger controls such as MFA,
the-Middle compromises through AiTM phishing pages and the ensuing
use of stolen session tokens provides defenders with
Attackers often leverage credential harvesting forms, or detection opportunities. Since AiTM phishing pages are
phishing pages, as a means to obtain logon credentials from designed to intercept and forward a targeted user’s login
their targets. These websites, which are designed to resemble information to a cloud authentication service, authentication
popular login portals, can forward to an attacker credentials logs will record the IP address associated with this phishing
and MFA codes submitted by the targeted user. During an infrastructure as the user’s source IP address. The attacker’s
investigation into a business email compromise, Mandiant IP address and associated User-Agent string, which may
observed an attacker operating a credential harvesting differ from the initial AiTM logon, will also be recorded when
form that forwarded credentials and time-based MFA codes authenticating with a stolen token. Defenders should continue
to a private Telegram channel. This instant notification of to monitor for anomalies, such as geographically infeasible or
stolen credentials provided the attacker an opportunity to unexpected source IP addresses, and logins originating from
successfully log in prior to the MFA code expiring, granting data centers.
initial access into the targeted account.
In nearly all of Mandiant’s investigations involving compromised
AiTM phishing pages go beyond typical credential harvesting cloud accounts, attackers were observed enrolling their own
forms, and use infrastructure designed to overcome commonly MFA methods shortly upon gaining initial access. Typically,
implemented MFA methods. Unlike traditional credential this was done by interacting with a self-service security portal.
harvesting forms, AiTM pages behave as a reverse web proxy While this activity isn’t exclusive to AiTM attacks and session
between the targeted user and the legitimate logon portal. token theft, it’s still worth highlighting as an effective detection
AiTM pages not only intercept credentials and MFA codes, but opportunity, especially if paired with other logon anomalies.
more critically, the post-authentication session token issued A regular review of new MFA registrations, as well as auditing
by the logon portal. These tokens can be used by an attacker accounts with multiple MFA methods configured, can reveal
to bypass security controls that are only evaluated on the events worth further investigation.
initial sign-in.
To best defend against AiTM attacks, organizations should
Compared to traditional credential harvesting forms, the pursue a combination of AiTM-resistant MFA methods
relative complexity of setting up AiTM phishing infrastructure and access policies. Most cloud authentication services
may have kept its adoption by attackers limited in the past. support access policies that can block logons based on
However, in 2023, Mandiant observed a marked increase of organization-defined locations, device management status, or
AiTM phishing pages in use by attackers. The acceleration an assessment of risk based on the account’s historical logon
of AiTM usage amongst attackers has likely been aided properties. When implementing these access policies, it is
by the availability of phishing-as-a-service offerings in the important to understand which can be applied continuously
cybercriminal underground. Such offerings can provide throughout the logon session. Typically, most access policies
less technically sophisticated attackers access to regularly are only applied at the initial token issuance stage, which will
maintained phishing infrastructure through which they can not offer protection against the use of previously stolen tokens.
launch complex campaigns.

Special Report: Mandiant M-Trends 2024 77
Detection Opportunity MITRE ATT&CK Rule Logic
Okta - Detect AiTM Phishing using T1078 T1556 eventType = "auth_via_mfa"
FastPass
AND result=FAILURE
AND reason="FastPass declined phishing attempt"
Azure - Change of T1098 LoggedByService="Authentication Methods"
Authentication Method T1556
AND Category="UserManagement"
AND OperationName="User registered security info"
M365 - Detects disabling of Multi T1556 LogSource = M365 Audit logs
Factor Authentication
AND Operation="*Disable Strong Authentication.*"
Device Registration without MFA T1078.004 Logsource = Azure sign in logs
AND resourceDisplayName = “Device Registration Service”
AND status = “Success”
AND NOT authenticationRequirement = “multifactorAuthentication”
Attempt to reset Okta MFA factors T1098 Logsource = Okta System events
for user
AND action = “user.mfa.factor.reset_all”
Conclusion
As AiTM phishing pages continue to grow in prevalence, many
organizations today still rely on security controls that do not
offer token theft protection. Furthermore, mitigating token
theft and stolen token usage does not presently fit into a
single, one-size-fits-all solution. Organizations can better
protect against AiTM token theft by implementing phishing-
resistant MFA methods and effective access policies, and
reduce the risk of stolen token use with policies that are
continuously evaluated during a logon session. If these
controls are paired with effective anomaly-based detection
methodologies, organizations can greatly reduce the risk of
phishing attacks and an attacker’s dwell time.

Special Report: Mandiant M-Trends 2024 78
Cloud Intrusion Trends
As enterprise cloud adoption and the use of hybrid cloud/on-premises environments continues to grow, adversaries have followed
similarly in their targeting. Attackers recognize the value of data stored in cloud environments, and the computing resources
available that could enable future malicious operations. Mandiant continues to observe attackers of varying motivations pivot to
cloud environments to target cloud-hosted data, and leverage cloud computing resources in their operations.
Targeting Identity Additionally, Mandiant observed attackers abuse the trusted
role of help desk and technical support personnel. In one case,
and Access Management phishing messages purporting to be from technical support
lured users into providing MFA approval for malicious signins
and Bypassing MFA to a cloud platform. In another case, the financially motivated
attacker UNC3944 relied heavily on social engineering to
Requirements obtain credentials of users with elevated privileges, leveraging
SMS phishing and placing phone calls to the targeted
Historically, to gain initial access to cloud and hybrid organization’s help desks to reset a user’s password or
environments, attackers have relied upon stolen credentials associated MFA device.31
and access tokens that did not require multi-factor
In 2023, we observed an increase in the use of targeted SIM
authentication (MFA). As security awareness and MFA
swapping to gain access to accounts. In cases where this was
adoption has increased in recent years, attackers have
effective, organizations sent time-based one-time password
placed an increasing emphasis on social engineering. During
MFA codes via SMS messages. In other cases, organizations
targeted social engineering campaigns, attackers lure users
used SMS to verify ownership of an account before sending a
into providing credentials and using innovative methods to
password recovery link. Financially motivated attackers have
circumvent MFA or exploit weaknesses in its implementation.
been observed leveraging SIM swapping to receive both types
Mandiant has observed increased usage of adversary-in- of SMS codes to facilitate an account takeover. A financially-
the-Middle (AiTM) techniques to bypass MFA requirements motivated threat cluster, UNC3786, routinely performed SIM
by capturing session tokens. In an AiTM campaign, the swapping to compromise credentials and gain access to
targeted user’s connection to the legitimate cloud service targeted organizations’ Okta and/or Microsoft 365 accounts.
is proxied through an attacker controlled server. By doing In one UNC3786 intrusion, while performing a SIM swap, the
so, the user’s credentials and MFA method are relayed to attacker sent spam SMS messages to the targeted user’s
the legitimate cloud service while the attacker can capture phone, likely in an attempt to distract the individual from
the access token returned to the user. There are a number notifications from their phone carrier related to the SIM swap.
of AiTM kits advertised by attackers that can help automate UNC3944 similarly leveraged SIM swapping to gain access to
the construction of convincing landing pages that mimic user credentials and SMS MFA codes.32
the legitimate cloud service logon page. In the majority of
Mandiant continues to observe attackers perform
business email compromise (BEC) cases Mandiant responded
password guessing attacks against cloud sign-in portals to
to in 2023, successfully targeted users had MFA configured,
identify accounts that do not have MFA configured. Often
but it was circumvented by an AiTM phishing campaign.
organizations will rely on users to self-enroll an MFA device.
Attackers are known to leverage social engineering to target This means that if an account does not already have MFA,
users, and Mandiant continues to observe the effectiveness the first successful password authentication will immediately
of these campaigns. An espionage-related investigation prompt to enroll an MFA device. We have seen espionage
revealed the use of a heavily tailored spear-phishing email that attackers perform these guessing attacks to find and take
impersonated an individual in the same industry as the target, over dormant accounts without MFA that should have been
and used legitimate content relevant to the user to build disabled, or service accounts with no need for MFA.
credibility. The email lured the targeted user to click a link
and enter their credentials to access protected information.
Once in possession of the username and password, the
attacker triggered a MFA push notification, which the targeted
user accepted.

Special Report: Mandiant M-Trends 2024 79
Weak Credential Storage Mandiant also saw attackers target cloud compute instances
to maintain stealthy persistence in target cloud environments.
In other cases, Mandiant observed attackers using credentials In multiple incidents the attackers created Azure Virtual
that were stored poorly to gain access to cloud environments. Machines (VMs) and assigned them public IP addresses.
In one incident, default configurations on an Internet accessible These attacker-created VMs did not have the organization’s
server led to the discovery and compromise of clear text mandated security and logging software installed on them.
AWS credentials, which allowed the attacker to gain access As such, the attackers gained unmonitored access to a trusted
to a target’s AWS environment. In another case, an attacker system inside of the organization’s virtual network or virtual
leveraged account credentials believed to have been stolen private cloud, which they then use to progress their intrusion.34
during a previous incident, enabling the attacker to gain access
Cloud compute instances often have network connectivity
to the targeted organization’s cloud-hosted code repository,
to organization on-premises networks via virtual private
which did not require MFA. Mandiant also responded to
network, and can provide an avenue for lateral movement.
an incident involving an attacker that accessed a targeted
On multiple occasions UNC3944 moved laterally from Azure
organization’s AWS environment using a leaked AWS access
console access into an Azure-hosted VM using the Special
key. The investigation revealed that the key likely originated
Administration Console to connect to VMs via serial console.
from a Docker container, hosted on an EC2 instance and owned
Attackers have employed malicious use of the Serial Console
by the organization, that was exposed to the internet. Copies
on Azure VMs to install third-party remote management
of the same key were also found in other public IP addressable
software, which provided them with persistent access to the
resources not owned by the targeted organization.
VM. This method of attack is unique in that it avoided many of
the traditional detection methods employed within Azure, and
provided the attacker with full administrative access to the VM.
Adversary Abuse of
Mandiant has also observed attackers target cloud
infrastructure for the specific purposes of cryptomining based
Cloud Services
on their perceived significant processing power. In one incident,
an attacker gained access to a targeted organization’s Google
After obtaining initial access to cloud environments, Mandiant
Cloud Platform (GCP) project via a leaked service account
observed adversaries abuse cloud native tools and services
key. After accessing the project, the attacker deployed more
to maintain access, move laterally, and ultimately accomplish
than 1,200 virtual machines with a startup script to execute a
mission objectives such as stealing data. By limiting
Monero cryptocurrency miner using the XMR-Stak miner.
themselves to preinstalled tooling, attackers can decrease
their operational profile, evade detection, and maintain Attackers also leveraged open-source offensive security
presence in cloud environments for longer periods of time. toolsets to survey the environment in some cases. Tools
such as Pacu, an open source AWS exploitation framework,
Mandiant has observed attackers using Azure Data Factory
and CloudFox, an open source command line tool that can
and AirByte to modify existing pipelines to steal data stored
enable the discovery of exploitable attack paths into cloud
in various integrated platforms such as data warehouses,
infrastructure, were seen in one case being leveraged to
storage blobs, and SQL databases. Specifically, attackers
perform automated reconnaissance. ScoutSuite, a cloud
have created pipeline jobs that export data from those data
security and auditing tool, was used in another case to
sources to an attacker-controlled SFTP server. The use of
access AWS API and Console to conduct operations, which
data factories provided the attackers with a stable and high-
included the deployment of a cryptocurrency dataminer in
bandwidth platform to copy large volumes of data.33
the AWS environment.
In 2023, Mandiant observed a financially-motivated attacker,
UNC3944, backdoor cloud identity providers (IDP) using
techniques that were previously only observed in use by Recommendations
espionage groups. In multiple investigations, UNC3944 gained
administrative access to Entra ID (formerly Azure AD) to
Mandiant continues to observe attackers targeting weakly
configure a rogue federated identity provider, which allowed
implemented identity management practices and credential
them to execute golden SAML attacks. The attacker could
storage to obtain legitimate credentials and circumvent
then authenticate to resources protected by Entra ID as any
MFA. As attackers have developed new methods to bypass
user in the organization without knowledge of their password
MFA, organizations need to implement changes to their
or possession of their MFA device. In one investigation,
authentication policies to maintain a strong security posture.
Mandiant observed UNC3944 target an organization’s Active
Phishing-resistant MFA methods have gained widespread
Directory Federated Services (ADFS) server, and execute
support by web browsers, operating systems, and cloud
Mimikatz in an attempt to obtain the token signing certificate
service providers. The two most commonly accepted
to conduct a golden SAML attack.

Special Report: Mandiant M-Trends 2024 80
phishing-resistant MFA methods are certificate-based Organizations should also consider implementing additional
authentication (CBA) and FIDO2 security keys. Organizations controls to restrict access to cloud resources to only trusted
can limit a attacker’s ability to circumvent MFA protections by devices. Each CSP supports this in some form although the
phasing out legacy MFA methods such as SMS, phone calls, exact language may differ. This can be done by using mobile
and TOTP codes in favor of these newer methods. device management (MDM) technologies to maintain device
state, and allow authentication only from enrolled devices.
In CBA, users are provisioned a certificate identifying them
If organizations require access to resources using untrusted
and their device as well as a corresponding private key. The
devices (for example, a hotel computer) they should put in
private key is used to prove the user’s identity to the cloud
place policies that restrict what can be accessed, and how.
service provider. The user is never prompted for the private
For example, users should not be able to access the cloud
key, and in fact they do not know it. Almost all end-user
administration console from an untrusted device. Similarly,
systems in use today contain a Trusted Platform Module
downloading documents on untrusted computers should be
(TPM), which is a separate chip that stores and manages
limited or restricted.
cryptographic keys securely, including the private key used in
CBA. The key material never leaves the hardware boundary
of the TPM, so it cannot be stolen by malware on the device.
When CBA is used, the connection is negotiated using mutual
TLS authentication, which resists most phishing methods
because the secret key is not known to the user, and they
are never prompted for it. Techniques that use AiTM are also
thwarted because when the attacker proxies a targeted user’s
login session they must terminate the TLS connection, which
will break CBA.
FIDO2 security keys rely on a similar security model as CBA
to be phishing resistant, with the major distinction being the
portability of the keys. With a FIDO2 security key, often a USB
device, the key material never leaves the hardware boundary
of the physical key. Users do not know and are not prompted
for the key’s value. Each website configured for FIDO2 has
a unique private key that is tied to a particular application.
If a user visits a phishing website, the browser will refuse to
prompt the user for their security key because the phishing
domain does not match any configured keys.
Cloud service providers (CSP) provide many tools to
organizations to help detect and prevent common cryptominer
schemes. First, all CSPs support authentication methods that
provide additional security features beyond access keys and
API secrets. Organizations should audit their cloud accounts
and establish a program to remove any access keys, especially
“root” or “superuser” access keys, and move towards modern
role-based programmatic access secrets. Additionally,
budgeting alerts and limits are a great way to monitor cloud
accounts for abnormal spending. This is often a high-fidelity
signal of a cryptocurrency scheme that has hijacked a cloud
account. Finally, consider using a “secure by default” design
for any new cloud environments. Secure by default bakes in
vendor best practices to reduce the attack surface.

Special Report: Mandiant M-Trends 2024 81
Artificial Intelligence in Red (and Purple)
Team Operations
In 1955, John McCarthy, a luminary of the fields of both computer science and cognitive science, coined the term “artificial
intelligence” to be “the science and engineering of making intelligent machines.” This research started as a way to make a machine
behave or perform like a human, but, in the modern landscape, the meaning has evolved to encompass machines that can learn
like a human. While the artificial intelligence (AI) systems imagined in popular science fiction are still quite far off, AI is currently in
a period of massive growth, investment, and potential. What started as logic machines with massive decision trees has expanded
to highly complex algorithms based on myriad statistics and large-scale compute power. Recently, the most topical of these
algorithms are those that are designed to produce something; these systems are commonly referred to as generative AI (gen AI).
Gen AI has captured recent interest and achievements following the release
Targeted attack lifecycle: The typical of multiple gen AI tools. Gen AI now creates content on scales previously
sequence of events taken by attackers unseen, and is assisting with fields that diverge from the purely technical
when conducting targeted operations. foundations of computer science. In cybersecurity, we have seen gen AI
revolutionize the field of detection engineering, where neural networks and
machine learning algorithms now form the heart of a variety of detection and
response toolsets. However, an area where we have yet to see substantial adoption, yet has the potential to yield significant gains,
is in the field of proactive security and red team assessments.
During a red team assessment, Mandiant experts evaluate the capabilities of a customer’s security programs by simulating real-
world attack scenarios. Mandiant has observed that attacker usage of AI has largely been limited to the Initial Access stage of the
Targeted Attack Lifecycle. Specifically, usage has been limited to social engineering and information operations. Mandiant’s Red
Team has leveraged gen AI in similar fashion, seeing the greatest growth in adoption when leveraging AI to gain Initial Access to
client environments.
Social Engineering Pretexts Rapid Tool Development
One of the most prominent examples of gen AI usage within red Much like how gen AI can be leveraged for the creation
team assessments is assisting with the process of generating of social engineering pretexts, gen AI has also proven to
content and media. Mandiant Red Team assessments will be helpful in software development across many areas of
often include a social engineering portion, during which programming. Mandiant has found similar advances provided
Mandiant is tasked with convincing clients to undertake when AI is used to assist in the development of custom
malicious actions unknowingly. This is commonly done through tooling during red team engagements. Gen AI is proving
text- or image-based channels, such as impersonation emails to be a capable resource when assisting with well-known
or websites. Mandiant consultants have used gen AI tooling algorithms and data structures, can generate code from a
to create initial drafts of malicious emails, as well as potential natural language-based description, and even integrates
landing pages under the guise of communications that are into popular developer environments. These capabilities
more routine. When successful, these social engineering and integrations provide significant value when Mandiant
attempts result in Mandiant gaining access to a client network, encounters uncommon or new applications and systems—
which is often the first objective of the assessment. a regular occurance during red team assessments.
However, success is not the only metric that is helpful when In cases where environments do not fit the operational norm,
performing social engineering campaigns during red team Mandiant looks to operationalize as much tooling as possible
assessments. By offloading the setup workflow to an AI to assist with achieving a variety of engagement objectives.
system, Mandiant is able to gain overall increases in In one scenario, Mandiant consultants used gen AI to help
throughput. The faster a social engineering campaign can be build a set of tools that would assist with the enumeration of
set up and performed, the more potential campaigns can be accessible cloud environments to provide recommendations
completed. Instead of creating a template from scratch, that improve the security posture of customer environments.
for which tailoring details can be quite time consuming, gen Without gen AI, this process would have been much lengthier,
AI can be leveraged to source social engineering pretexts
more quickly.

Special Report: Mandiant M-Trends 2024 82
forcing consultants to spend hours scouring related Future adoption of AI for
documentation as opposed to operating and delivering value.
Tooling built during engagements often live on well past the Red Teams
close of the engagement, continuing to provide value well
into the future when reused. By closing the time necessary for
AI and large language model (LLM) development teams seek
the initial research and creation, the value gained by repeated
to ingrain a concept of appropriate values within a developed
use increases as the tooling is formalized and adopted in
language model. This concept, called “AI Alignment”, attempts
future engagements.
to produce models that work to advance the designer’s
intended goals within the values defined, while denying
Rapid Knowledge Acquisition
requests which fall outside them. AI alignment helps provide
guardrails, which limit the malicious use of an AI. While
During purple team engagements, Mandiant looks to become
attackers have leveraged AI to become more efficient, shy
familiar with a client’s environment from the perspective
of developing their own models, they have to operate within
of both attacker and defender. Logging, data storage, and
the bounds defined by the alignment or attempt to break
detection stacks come in a variety of packages from off-
the alignment. Google even operates their own AI-specific
the-shelf software to custom built detection stacks made of
Red Team35 to help find and address potential misuse of AI.
bespoke software.
However, Mandiant’s red team assessments present a logical
Red Team: Red teams plan This often places
conundrum for AI alignment.
and execute attacks against a consultant in an
organizations for the purposes environment where Mandiant’s red team performs sanctioned malicious actions
of identifying weaknesses. they may not be fully that customers have requested in order to help improve the
knowledgeable of the overall security of their environments. The concept of AI
defensive toolkit that Alignment places a ceiling on the level of AI adoption red
the customer relies teams can expect when the values encoded in the AI make
Purple Team: Purple teams
on for day-to-day it such that it will not provide answers. Conversely, red team
foster communication and
operations. As a result, engagements produce high-quality data, which helps drive
collaboration between red
Mandiant consultants better security outcomes for customers that can, in turn, be
teams and defenders to improve
must familiarize used to train AI models.
incident response capabilities.
themselves not only
An exciting feature of LLMs is their ability to be fine-tuned
with the products in
or trained on what is known as domain specific knowledge.
use, but their potential responses to the attacks being tested.
The majority of LLMs used by the public are generalist LLMs,
Recently, Mandiant has begun to leverage gen AI in a meaning that the models are trained on a variety of data
conversation capacity to enhance understandings of that covers a wide swath of different knowledge domains
platforms and subsequently hone in on the security aspects varying in both depth and breadth. Some LLMs are tuned for
of those platforms. Conversations with gen AIs are often programming, whereas others might be targeted towards
iterative, with broad-stroke initial requests such as asking medical knowledge such as MedLM.36 For the purposes of
the AI to describe the common logging methods of a cybersecurity experts, there is Google’s SecLM,37 which is
specific piece of software. This provides a launchpad for designed to provide actionable visibility into the latest threats.
the conversation to turn to more detailed topics based on Tuning LLMs on specific knowledge domains requires vast
subsequent questions, which reference previous answers and amounts of specialized data within the target domain. Red
public documentation. While this workflow requires vetting teams, as professional organizations, generate and store
of answers and follow-on testing, the collaborative nature a substantial amount of data, which could be used to train
of the process provides a user with a framework and initial models tuned to help secure customer environments.
knowledge base off which they can work. Ultimately this has
Resolving these logical and technical challenges will require
led to an ability to build a more accurate understanding of the
a multi-pronged approach. Red teams will need to generate
technology stack deployed within a customer’s environment,
structured data on which models can be trained, and provide
a better engagement workflow, and a better product.
subject matter expertise to AI developers. Meanwhile, AI
developers will have to find novel ways to pursue AI Alignment
that leverages the legitimate use of malicious activity, and
to properly secure access to the models that will be trained
on that data. The combination of red team expertise and
powerful AI leads could result in a future where red teams are
considerably more effective, and organizations are better able
to stay ahead of the risk posed by motivated attackers.

SPECIAL REPORT: MANDIANT M-TRENDS 2023 83
ConclusionO
G
R
A
B
M
E

Special Report: Mandiant M-Trends 2024 84
The continued decrease in global median dwell Preparation is vital, and should be
time is a positive trend to see, and a testament comprehensive and layered. In addition to
to the efforts of defenders to detect threats conducting red team and other exercises
as quickly as possible. However, attackers are to test security teams, other best practices
not giving up. In fact, they are focusing more include involving Communications, Legal
of their efforts on evasion—notably through and other relevant teams in regular tabletop
the increased use of zero-day vulnerabilities, exercises that test incident response plans,
and targeting of edge devices and other and continually reviewing those incident
technologies outside the traditional lines of response plans throughout the year.
visibility. This is bound to be one of the more
Sound fundamentals, such as vulnerability and
challenging trends facing defenders in 2024.
exposure management, least privilege, and
One of the ways organizations can test how hardening also play a role in building strong
quickly their security teams can defend defenses. Organizations should focus on
against evasion tactics—as well as other building a comprehensive security program
threats discussed in M-Trends 2024 such as that spans the entire enterprise, from cloud
phishing and MFA bypasses—is by leveraging and on-premises, to IT/OT, and all assets.
red team exercises. M-Trends 2024 highlights This program should be backed by strong
how Mandiant red and purple teams are using detection and proactive hunting capabilities
AI—as well as the latest attacker tactics, that are fueled by impactful threat intelligence.
techniques and procedures—to enhance and
The Mandiant mission is to help keep every
improve the effectiveness of engagements,
organization secure from cyber threats and
providing customers with a clear under-
confident in their readiness. Our annual
standing about the effectiveness of their
M-Trends report, featuring data and learnings
security controls. AI is a powerful tool, and
from our engagements, plays a big part in
organizations are increasingly using it
advancing that mission. We will continue to
in their security toolkit to identify threats
share our frontline knowledge in M-Trends to
faster, eliminate toil, and fill talent gaps. On
improve our collective security awareness,
the offensive end, attacker use of AI remains
understanding, and capabilities.
limited38 for now, and is most notably being
used for social engineering and information
operations.

Special Report: Mandiant M-Trends 2024 85
Bibliography
1. https://community.progress.com/s/article/MOVEit-Transfer-Critical-Vulnerability-31May2023
2. https://cloud.google.com/blog/topics/threat-intelligence/separating-signal-noise-how-mandiant-intelligence-rates-vulnerabilities-
intelligence
3. https://nvd.nist.gov/vuln/detail/CVE-2008-2463
4. https://nvd.nist.gov/vuln/detail/CVE-2017-0144
5. https://nvd.nist.gov/vuln/detail/CVE-2019-18935
6. https://www.justice.gov/opa/pr/justice-department-announces-court-authorized-action-disrupt-illicit-revenue-generation
7. https://cloud.google.com/blog/topics/threat-intelligence/north-korea-cyber-structure-alignment-2023
8. https://www.chainalysis.com/blog/2024-crypto-crime-report-introduction/
9. https://cloud.google.com/blog/topics/threat-intelligence/unc3944-sms-phishing-sim-swapping-ransomware
10. https://cloud.google.com/blog/topics/threat-intelligence/apt29-evolving-diplomatic-phishing
11. https://cloud.google.com/blog/topics/threat-intelligence/unc4841-post-barracuda-zero-day-remediation
12. https://cloud.google.com/blog/topics/threat-intelligence/how-mandiant-tracks-uncategorized-threat-actors
13. https://cloud.google.com/blog/topics/threat-intelligence/apt43-north-korea-cybercrime-espionage
14. https://www.justice.gov/opa/pr/justice-department-disrupts-prolific-alphvblackcat-ransomware-variant
15. https://www.justice.gov/usao-nj/pr/russian-national-charged-conspiring-commit-lockbit-ransomware-attacks-against-us-and
16. https://www.europol.europa.eu/media-press/newsroom/news/law-enforcement-disrupt-worlds-biggest-ransomware-operation
17. https://cloud.google.com/blog/products/identity-security/attacker-visibility-threat-campaigns
18. https://cloud.google.com/blog/topics/threat-intelligence/zero-day-moveit-data-theft
19. https://www.progress.com/security/MOVEit-transfer-and-MOVEit-cloud-vulnerability
20. https://cloud.google.com/blog/products/identity-security/cloud-ciso-perspectives-late-june-2023
21. https://cloud.google.com/blog/topics/threat-intelligence/zero-day-moveit-data-theft
22. https://cloud.google.com/blog/topics/threat-intelligence/unc4841-post-barracuda-zero-day-remediation
23. https://www.fbi.gov/news/stories/fbi-partners-dismantle-qakbot-infrastructure-in-multinational-cyber-takedown
24. https://cloud.google.com/blog/topics/threat-intelligence/gru-disruptive-playbook
25. https://cloud.google.com/blog/topics/threat-intelligence/zero-day-moveit-data-theft
26. https://services.google.com/fh/files/misc/barracuda-esg-rpt-en.pdf
27. https://cloud.google.com/blog/topics/threat-intelligence/zero-day-moveit-data-theft
28. https://cloud.google.com/blog/topics/threat-intelligence/barracuda-esg-exploited-globally
29. https://cloud.google.com/blog/topics/threat-intelligence/putting-model-work-enabling-defenders-vulnerability-intelligence-
intelligence-vulnerability-management-part-four
30. https://www.microsoft.com/en-us/security/blog/2023/08/02/midnight-blizzard-conducts-targeted-social-engineering-over-microsoft-
teams/
31. https://cloud.google.com/blog/topics/threat-intelligence/unc3944-sms-phishing-sim-swapping-ransomware
32. https://cloud.google.com/blog/topics/threat-intelligence/sim-swapping-abuse-azure-serial

Special Report: Mandiant M-Trends 2024 86
33. https://cloud.google.com/blog/topics/threat-intelligence/unc3944-sms-phishing-sim-swapping-ransomware
34. https://cloud.google.com/blog/topics/threat-intelligence/unc3944-sms-phishing-sim-swapping-ransomware
35. https://blog.google/technology/safety-security/googles-ai-red-team-the-ethical-hackers-making-ai-safer/
36. https://cloud.google.com/blog/topics/healthcare-life-sciences/introducing-medlm-for-the-healthcare-industry
37. https://cloud.google.com/blog/products/ai-machine-learning/gemini-for-google-cloud-is-here
38. https://cloud.google.com/blog/topics/threat-intelligence/threat-actors-generative-ai-limited

SPECIAL REPORT: MANDIANT M-TRENDS 2023 87
O
G
R
A
B
M
E
For more information, visit cloud.google.com.

<!-- CONVERSION_METADATA: {"source": "https://github.com/jacobdjwilson/awesome-annual-security-reports", "date": "2026-12-14", "model": "gemini-3.8-flash"} -->
