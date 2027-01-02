# 2026 Comcast Business Cybersecurity Threat Report

## Table of Contents
- [1.0 Introduction](#10-introduction)
  - [Foreword](#foreword)
  - [Executive Summary](#executive-summary)
  - [Methodology](#methodology)
- [2.0 Key Data Findings](#20-key-data-findings)
- [3.0 6 Critical Factors Shaping Enterprise Cyber Risk](#30-6-critical-factors-shaping-enterprise-cyber-risk)
  - [Critical Factor 01: AI Is Accelerating Attacks and Making Them Easier to Launch](#critical-factor-01-ai-is-accelerating-attacks-and-making-them-easier-to-launch)
    - [SOC Casebook: Behavioral Hunt Caught ClickFix Before any Payload Landed](#soc-casebook-behavioral-hunt-caught-clickfix-before-any-payload-landed)
  - [Critical Factor 02: Attackers Put a New Twist on Traditional Tactics](#critical-factor-02-attackers-put-a-new-twist-on-traditional-tactics)
    - [SOC Casebook: Tamperedchef Infostealer Identified by Threat Hunting Before Any Alert Existed](#soc-casebook-tamperedchef-infostealer-identified-by-threat-hunting-before-any-alert-existed)
  - [Critical Factor 03: Enterprise AI Use Introduces New Attack Vectors](#critical-factor-03-enterprise-ai-use-introduces-new-attack-vectors)

---

# 1.0 Introduction

## Foreword

> “Organizations must be able to analyze behavior, correlate signals across their environments, and contain attacks with far greater speed and coordination.”  
> — **Noopur Davis**, Executive Vice President, Chief Information Security and Product Privacy Officer, Comcast

Cybersecurity has entered a new operating environment. Artificial intelligence is changing both the velocity of threats and the economics of attacks.

At Comcast, AI is helping our cybersecurity experts identify vulnerabilities faster and strengthen the security of our products and services. But the same capabilities are also enabling adversaries to execute familiar tactics, including phishing, social engineering, and botnets, with greater speed, scale, and precision. Most consequentially, AI is compressing the time between vulnerability discovery and exploitation. The advantage increasingly belongs to whoever can understand and act on a signal first.

Meeting this moment requires more than adding AI to existing security practices. It requires a defensive operating model built for machine-speed threats. Visibility remains the foundation, but visibility alone is not enough. Organizations must be able to analyze behavior, correlate signals across their environments, and contain attacks with far greater speed and coordination.

Businesses should continue exploring how AI can help process large alert volumes and filter routine network noise, allowing security analysts and threat hunters to focus their expertise on the incidents that require human judgment. The objective is not to remove people from cybersecurity. It is to enable skilled defenders to make better decisions and act faster.

> “Success will increasingly be measured not only by the attacks an organization prevents, but also by how effectively it contains disruption and restores critical operations.”

This environment also demands a broader definition of cyber resilience. Preventing compromise remains essential, but no organization can assume that every attack will be stopped at the perimeter. Leaders must also prepare for what happens after an attacker gains access. Business continuity, recovery, and operational resilience must become integral parts of the security strategy. Success will increasingly be measured not only by the attacks an organization prevents, but also by how effectively it contains disruption and restores critical operations.

For CISOs, this creates both a responsibility and an opportunity. Security leaders must continue to manage risk, while also helping their organizations adopt AI securely and responsibly. Done well, cybersecurity becomes more than a control function. It becomes an enabler of innovation, customer trust, and sustainable growth.

Few organizations operate at the intersection of cybersecurity, artificial intelligence, and critical infrastructure the way Comcast does. That vantage point provides us with unique visibility into the threats, opportunities, and operational realities highlighted throughout this report. Comcast has spent years building advanced security into our products, services, and networks. That work gives us visibility across billions of daily events and insight into activity affecting businesses of every size. We share what we learn through original and applied research from the Comcast Threat Research Lab and through collaboration with law enforcement, government, and industry. That includes the newly established Communications Cybersecurity Information Sharing and Analysis Center, where I am proud to serve as the inaugural Vice Chair.

> “The threat environment is accelerating. Defenders must accelerate with it.”

The 2026 Comcast Business Cybersecurity Threat Report translates that scale and experience into practical intelligence for business and security leaders. I encourage you to use its findings to test your assumptions, examine whether your defenses can operate at the speed now required, and deepen collaboration across your organization and with trusted partners.

The threat environment is accelerating. Defenders must accelerate with it.

---

## Executive Summary

For years, enterprise defense has rested on the assumption that security teams would have time. Time to triage an alert before it became an incident, to patch a disclosed vulnerability before it was weaponized, to investigate an anomaly before it turned into a breach. In 2026, the defender’s window narrowed sharply. The interval between the moment an attacker finds an opening and the moment that opening could be exploited has collapsed and can outpace manual triage and response. This compressed window, more than any single new threat, should reshape how enterprise leaders think about risk.

As threat actors gain access to frontier AI models, industry consensus holds that more vulnerabilities will be discovered and weaponized before public disclosure, narrowing the window further. Meeting that pace requires a shift from reactive defense toward business resilience built on continuous visibility, automated response, and rapid recovery.

To help leaders make that shift, this report examines how attackers operated over the past year—at what scale, through which behaviors, and with what implications for enterprise defense. The tactics they’re using are familiar: phishing, scanning, exploitation of unpatched software, and credential theft. AI and automation, though, have changed the economics. Attacks cost less to launch, demand less skill, arrive in greater volume, and appear more convincing.

The findings in this report rest on the analysis of **79.3 billion** cybersecurity events Comcast Business detected between **March 1, 2025 and February 28, 2026** across our base of security customers. Mapped directly to the MITRE ATT&CK® framework, this aggregated and anonymized log data comes from security services including distributed denial of service (DDoS) mitigation, endpoint detection and response (EDR), vulnerability scanning, exposure management, managed detection and response (MDR), and unified threat management (UTM).[^1] We enrich this log data with the on-the-ground expertise of the Comcast Business SOC and Comcast’s threat intelligence team. Insights from our security vendor partners and industry research round out the analysis.

These combined inputs provide us a unique vantage point few in the industry can offer: visibility from the network core to the far edge, across a broad, multi-vendor security ecosystem, showing both what reaches the perimeter and what moves inside it.

That interior visibility matters because attackers work hard to resemble ordinary business traffic after entry. They combine breaking in and logging in, then use stolen credentials, hijacked sessions, and trusted cloud and SaaS workflows to travel within the network as legitimate traffic. Identity is the connective tissue across many modern attack chains, from entry through exfiltration. The challenge compounds as APIs, service accounts, and AI agents multiply the identities an organization must govern, which is a governance gap our teams see widening in customer environments. A single authentication at login offers thin assurance, which means security teams need to continuously confirm who, or what, is acting and whether that action is authorized.

Enterprise adoption of AI is also altering the attack surface. As employees adopt AI tools, sanctioned or otherwise, new paths for data loss, unintended execution, and compromise through software are also emerging. That makes trust itself something attackers can exploit, whether through a poisoned dependency in the supply chain or an agent acting on bad instructions. In a landscape like this, prevention remains essential, but must be paired with rapid detection, containment, and recovery.

Few organizations will patch every system or stop every intrusion in time. What separates a contained event from a damaging one is the ability to detect, investigate, and shut down what slips through. Because the window between vulnerability discovery and exploitation has collapsed, the aperture of security is widening from defense alone to enhanced resilience: maintain robust security controls while improving the organization’s capacity to absorb disruption and recover quickly. CISOs are responding by elevating business continuity, recovery, and operational resilience, and that focus will shape how they deploy defensive AI.

AI is of course strengthening defenses as well, helping security teams triage alerts, surface behavioral anomalies, accelerate vulnerability remediation, and automate containment at the speed attacks arrive. The advantage comes from orchestrating signals across network, endpoint, cloud, identity, and vendor ecosystems, interpreting them in context, and acting fast enough to matter.

### For Enterprise Decision-Makers
This report catalogs how attackers behave today and offers a clear-eyed view of best practices to help inform the business as operations become AI-native.

The pages that follow show where to focus, and why the time to act is now.

---

## Methodology

This report analyzes 79.3 billion cybersecurity events Comcast Business detected between March 1, 2025 and February 28, 2026, drawn from the aggregated, anonymized data of our cybersecurity customers.[^2] The data spans multiple cybersecurity solutions, including:
- Distributed Denial of Service Mitigation
- Endpoint Detection and Response
- Managed Detection and Response
- Vulnerability Scanning & Exposure Management
- Unified Threat Management

We mapped this activity to version 18.1 of the MITRE ATT&CK® framework, a widely used reference for categorizing adversary behavior. While MITRE released version 19.1 during our production window, we kept the analysis aligned to 18.1 for consistent mapping across the full reporting period.

Events are mapped to ATT&CK techniques using the detection labels applied by the security products that recorded them. ATT&CK describes adversary behavior rather than measuring severity or counting incidents, so a large number of events mapped to a technique reflects how often that behavior pattern was recorded across our customer base, not how many attacks succeeded or how many distinct adversaries were involved.

It’s worth noting that volume alone does not tell the whole story. Security controls observe routine inspection, policy enforcement, reputation activity, automated scanning, and other security-relevant behavior alongside higher-priority detections. Raw event totals therefore measure the breadth of our visibility—not the number of confirmed attacks or successful compromises.

This report uses the term “cybersecurity events” as the broadest category for the activity we detected, and uses “attacks” where the behavior warrants it. As a result, the largest numbers often reflect broad, automated activity, while other significant findings in this report appear in small counts or singular case studies. A figure that looks modest quantitatively can still represent real, security-relevant activity, and marks a threat that warrants close attention by security analysts.

The total number of cybersecurity events analyzed for this report more than doubled since the previous year’s report. That growth reflects the expansion of Comcast’s telemetry, as our cybersecurity solutions are deployed across a growing customer base and new solutions are integrated into the analysis, rather than direct evidence of a sudden surge in the threats themselves. More sensors in more environments offer an expanded view of the threat landscape.

Comcast’s first-party telemetry is complemented by published research from industry partners, cited where used, as well as additional insights from our vendor partners’ research teams.

---

# 2.0 Key Data Findings

The 79.3 billion cybersecurity events we analyzed this year tell a story of relentless, automated pressure.

Attackers are moving away from isolated, manual campaigns in favor of industrialized, continuous operations. The findings below, and throughout this report, help quantify the new shape of cybercrime. From billions of phishing attempts to continuous vulnerability scanning, these metrics show where adversaries focus their resources in an attempt to overwhelm enterprise defenses.

### AI and Automation Push Attack Volumes Higher
The massive volumes of resource development (5.2 billion), initial access events (47.9 billion), and active scanning (288.9 million) we detected suggest the dramatic scale of AI-automated threat operations. Beyond volumetric signals, the Comcast threat intelligence team has also observed coding signatures that show evidence of malware written with large language models (LLMs).

### Attackers Continue to Target Human Vulnerability
Comcast Business detected 25.4 billion phishing and 21.9 billion drive-by compromise events. These low-effort attacks cast a wide net, relying on social engineering and creating a sense of urgency to entice users to click malicious links that result in stolen credentials and compromised devices.

### Fewer Vulnerabilities Go Unnoticed
Comcast Business detected 288.9 million active scanning events, revealing the constant probing business networks are under. Adversaries aren’t just scanning for vulnerabilities they can exploit immediately. They are also cataloguing edge devices in preparation for future attacks as new vulnerabilities emerge.

### Whoever Controls the Browser Controls the Data
As more enterprise work happens inside browsers and SaaS applications, attackers are using malicious extensions, browser syncing, and credential or session theft to establish persistence and collect sensitive data. Comcast Business detected 5.8 million attempts to control browsers, reinforcing why centralized browser management, extension allow-listing, and restrictions on personal account syncing are critical parts of modern security hygiene.

### Obfuscated Threats Move Deeper in the Attack Chain
The 1.3 billion events mapped to exfiltration attempts we blocked highlight the need for comprehensive threat detection. Continuous behavioral analysis and deep-stage monitoring are needed to detect threats that have been living off the land to escalate control under the camouflage of valid activity.

### Major Botnet Campaigns Drove More DDoS Attacks
Comcast Business mitigated 57,000 DDoS attacks. A significant number of those are tied to the hyper-volumetric activity of the Aisuru-Kimwolf botnet. User Datagram Protocol (UDP) floods, carpet bombing, Domain Name System (DNS) amplification, and pulse-wave attacks (short bursts lasting less than 60 seconds) make up the majority of attacks mitigated.

### ResProxies Are Becoming More Versatile & Dangerous
Certain consumer and commercial devices are being compromised with hidden software designed to relay other people’s internet traffic through that device’s connection. Known as Residential Proxies (or ResProxies[^3]), these compromised devices have become a more pervasive issue and a favorite of nation-state actors to launch DDoS attacks, bypass geo-blocking, facilitate identity theft, and obfuscate data exfiltration destinations.[^4] Employees may also unknowingly bring compromised devices from the home and into the business. Once they gain access, these devices may then begin mapping an enterprise’s network and scanning for other vulnerable devices attackers can exploit.

### Snapshot of Data Points That Shaped Our Findings

| Active scanning events | Attacker infrastructure staged | Initial access events | Phishing |
| :--- | :--- | :--- | :--- |
| **288.9 M** | **5.2 B** | **47.9 B** | **25.4 B** |

| Drive-by compromise | Attempts to control browsers | Exfiltration events blocked | DDoS attacks mitigated |
| :--- | :--- | :--- | :--- |
| **21.9 B** | **5.8 M** | **1.3 B** | **57,000** |

---

# 3.0 6 Critical Factors Shaping Enterprise Cyber Risk

This report explores the threat landscape by looking at six critical factors shaping enterprise cyber risk. Each factor pairs our threat intelligence with key business considerations and practical recommendations. The role of AI is a common thread running through each section of the report.

### Navigation Overview

#### Critical Factor 01: AI is accelerating attacks and making them easier to launch
Bad actors are using AI to discover vulnerabilities faster, compress the attack lifecycle, and increase the speed, volume, and sophistication of threats in an attempt to overwhelm defenses. AI coding tools are also lowering the barriers to entry for threat actors by reducing the expertise and time needed to create or modify malware.
- **Business Impact**: The speed and scale of automated threats overwhelm manual processes and siloed security teams, making costly breaches more likely. Defenders require machine-speed defenses and visibility across their environments to keep pace.

#### Critical Factor 02: Attackers put a new twist on traditional tactics
AI is being used to amplify tried-and-true attack techniques that target gaps in basic security hygiene. Attackers continue to target the human element with convincing social engineering and exploit “Security 101” failures to access networks.
- **Business Impact**: Even as cybersecurity tools and threat intelligence advance, organizations must stay focused on mastering security basics and empowering employees to be an effective first line of defense.

#### Critical Factor 03: Enterprise AI use introduces new attack vectors
AI use by employees (both approved applications and shadow AI) is increasing the attack surface and risks of data leakage. Organizations should look to establish a holistic view of agent development, monitor all AI tools being used, and implement controls to protect against AI-specific attack vectors like prompt injection and model poisoning.
- **Business Impact**: Businesses looking to optimize operations with AI need to fully consider the new risks introduced and develop a governance approach that addresses AI use while still supporting business objectives.

#### Critical Factor 04: Attackers are industrializing their tools
Adding to the pressure of overall threat volume is a shift toward more sophisticated obfuscation that employs ephemeral infrastructure-for-hire and novel techniques. Attackers use ResProxy botnets, command & control scripts hidden in immutable blockchains, and advanced encryption to make it harder to identify malicious activity and mitigate the source.
- **Business Impact**: This rise in sophistication and the emergence of new attack techniques highlights the critical need for continuous behavioral analysis, automated detection, and advanced threat hunting teams.

#### Critical Factor 05: Agentic AI is pressurizing identity management
Traditional network boundaries matter less because adversaries are now “logging in” rather than “breaking in.” By using stolen credentials and hijacked sessions, attackers mimic legitimate users to bypass defenses, escalate privileges, and move laterally. This threat is escalating rapidly due to a massive scale and inventory crisis with Non-Human Identities (NHIs). The explosion of APIs, service accounts, and AI agents drastically increases the identity attack surface organizations must protect.
- **Business Impact**: Identity is now a primary control plane across an environment with a permeable network edge, and organizations must account for this new normal by prioritizing continuous behavioral monitoring and zero trust controls over one-time authentication.

#### Critical Factor 06: Supply chain compromise is a growing threat
As businesses rely on more third-party software, systems, and vendors, attackers seek opportunities to exploit trusted relationships instead of attacking each organization directly. A compromise upstream can quickly become a downstream security event for businesses that may have little visibility into the source of risk.
- **Business Impact**: Heavy reliance on external vendors turns trust into an attack surface. Security teams require deep visibility into third-party workflows to detect when trusted tools become paths to compromise.

---

## Critical Factor 01: AI Is Accelerating Attacks and Making Them Easier to Launch

AI has transformed the speed, scale, and sophistication of attacks while leaving the fundamentals intact. Attackers still phish, scan for exposed systems, and exploit unpatched software. They now do it at machine pace and in machine quantities, with frontier models at the top of the capability curve and cheap automation supporting the shift. The same transformation lowers the barrier to entry, and its effects run throughout the attack chain, from reconnaissance to monetization.

AI appears in some form across every factor in this report, sharpening familiar tactics as it spreads. This section describes the transformation itself, its impact on defense, and the evidence for AI’s role.

### AI’s Impact: More Threats, Faster Exploits, Chained Techniques

The first impact is **volume**. AI-assisted campaigns arrive in industrial quantities. The lures read cleanly, mirror internal language, and land at scale. Defenders feel that volume as fatigue. In Cisco-Splunk’s CISO Report, 98% of security leaders report high alert volumes and 94% report high false-alert volumes.[^5]

The second impact is the **collapse of the window** between a vulnerability’s disclosure and its exploitation. Palo Alto Networks’ Unit 42 reports that attackers are automating the monitor → diff → test → weaponize loop.[^6] In this process, automated AI workflows track public repositories, analyze code differences in software updates to pinpoint fixes, test exploitability, and rapidly package repeatable attacks.

Industry data shows how fast this AI-driven cycle moves. Unit 42 research found automated scanning for newly announced flaws beginning within 15 minutes of disclosure.[^7] Fortinet measures the time to exploit critical vulnerability outbreaks at 24 to 48 hours, consistently outpacing standard patch management.[^8] And, pushing that timeline even further, Mandiant’s M-Trends 2026 report puts the estimated mean time to exploit at negative seven days, showing that AI assistance enables adversaries to weaponize vulnerabilities routinely before a public patch even exists.[^9]

This rapid collapse of time fundamentally alters defensive priorities. While patching remains necessary, it cannot carry the defensive burden alone when AI drives exploitation faster than human teams can remediate. Rapid detection and automated containment must become decisive controls.

The third impact of AI is **technique chaining**. AI tools can link multiple low-priority vulnerabilities into one coherent path to compromise, cross-vulnerability reasoning that once demanded an experienced operator. Comcast Business perimeter telemetry shows techniques arriving in combination, which we explore more fully in the next section.

This does not mean every high-volume or chained attack is AI-driven, but it does offer empirical evidence of activity that coincides with how we anticipate attackers are using AI in today’s threat environment.

#### The Monitor → Diff → Test → Weaponize Loop
Automated workflows turn vulnerability disclosures into working exploits:
- **Monitor**: Track public advisories, Common Vulnerabilities and Exposures (CVE) disclosures, and code repositories continuously.
- **Diff**: Compare software patches against legacy code to pinpoint the underlying vulnerability.
- **Test**: Run automated checks to validate exploitability.
- **Weaponize**: Package a functional, repeatable exploit for immediate deployment.

---

### Where We See Evidence of AI-Driven Threats

#### Volumes Point to Automation
As AI accelerates the discovery of software vulnerabilities, attackers use automation to scan networks continuously for those newly exposed flaws. During the reporting period, Comcast Business detected **47.9 billion initial access events** and **288.9 million active scanning events**.

The key takeaway from this data is that active scanning (T1595) accounted for 99% of all reconnaissance activity, showing that attackers have largely replaced manual network exploration with automated probing. Furthermore, 271 million of those events were categorized as vulnerability scanning (T1595.002). This distinction is critical because it shows that adversary probing is not noise, but targeted activity focused on searching for exploitable software flaws.

The massive volume of initial access and reconnaissance events we observed suggests the dramatic scale of AI-automated threat operations. It’s worth noting here that some scanning reflects benign security research, inventory services, or internet background noise, and that automation also predates AI, so its presence doesn’t explicitly signify AI usage. However, this volumetric perimeter pressure parallels the rapid increase in the number of published CVEs over the last few years along with the widespread availability and adoption of AI.[^10] We think it’s a fair estimation that where there’s smoke there’s AI-driven fire.

Additionally, Comcast Business treats volume as one part of a broader evidence base for AI-driven threats, alongside LLM coding artifacts, changes observed in responsible disclosure programs, and documented criminal use of AI tools.

> **288.9 M** active scanning events detected, consistent with continuous network mapping.

#### The Scale of Common Vulnerabilities and Exposures Continues to Climb
Tracking the growth of CVEs from 2020 through 2025:

| Year | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Published CVE Records** | 18,375 | 20,161 | 25,059 | 28,961 | 40,077 | 48,244 |

*SOURCE: CVE.org data*

#### Identifying AI-Generated Code and Malware
While AI-generated threats are increasing in prevalence, they can be difficult to distinguish from non-AI threats. However, the Comcast threat intelligence team has observed indicators consistent with LLM-written malware and developed methods to identify patterns of AI-enabled activity in logs.

Analysts identify potential AI involvement through distinct structural code artifacts, naming conventions, and execution behavior characteristic of AI output.[^11] These indicators are evaluated alongside traditional malware analysis and telemetry to support attribution assessments. Looking to the future, attribution will increasingly include the AI models and tooling used instead of focusing solely on the humans behind the keyboard.

#### Early Indicators from Responsible Disclosure
Responsible disclosure programs offer a clear look at how current AI tools can be used by skilled hands. Security researchers who probe Comcast systems now rely on autonomous AI tools that plan, execute, and self-correct during testing. These AI agents independently navigate common defensive barriers, including authentication steps and web application firewalls, before generating detailed vulnerability reports.

Data from Comcast’s responsible disclosure program submissions demonstrates the rapid expansion of automated exploit discovery. From September 2025 to March 2026, AI-derived reports grew from 3.1% to 18.9% of all responsible disclosure submissions. In the first quarter of 2026, the 13.7% of researchers associated with AI-assisted submissions produced 31.1% of rewarded submissions and accounted for 55.5% of bounty spend. That disproportionate share shows that AI assistance increases researcher output while also helping them uncover higher-severity, critical vulnerabilities.

A second indicator comes from Comcast’s internal penetration testing: Working with AI assistance, testers found two third-party zero-day vulnerabilities in March 2026, the highest discovery rate in the program’s history.[^12] The unfortunate flipside is that the same vulnerability-discovery capabilities of AI that ethical researchers demonstrate are likely also being deployed by attackers.

#### The Floor Keeps Dropping
It’s getting much easier for cybercriminals to produce credible attack components, even for those without advanced coding skills. Case in point: Anthropic cites an example in their threat intelligence report that describes a ransomware operator with no apparent ability to write encryption or evasion routines, dependent on Claude for both. The operator successfully developed and sold ransomware packages priced between $400 and $1,200.[^13]

Purpose-built malicious tools and jailbroken general-purpose AI models push the floor lower still. Some generate phishing and deepfake content or code variants; others support reconnaissance, troubleshooting, and multistep planning.[^14] AI-assisted “vibe hacking” booter and stresser services are also being used by unskilled actors to translate plain-language requests into customized attack configurations.[^15]

> Threat actors can leverage frontier AI models to deploy autonomous AI agents that can execute multi-step attack chains.

#### Frontier AI Models and Cyber Defense
Frontier AI models represent the most capable general-purpose reasoning systems available, acting as autonomous digital workers that write code, utilize external tools, and execute complex workflows. These tools provide cyber defenders with powerful capabilities but also lower the barrier to entry for high- and lower-skilled cybercriminals alike. Threat actors can leverage frontier AI models to deploy autonomous AI agents that can execute multistep attack chains deep inside networks, combining reconnaissance, credential harvesting, and lateral movement with minimal human intervention.[^16]

Frontier models also expose latent risk by reasoning across multiple low-priority signals to assemble viable attack paths. Historically, security teams evaluated vulnerabilities in isolation, often dismissing minor code flaws or small misconfigurations as low-consequence items. Frontier AI changes that equation by stringing together disparate weaknesses, such as an unpatched legacy component, an overly permissive credential, and a minor exposure point, into a credible chain of compromise. These converging conditions create high-priority attack vectors that traditional, single-issue severity scores completely miss, forcing organizations to rethink how they measure environmental risk.

This capability makes systemic risk management far more urgent, particularly because most software vulnerabilities reside in third-party open-source components rather than first-party code. Security teams can no longer rely on isolated patching schedules or basic patch-backlog metrics to maintain resilience.[^17] Because discovery has become continuous and cheap, the true operational bottleneck has shifted to validation. Overcoming this constraint requires intelligence rather than brute-force remediation. Defenders must pair AI-assisted dynamic validation with real-time threat intelligence and business context to verify exploitability, generate evidence, and filter out model-generated noise. Establishing this intelligence-driven validation pipeline is what ultimately allows organizations to focus remediation resources strictly on the findings that present genuine operational danger.

Comcast views this shift as a fundamental turning point in defensive economics. The organizations that gain the greatest advantage from frontier models will not necessarily be those that uncover the most findings, but those that can rapidly prove exploitability and turn AI-generated signals into durable operational resilience.

#### The Attacker’s AI Stack
- **Criminal LLMs**: Purpose-built tools, based on open-source models stripped of guardrails, that automate malware, phishing kits, deepfake video, and synthetic voice.
- **Vibe hacking**: Booter services that let an unskilled actor describe the attack they want and have AI assemble it, including customized multi-vector DDoS.
- **Frontier models**: Highly capable general-purpose systems that threat actors may use for reconnaissance, social engineering, coding assistance, vulnerability research, and multistep planning.

### Recommendations for Leaders

- **Match machine speed with machine speed**: Orchestrate detection and response across network, endpoint, and identity so containment moves at the pace of the attack, with human judgment reserved for where it adds value.
- **Rebuild vulnerability management for a negative window**: Rank flaws by active exploitation, internet exposure, and business criticality, drawing on CISA’s Known Exploited Vulnerabilities (KEV) and the Exploit Prediction Scoring System (EPSS) rather than severity scores alone. Automate remediation and compensate with detection where a patch cannot arrive in time.
- **Hunt like exploitation precedes disclosure**: Make proactive, hypothesis-driven threat hunting routine, and use behavioral analysis and managed detection and response to catch the intrusions that succeed anyway.
- **Stay at the leading edge of threat discovery**: Whether in-house or through a managed partner, invest in research that studies AI-enabled tradecraft directly and turns it into detections faster than it spreads.

---

### SOC Casebook: Behavioral Hunt Caught ClickFix Before any Payload Landed

#### Snapshot
A ClickFix lure convinced a user to run a command that turned a forgotten Windows utility into a malware delivery channel. Intel gained from a proactive hunt caught it across dozens of incidents, and the SOC contained each asset before command and control could be established.

#### When Trusted Tools Become Attack Channels
A web-based lure instructed a customer’s employee to open the Windows Run dialog and paste a line of text (T1204.004). The command invoked `finger.exe`, a decades-old, rarely used Windows utility, to pull attacker instructions from a remote server. Using a trusted, signed binary this way aligns with the MITRE ATT&CK System Binary Proxy Execution technique (T1218) in combination with Ingress Tool Transfer (T1105). The malware then piped retrieved commands into the Windows command shell (T1059.003). The initial lure is an example of Drive-by Compromise (T1189), and the user was the only mechanism.

The Comcast Business SOC observed the technique again weeks later with another customer. An attacker tricked an employee into running a command designed to fetch a remote access tool (T1219). ClickFix is a common entry point for infostealers and RATs, and the SOC has observed payloads including Agent Tesla, BunnyLoader, StealC, and NetSupport RAT, each capable of credential theft (T1552/T1555), using these credentials for access (TA0006), and establishing an application-layer command channel (T1071) for persistent access and staging.

A custom detection built during a 2025 proactive threat hunt flagged `finger.exe` downloading an executable from a remote server, a pattern with no expected legitimate use in the monitored environments. The intelligence gained while analyzing these events allowed for the improvement of additional custom detections, leading to the SOC catching additional ClickFix incidents on customers across ten industries. The team quarantined each asset before command and control could be established, disrupting the chains before data could be accessed or exfiltrated.

#### SOC Insights

| Behavioral intelligence complements indicator matching | The user is the exploit | Early containment prevents the real damage |
| :--- | :--- | :--- |
| By prioritizing behavioral over static indicators, more durable threat detections hold up where file-based signatures fail. | ClickFix needs no system vulnerability. It relies on convincing a person to run a command, making user awareness and behavioral endpoint monitoring essential. | The initial click isn’t the end of the line. By catching the anomalous command early and quarantining the asset before C2 could be established, defenders can stop dangerous payloads before they execute. |

---

## Critical Factor 02: Attackers Put a New Twist on Traditional Tactics

Social engineering and human-targeted lures remain attacker favorites. In fact, phishing and drive-by compromise—techniques that attempt to trick individuals into clicking links, approving prompts, or surrendering access—account for a massive **59%** of the total cybersecurity events Comcast Business observed. These methods endure because they target human behavior rather than software vulnerabilities that a patch can close.

The shift today is how attackers execute these long-established techniques, using AI to craft highly believable communications, chaining distinct tactics into fluid operations, and leveraging stolen credentials to operate under the guise of a trusted coworker or vendor.

### Familiar Tactics at Industrial Scale

Phishing and drive-by compromise are the most common techniques we see attackers use to try to gain initial access. Of the 25.4 billion phishing events Comcast Business detected, 11.2 billion mapped to Spearphishing Link (T1566.002), the single largest sub-technique we tracked. ATT&CK applies that label to link-based phishing broadly, from mass campaigns to lures built for a single named executive.

Industry benchmarks speak to this heavy reliance on social engineering and its effectiveness. Cisco Talos reported phishing as the entry point in 40% of its incident response cases in 2025.[^18] In their annual threat report, Rapid7 reported AI materially improving the speed and personalization of social engineering lures, particularly multilingual phishing and brand-accurate impersonation.[^19] These attacks also work on the one attack surface that no vendor can patch completely: people under pressure, doing their jobs.

The software door stays busy too. We observed 547 million attempts to exploit public-facing applications (T1190). The volume is smaller than the social engineering numbers above, and the path is different: a successful exploit needs no user mistake to land. That steady pressure on the edge keeps timely patching a first-order defense.

> **25.4 B** phishing events detected by Comcast Business  
> **11.2 B** mapped to Spearphishing Link

### What Changed: The Lure, the Chain, and the Sender

Volume is only half the story. The tactics themselves are well established, but how they run has changed dramatically. That evolution can be seen most clearly across three fronts: a sharper lure, a chained operation, and a trusted sender.

#### The first twist is the quality of the lure
Convincing phishing predates generative AI, but the effort it required kept it rare. AI removes that constraint, enabling threat actors to produce clean, personalized messages at volume and raising the hit rate on tactics defenders assumed they understood. The message that used to read like a scam now reads like it came from a trusted colleague.

#### The second twist is the chain
Attackers stitch several tactics into one fast sequence. In a pattern the Comcast Business SOC tracked repeatedly, an attacker floods an employee’s inbox with automated mail (Email Bombing, T1667). They then pose as the IT help desk over Microsoft Teams (T1566.003), offering to fix the very problem they created, and walk the user into granting a remote session through legitimate software. We detected 10.8 million events mapped to remote desktop software (T1219.002) across our customer base, a category that covers legitimate administration as well as the abuse described here. Chaining works because no single step looks like an attack. The inbox flood is spam, the Teams message is a message, the remote session is IT support. Each step clears its own threshold, and the sequence can move faster than it can be verified.

Comcast analysts tested 91 possible pairings of attacker behaviors and found nine that occur together far more often than chance allows. By recognizing the techniques attackers frequently run as coordinated sequences, defenders gain concrete signals to hunt for.

##### Recognizing the Patterns of Chained Attacks
9 of 91 possible pairings of attacker behaviors passed every statistical test we applied. Attackers run tactics as coordinated sequences, and the sequences repeat. Recognizable combinations give defenders a map. Each pairing is a seed for proactive hunting and next-step triage: when one behavior appears, its partner is worth looking for.

*Note: A 4.00x lift means the pairing appears four times as often as chance would predict. Only pairings above 1.5x are shown.*

| MITRE ATT&CK Pairing | Tactic IDs | How much more often than chance |
| :--- | :--- | :--- |
| **Discovery + Reconnaissance** | TA0007 + TA0043 | 4.00x |
| **Collection + Execution** | TA0009 + TA0002 | 3.08x |
| **Impact + Privilege Escalation** | TA0040 + TA0004 | 2.77x |
| **Collection + Credential Access** | TA0009 + TA0006 | 2.39x |
| **Collection + Lateral Movement** | TA0009 + TA0008 | 2.34x |
| **Credential Access + Lateral Movement** | TA0006 + TA0008 | 2.18x |
| **Credential Access + Exfiltration** | TA0006 + TA0010 | 1.59x |
| **Exfiltration + Lateral Movement** | TA0010 + TA0008 | 1.59x |
| **Collection + Exfiltration** | TA0009 + TA0010 | 1.57x |

#### The third twist is the sender
Attackers increasingly arrive as someone the target already trusts. Cisco Talos observed phishing frequently originating from already-compromised internal or partner accounts, reaching 75% of cases in one quarter, and attackers often aim to exploit Microsoft 365’s Direct Send, a feature that lets printers and business applications deliver internal mail without authenticating.[^20] Because that traffic routes through Microsoft’s own infrastructure rather than an external server, the checks applied to outside mail may not fire, so those spoofed messages may have a better chance of gaining internal trust.

Once inside a mailbox, attackers put it to work. We detected 882,000 events mapped to email collection (T1114), covering remote harvesting (T1114.002) and the creation of forwarding rules (T1114.003). Either has the potential to turn a compromised inbox into a listening post and a launchpad for business email compromise.

### Whoever Controls the Browser Controls the Data
Drive-by compromise, malicious extensions, and stolen session tokens can turn one click into an authenticated session. Enterprise work concentrates in browsers and SaaS applications, where sessions, tokens, and data converge, which makes control of the browser an objective in its own right. Comcast Business detected 5.8 million events mapped to browser session hijacking and extension abuse, and 95.1% of them were malicious browser extensions (T1176.001). The “Tamperedchef” case study at the end of this section traces one such campaign from malicious advertising through credential theft.

> **5.8 M** browser hijacking and extension events detected  
> **95.1%** were malicious browser extensions

### The Connective Tissue Is Human
Every twist in this section ends the same way, with a person deciding whether to click, approve, or grant. The human element is the connective tissue across every tactic here, and attackers have built their tradecraft around engineering that moment. The strain on security teams compounds the exposure. Persistent skills and staffing gaps leave defenders less able to counter the techniques they already know, which is exactly the gap these campaigns are engineered to find.

### Recommendations for Leaders

- **Take employees from weakest link to first line of defense**: Train against AI-polished lures and help desk impersonation, and make reporting a suspected phish a one-click habit.
- **Close the gaps MFA leaves**: Verify help desk requests out of band, restrict external Teams and chat, monitor OAuth consents and device-code authorization, and require conditional access.
- **Protect the edge**: Patch public-facing applications quickly and shrink exposed services. Exploitation can begin before a patch exists, so pair patching speed with perimeter controls that catch what people miss: unified threat management, firewall policy, and web and DNS filtering.
- **Manage the browser like infrastructure**: Centralize browser management, allow list extensions, and restrict personal account syncing.
- **Become brilliant at the basics**: Enforce phishing-resistant multi-factor authentication (MFA), email authentication (SPF, DKIM, DMARC), and tight controls on who can grant remote sessions.
- **Assume some clicks will land**: Use behavioral analysis, endpoint detection and response, and managed detection and response to catch the post-compromise anomalies that follow a successful lure.

---

### SOC Casebook: Tamperedchef Infostealer Identified by Threat Hunting Before Any Alert Existed

#### Snapshot
A cross-sector infostealer campaign used delayed activation to slip past sandboxes, then force-closed browsers to steal stored credentials and session tokens. Proactive hunting linked malicious activity across customers into one cluster before the campaign was identified, and the detections created during the hunt caught later incidents at payload initialization.

#### Acting on Intelligence Before the Alerts Arrive
The Comcast Business SOC observed activity consistent with the publicly reported Tamperedchef[^21] ecosystem, which some researchers track under the broader EvilAI[^22] designation. This activity spread through malicious advertising (T1583.008) and trojanized software masquerading as legitimate software. Victims unknowingly installed the trojanized software themselves (T1204.002). Once running, it used delayed activation to evade sandbox analysis (T1678), then enumerated the security tools installed on the host (T1518.001).

To reach credentials locked while in use, the malware force-closed browsers by terminating their processes. It then extracted stored passwords from browser credential stores (T1555.003). Over three months, it reached 14 confirmed victims across eight sectors.

The campaign was first identified through a proactive hunting engagement, when analysts connected detections across four customers and attributed them to a single campaign before any automated alerting rule existed. Signatures were then built and deployed immediately, so later Tamperedchef incidents were caught at payload initialization rather than after the fact. Early identification compressed the attacker’s window, protecting organizations not yet targeted and stopping affected ones before data could leave the environment.

#### SOC Insights

| Hunting finds what rules cannot yet see | Stolen sessions bypass passwords | Evasion is built in |
| :--- | :--- | :--- |
| Linking four customers’ detections into one campaign happened before any signature existed, enabling us to produce the signatures to identify future attacks. | Harvesting cookies and tokens lets an attacker resume authenticated sessions without cracking a credential, raising the stakes on browser and token security. | Delayed activation can overcome sandboxes, so behavioral detection at payload initialization is needed to close the gap. |

---

## Critical Factor 03: Enterprise AI Use Introduces New Attack Vectors

The same AI accelerating business innovation has potential to widen attack surfaces from the inside. Teams adopt assistants and agents faster than some organizations are standing up governance models.[^23] Each new prompt, integration, and autonomous action expands what the organization has to defend, whether through data leaking into a chatbot or an agent operating with more access than anyone intended. These exposures behave differently from the threats traditional controls were built to catch, so securing AI is a governance problem before it is a tooling one. Security leadership is now the key accountable partner in cross-functional AI governance. The organizations handling it well start from visibility. That means an accurate inventory of the AI systems, agents, and integrations already running, and clear limits on what each is allowed to do.

### Governance Owns This Now

Safe AI adoption has become a board-level question, and the responsibility has landed with security leadership rather than a specialist team off to the side. Cisco and Splunk found that 96% of CISOs are now accountable for AI governance, and 78% rank data leaks as their top concern.[^24] That exposure can put both the company and the CISO in difficult standing with regulators and the public.

Effective AI security begins with baseline observability and clear onboarding policies. Security teams build this groundwork by capturing tool deployments early, scoping initial access limits, and continuously evaluating agent behavior across integrations. Working within these guardrails from day one helps create the visibility needed to manage rapid deployment before security oversight falls behind.

> **96%** of CISOs are now accountable for AI governance  
> **78%** rank data leaks as their top concern  
> *(SOURCE: Cisco-Splunk)*

### Adoption Risks Outrunning Governance

The gap between how fast teams adopt AI and how fast they secure it is the core exposure. McKinsey reports that 62% of organizations are at least experimenting with AI agents and 23% are already scaling them, while the governance practices meant to contain the risk lag well behind.[^25]

Shadow AI widens the surface from the inside. As organizations adopt dozens of genAI tools, the prompts, conversation histories, and model logs those tools accumulate, sometimes called prompt exhaust, become a new collection surface. The people closest to these tools take the risk most seriously: 90% of generative-AI users rank shadow AI among their top three concerns, against 79% of non-users.[^26] Attackers have noticed. Rapid7 threat analysis reveals growing underground discussion of attackers targeting AI data stores and user interactions, including exfiltrating chatbot conversations through malicious browser extensions. Those logs can hold credentials, sensitive internal context, and step-by-step operational procedures.[^27]

### Agents Act Like Users, and Attackers Know It

Autonomous agents have potential to elevate enterprise risk because they can act with the standing access of the employees they assist. An agent with browser and terminal permissions can read, click, and execute across systems independently. If one of these agents is compromised, an attacker can use it to execute complex malicious tasks on command. Palo Alto Networks’ Unit 42 described exactly this scenario when it detailed how attackers turned a compromised internal assistant into a force multiplier by prompting it to assemble network maps and operational runbooks the intruder never had to build.[^28]

The pattern mirrors how attackers already abuse PowerShell and WMI: legitimate, trusted, and installed, only now the trusted tool reasons and acts. An agent has to be governed as a workload identity and as an application. It authenticates, holds permissions, and acts without a person driving it, which is why Factor 5 of this report, on agentic AI and identity, counts agents and service accounts among the non-human identities an organization now has to inventory and control.

### A Genuinely New Attack Surface

Enterprise AI opens one genuinely new attack technique and amplifies two older ones:
- **Prompt injection**: Hostile instructions hidden inside content an AI reads, like an email, a document, or a web page that redirects what AI does next.
- **Model poisoning**: Tampering with the data a model learns from, so the corruption ships inside the model itself and travels everywhere the model goes.
- **Agent-on-agent manipulation**: One compromised assistant issuing instructions to another, turning trusted automation into a relay the attacker controls.

The Open Worldwide Application Security Project (OWASP) ranks prompt injection and data and model poisoning among the ten most critical risks to large language model (LLM) applications.[^29]

OWASP has since published a separate list, the Top 10 for Agentic Applications, which catalogs threats specific to agents that make autonomous decisions, from goal hijacking to tool misuse to memory poisoning.[^30] API security is one foundational layer of this surface. Model endpoints, agent workflows, and tool integrations all run on API access that was rarely designed for autonomous use, and the flood of AI-built applications is shipping that exposure faster than it can be reviewed.[^31]

AI applications behave unlike the software that came before them. They take instructions from data, act on their own initiative, and reach across systems, so the questions that used to be answered at install time now have to be answered continuously. The discipline that answers all of it is old: assume nothing, verify everything, and investigate before concluding. The case study that follows this section illustrates why that last habit matters, depicting an incident that looked to the end user like valid AI app activity but turned out to be an underlying threat our SOC was familiar with.

### The OWASP Top 10 Risks for LLM Applications*

- **LLM01:2025 Prompt Injection**: User inputs directly or indirectly alter the model’s behavior or output in unintended ways, potentially bypassing safety protocols.
- **LLM02:2025 Sensitive Information Disclosure**: The model inadvertently exposes sensitive data, proprietary algorithms, or confidential information through its outputs.
- **LLM06:2025 Excessive Agency**: The LLM agent is granted unnecessary functionality, permissions, or autonomy, enabling damaging actions based on unexpected or manipulated outputs.
- **LLM07:2025 System Prompt Leakage**: The unintentional discovery of syst

---

[^1]: ©2026 The MITRE Corporation. This work is reproduced and distributed with the permission of The MITRE Corporation.
[^2]: All first-party telemetry is collected and analyzed in accordance with the Comcast privacy policy.
[^3]: Comcast Threat Research Lab (CTRL), *ResProxies – What Hasn’t Been Herd Yet*
[^4]: The Wall Street Journal, *How Hackers Found a Back Door Into the American Living Room*
[^5]: Cisco-Splunk, *The CISO Report 2026*
[^6]: Palo Alto Networks, *Unit 42 Global Incident Response Report 2026*
[^7]: Palo Alto Networks, *Unit 42 Global Incident Response Report 2026*
[^8]: Fortinet, *2026 Fortinet Global Threat Landscape Report from FortiGuard Labs*
[^9]: Mandiant, *M-Trends 2026 Report*
[^10]: CVE.org, *Published CVE Records 2018 - 2026*
[^11]: Google Threat Intelligence Group, *GTIG AI Threat Tracker: Advances in Threat Actor Usage of AI Tools*
[^12]: Comcast, *Early Indicators of the AI Accelerated Threat Environment*
[^13]: Anthropic, *Threat Intelligence Report: August 2025*
[^14]: Google, *GTIG AI Threat Tracker: Advances in Threat Actor Usage of AI Tools*
[^15]: NETSCOUT, *Unmasking the Swarm: The Evolving Tactics of Botnet-Driven DDoS Attacks*
[^16]: Databee, *Frontier AI is changing cyber risk faster than most organizations can respond*
[^17]: Comcast, *How Frontier AI Is Changing the Economics of Cybersecurity*
[^18]: Cisco Talos, *2025 Year in Review*
[^19]: Rapid7 Labs, *2026 Global Threat Landscape Report*
[^20]: Cisco Talos, *2025 Year in Review*
[^21]: Truesec, *Tamperedchef – The Bad PDF Editor*
[^22]: Trend Micro, *EvilAI Operators Use AI-Generated Code and Fake Apps for Far-Reaching Attacks*
[^23]: Cloud Security Alliance, *The Invisible Enterprise: Shadow AI and the Ungoverned Frontier*
[^24]: Cisco-Splunk, *The CISO Report 2026*
[^25]: McKinsey, *The state of AI in 2025*
[^26]: Cisco-Splunk, *The CISO Report 2026*
[^27]: Rapid7 Labs, *2026 Global Threat Landscape Report*
[^28]: Palo Alto Networks, *Unit 42 Global Incident Response Report 2026*
[^29]: OWASP, *Top 10 for LLM Applications 2025*
[^30]: OWASP GenAI Security Project, *Top 10 for Agentic Applications 2026*
[^31]: Akamai Security, *2026 State of the Internet*

---

em prompts
personal data, proprietary algorithms, or or internal instructions, which may reveal
confidential business details through its internal rules or facilitate prompt injection
generated outputs. attacks.
LLM03:2025 LLM08:2025
Supply Chain Vector and Embedding
Vulnerabilities introduced via third-party pre- Weaknesses
trained models, datasets, fine-tuning adapters,
Exploitable flaws in how vector databases
or deployment platforms that compromise
and embeddings are managed, leading to
system integrity.
unauthorized access, data leakage, or poisoned
retrieval-augmented generation (RAG).
LLM04:2025 LLM09:2025
Data and Model Poisoning Misinformation
Malicious manipulation of pre-training, fine- The model generates false, fabricated
tuning, or embedding data to introduce (hallucinated), or misleading information that
backdoors, biases, or degraded performance. users may over rely on to make critical decisions.
LLM05:2025 LLM10:2025
Improper Output Handling Unbounded Consumption
Insufficient validation or sanitization of LLM- Uncontrolled inference operations that drain
generated outputs before they are processed or computational resources, causing denial of
executed by downstream systems. service (DoS), financial exhaustion, or potential
model theft.
*Attribution: This material is based upon the “OWASP Top 10 for LLM Applications 2025” by the OWASP
Foundation, used under OWASP license and according to Creative Commons CC BY-SA 4.0. 33

Critical Factor 01 02 03 04 05 06
Recommendations for Leaders
Inventory every AI system and agent Defend the new surface directly
Stand up automated discovery of the models, Add controls for AI-specific techniques like prompt
assistants, integrations, and service accounts already injection and model poisoning, treat model
running, and record what each is allowed to access. endpoints and agent workflows as API security, and
You cannot govern what you cannot see. keep humans in the loop for high-consequence
agent actions.
Govern alongside adoption, not after it Detect what prevention misses
Give teams a sanctioned path to experiment while Managed detection and response is what caught the
keeping security, legal, and Governance, Risk, and incident in the case study that follows, “Compromised
Compliance (GRC) involved from the start, so the safe Dependency Unmasked Behind Familiar AI App
route is also the fast one and shadow AI loses its appeal. Behavior.” Continuous monitoring across identity,
endpoint, and network turns an AI-specific anomaly
into a contained one.
Apply least privilege and
watch the data leaving
Scope every agent and service account to the
minimum its task requires, rotate credentials on
schedule, and pair that with data loss prevention and
Secure Access Service Edge (SASE) or UTM controls
positioned to catch sensitive data moving into public
AI tools.
3344

Critical Factor 01 02 03 04 05 06
SOC Casebook:
Compromised
Dependency Unmasked
Behind Familiar AI App
Behavior
SNAPSHOT
After being alerted by the Comcast Business SOC, a user initially attributed
the suspicious endpoint activity to legitimate activity by their Claude Desktop
application. However, the SOC was able to verify the threat by matching the
behavior to a known node package manager (npm) supply chain compromise
and quarantined the machine before the threat could spread.
When Malware Hides within the Supply Chain
After the SOC notified a Comcast Business managed security customer of suspicious
endpoint activity, the customer initially believed the activity was simply normal
background processing by Claude Desktop.
The SOC determined the endpoint’s activity instead matched a known npm software
supply chain compromise pattern (T1546.016), in which a compromised Axios package
release pulled a malicious dependency during install (T1204.002/T1059.007), executing a
post-install script added by the attacker that contacted attacker-controlled infrastructure
(T1071.001) and dropped follow-on malware (T1105). When Claude Desktop fetched
software components required to complete a task from a public npm registry to which
it had been granted access, it inadvertently pulled a compromised Axios package.
The SOC combined intelligence-driven threat hunting and analyst validation to connect
the endpoint’s behavior to the documented npm compromise and explained clearly
why the activity was malicious. That clarity helped the customer see the real issue, and
the SOC was able to quarantine and rebuild the machine before the threat could spread.
Early action reduced the risk of stolen credentials, persistent attacker access, and
spread to other systems. This case also highlights a growing challenge of AI adoption.
As more users rely on AI desktop tools that connect to a variety of files, applications, and
workflows, malicious activity can blend in with expected AI app behavior.
35

| Critical Factor | 01 02 03 | 04 05 06 |     |     |
| --------------- | -------- | -------- | --- | --- |
Compromised Dependency Unmasked
Behind Familiar AI App Behavior
SOC Insights
| Attribution    |     |     | AI tools blur            | Explanation is a   |
| -------------- | --- | --- | ------------------------ | ------------------ |
| requires rigor |     |     | the baseline             | security control   |
|                |     |     | Desktop AI applications  | Detection reduces  |
Users can anchor on the  legitimately touch files,  exposure when the
applications they recognize.  applications, and network  customer acts. Clear
Concrete behavioral  resources, widening what  communication helped
evidence gives analysts the  looks normal, presenting  convert a finding into
standing to direct attention  malicious actors new  action in the form of
| to underlying activity. |     |     | places to hide. | quarantine. |
| ----------------------- | --- | --- | --------------- | ----------- |
36

Critical Factor 01 02 03 04 05 06
Critical Factor 04:
Attackers
Are Industrializing
Their Tools
Attacks now run on infrastructure and services
that attackers buy or rent at scale instead
of building themselves. Here, we cover the
industrialized supply side of today’s threat
landscape and how it’s used. Residential proxy
networks launder an attacker’s origin, DDoS is
sold as a subscription powered by botnets of
compromised Internet of Things (IoT) and business
devices, and some command-and-control
instructions have moved onto public blockchains,
where they are harder to remove or alter.
Underneath sits a maturing market where
nation-state tradecraft and a professionalized
criminal economy converge on the same
techniques and sell them as a service. AI
lowers the barrier further, letting more actors
run effective campaigns. When capability is
industrialized this way, origins are disguised
and infrastructure is disposable, rented, rotated,
and abandoned often faster than it can be
identified and taken down. Defense then turns
from blocking known-bad indicators toward
behavioral detection.
37

Critical Factor 01 02 03 04 05 06
Obfuscation Is the Default Posture
The sophistication of today’s threats lies in their resilience and
stealth. Attackers achieve both through native tooling, AI-
driven polymorphism, and the co-opting of trusted platforms,
operating under the camouflage of valid activity that signature-
based defenses weren’t built to flag. The industry telemetry is
blunt. Fortinet tied 48.9% of suspicious EDR activity to the abuse
of legitimate applications, scale achieved through native tooling
and automation rather than bespoke malware.32
In their 2026 threat report, Rapid7 documented how far co-opting
of tools for malicious activity extends, detailing an Advanced
Persistent Threat (APT) group that ran command and control
through Webex rooms, polling a legitimate collaboration platform
for encoded instructions.33 Our own telemetry also shows how
much room there is for threat traffic to hide inside allowed
channels. We recorded 12.6 billion events mapped to application
layer protocol (T1071). Rather than representing confirmed
command-and-control alone, this volume captures broad
security activity, including routine policy enforcement, suspicious
protocol behavior, and potential C2 traffic trying to hide inside
the ordinary web and DNS traffic that every network permits.
12.6 B
application layer
protocol events
detected
Decoder: AI-Driven Polymorphism
Polymorphic malware rewrites itself as it spreads,
a technique that predates AI by decades.
What AI changes is the economics.
Variant generation is now cheap and continuous,
so signature-based tools see far fewer repeats.
Signatures still carry value. Defense in depth pairs
them with reputation, sandboxing, and behavioral
analytics that anchor on what code does.
32 Fortinet, 2026 Fortinet Global Threat Landscape Report from FortiGuard Labs
33 Rapid7 Labs, 2026 Global Threat Landscape Report 38

Critical Factor 01 02 03 04 05 06
3.7 B
Compromised IoT: The Residential Proxy Machine proxy events detected
and analyzed by
One of the biggest components of industrialized cybercrime Comcast Business
infrastructure sits in ordinary homes and offices. Residential proxy
networks—large botnet herds of compromised consumer and
commercial devices—let attackers route traffic through addresses
that look unremarkable, bypassing firewall geo-blocking and IP
reputation block lists, and obscuring how exfiltrated data gets
routed.34 The Digital Citizens Alliance estimates 20 million of these
backdoors exist in the U.S. alone.35
Nation-state operators have made using them a standard tactic.
The FBI describes these networks as a go-to resource for state
hackers who want United States address space, and in April of 2026
agencies from nine countries warned jointly that Chinese state-
sponsored operators were routing through hacked consumer devices
to frustrate attribution.36
The Comcast Threat Research Lab helped expose one such
network at national scale based on analysis of internet traffic across
Comcast’s residential and commercial customer base. The trail
started with six IP addresses passed over by Microsoft and led to a
network of roughly 750,000 addresses in homes and businesses,
allegedly operated by a Chinese provider called IPidea. Google
dismantled its infrastructure under a court order in January, but the
network was running again within two weeks.37
CTRL has observed how these footholds are built. Proxy operators
plant their software on unpatched devices or devices using default
passwords that are exposed to the Internet, like low-cost video
surveillance cameras. They also may preinstall the malware on devices
before they ship, like certain streaming devices marketed for the use
of illegally streaming copyrighted content. The operator then chains
those devices together, routing each hop through the lowest-powered
always-on equipment available and obfuscating the path so that any
one node knows only the next hop, never the destination.
From there, the breach spreads sideways. Attackers who buy access
to a residential proxy network can reach other devices behind the
same business or home firewall, then jump from one device to the
next. In a business, for example, attackers can pivot from an infected
video camera to a phone on the same WiFi network. If that phone
joins a bring-your-own-device corporate network, the exposure travels
with it, and the compromised phone begins mapping the business
network and scanning for other devices the attacker can reach.
2.5 B
of them hopped
through multiple
devices to bury
their source
34 Comcast, ResProxies – What Hasn’t Been Herd Yet
35 Digital Citizens Alliance, Cybercrime by Doorbell 39
36, 37 Wall Street Journal, How Hackers Found a Back Door Into the American Living Room

| Critical Factor | 01 02 03 04 | 05 06 |     |     |     |
| --------------- | ----------- | ----- | --- | --- | --- |
During a 12-month period, Comcast Business detected 3.7 billion proxy events
(T1090), 2.5 billion of them multi-hop (T1090.003), traffic bounced through chains
of intermediary devices to bury its source. Comcast Business identified the
activity through command-and-control patterns, and the count excludes routine
proxy and virtual private network (VPN) traffic. Rapid7 reported a parallel surge
in operational relay boxes, private meshes of compromised edge devices that
state-nexus actors run for long-term, non-attributable access.38 Residential proxy
networks share that relay tradecraft and add a marketplace. Operators sell access
to each compromised device openly, and buyers use it for traffic routing, ad fraud,
and other schemes. Law enforcement has begun striking these networks at the
source. In July 2026, the FBI and industry partners seized hundreds of domains
tied to NetNut, a commercial residential proxy service that researchers link to a
botnet of at least two million hijacked consumer devices.39
How Hijacked Home  From left to right, the five stages depicted
below trace the residential proxy supply chain,
Devices Can Become
from the first compromised consumer device to
a Business Breach the business network it ultimately reaches.
| Compromise | Aggregation |     | Sale | Use | Expansion |
| ---------- | ----------- | --- | ---- | --- | --------- |
Proxy operators  Devices are  Access is  Attackers route  Attackers move
recruit ordinary  pooled into  rented through  traffic through  from device to
home and  proxy networks.  commercial  the pool to  device inside
business  Tunnels hop  proxy services. launder origin,  the home or
| devices into  | through the  |     |     | bypass geo- | office network  |
| ------------- | ------------ | --- | --- | ----------- | --------------- |
their network,  lowest-powered  blocking, and  until they reach
| entering         | equipment,       |     |     | obscure where     | a phone that      |
| ---------------- | ---------------- | --- | --- | ----------------- | ----------------- |
| through          | wrapped so each  |     |     | exfiltrated data  | carries the       |
| unpatched        | node knows only  |     |     | is going.         | exposure into     |
| or default-      | the next hop     |     |     |                   | a workplace.      |
| password gear    | and never the    |     |     |                   | From there,       |
| exposed to       | destination.     |     |     |                   | they can map      |
| the internet     |                  |     |     |                   | the corporate     |
| or shipping      |                  |     |     |                   | network, harvest  |
| the malware      |                  |     |     |                   | credentials, and  |
| preinstalled on  |                  |     |     |                   | reach sensitive   |
| digital photo    |                  |     |     |                   | data.             |
frames and
streaming boxes.
38 Rapid7 Labs, 2026 Global Threat Landscape Report
4400
39 Krebs on Security, FBI Seizes NetNut Proxy Platform, Popa Botnet

Critical Factor 01 02 03 04 05 06
DDoS as a Subscription
DDoS now frequently sells as a subscription. The Justice Department
describes the operators behind Aisuru, Kimwolf, and two related
botnets as running a cybercrime-as-a-service model, renting access to
more than three million infected devices, most of them digital video
recorders, web cameras, and WiFi routers. Aisuru alone issued more 57,000
than 200,000 attack commands and Kimwolf more than 25,000.40 Both
descend from Mirai, whose source code has been public for years, and
DDoS attacks were
belong to the generation NETSCOUT calls TurboMirai, built for high
mitigated by Comcast
output from compromised customer premises equipment.41
Business over a
Comcast Business mitigated 57,000 DDoS attacks over a 12-month period,
12-month period
including noteworthy techniques such as UDP floods, carpet bombing,
and DNS amplification. We also saw frequent use of short burst pulse-
wave attacks timed to end before traditional mitigation countermeasures
can engage. A significant number of the attacks Comcast Business
mitigated this year are tied to Aisuru and Kimwolf activity.
The subscription model shows up in how the attacks are built. Nearly
half of the DDoS attacks Comcast Business mitigated combined
multiple vectors in a single assault. These complex attacks are
commonly pre-packaged by booter services and sold to unskilled
operators, sometimes referred to as “script kiddies.” The vibe-hacking
services covered in the AI section of this report feed this same pipeline,
lowering the barrier to entry by allowing attackers to turn natural-
language requests into attack configurations.
Botnets frequently also do double duty as proxy infrastructure. Comcast
observed Kimwolf-variant DDoS attacks originating from residential
proxy devices, while NETSCOUT reports that Aisuru includes an onboard
residential proxy service used to reflect HTTPS application-layer attacks.42
Residential proxy activity extends far beyond these botnets, but the
overlap shows how the same compromised-device ecosystem can
supply both proxy capacity and DDoS scale.
40 US Department of Justice, Authorities disrupt world’s largest IoT DDoS botnets responsible for
record breaking attacks targeting victims worldwide 41
41,42 NETSCOUT, Unmasking the Swarm: The Evolving Tactics of Botnet-Driven DDoS Attacks

Critical Factor 01 02 03 04 05 06
Once-Elite Tradecraft, Now for Rent or Hire
Nation-state tradecraft and a professionalized criminal economy now
converge on the same techniques, and sophisticated capability is increasingly
rented rather than built. Comcast Business detected 18,159 attempts to
obtain capabilities (T1588), attackers seeking ready-made tooling instead of
developing their own.
The rented infrastructure is deliberately ephemeral, stood up and torn
down before its indicators can propagate through defensive feeds. At the
same time, the commercialization of these rental services allows tradecraft
that once belonged exclusively to nation-states to trickle down to low-tier
criminal operations. For example, the Comcast Threat Research Lab now
sees opportunistic threat actors hiding C2 instructions inside immutable
blockchain smart contracts. Because infrastructure hosted on a public
blockchain cannot be taken down at the source, defenders can no longer
rely on traditional infrastructure takedowns. This forces security teams to
focus on network-, endpoint-, and ecosystem-level containment instead.
Commodity AI tools accelerate this shift, putting complex C2 obfuscation
and steganography within reach through just a few hours of prompting.
When advanced tradecraft spreads this broadly, static threat indicators lose
their value, making behavioral detection essential.
Recommendations for Leaders
Close the easy doors Do not rely on indicators alone
Patch and update edge and IoT equipment, Combine them with behavior, identity, and
change default passwords, and inventory the context. Rented infrastructure is ephemeral and
low-powered, always-on devices attackers favor origins are laundered, so anchor detection in
as footholds, including hardware employees behavioral analysis and managed detection and
bring in. response rather than known-bad lists.
Put DDoS mitigation upstream Buy reach you cannot build
Subscription-scale attacks demand network-layer Work with a security partner at the leading edge
mitigation from a provider positioned to absorb of threat discovery, with visibility broad enough to
and scrub traffic before it reaches your perimeter. spot industrialized infrastructure as it stands up.
4422

Critical Factor 01 02 03 04 05 06
SOC Casebook:
Device Code Phishing
Bypasses MFA,
Exfiltration Stopped in
Progress
SNAPSHOT
An attacker convinced a user to approve a device code on a genuine Microsoft
login page, taking an access token and sidestepping MFA. Cloud identity
monitoring caught the anomalous grant, and the Comcast Business SOC
revoked the token while email exfiltration was underway.
A Valid Login in the Wrong Hands
A customer was hit with a device code phishing attack (T1566.002). The actor tricked
a user into entering an attacker-supplied device code on a legitimate Microsoft
page. Because the user completed authentication themselves, the attacker received
an application access token (T1550.001) and bypassed MFA entirely. Holding a valid
token, the attacker operated as the user (T1078.004), with no malware for endpoint
tools to detect.
The attacker then ran a custom Python script (T1059.006) to reach the Microsoft
Graph API from a commercial virtual private server (VPS) (T1583.003), enumerate the
mailbox, and attempt remote email collection (T1114.002), downloading the emails in
the user’s inbox.
Cloud identity monitoring detected the anomalous device code authorization and
follow-on authentication from a commercial VPS rather than the user’s expected
location. Our investigation surfaced the bulk Graph API access. The SOC revoked the
token, stopped the exfiltration, and scoped the data accessed.
43

| Critical Factor | 01 02 03 04 | 05 06 |     |
| --------------- | ----------- | ----- | --- |
Device Code Phishing Bypasses MFA,
Exfiltration Stopped in Progress
SOC Insights
| MFA is not a  |     | Endpoint-        | Containment     |
| ------------- | --- | ---------------- | --------------- |
| finish line   |     | only visibility  | plus policy     |
|               |     | misses it        | closes the door |
Because the attacker
never had access to the
Device code phishing  device endpoint, checks  Revoking the token
turns the user’s own valid  didn’t pick up the threat.  stopped the theft, and
authentication against  Cloud identity monitoring,  a change to conditional
them. Identity behavior,  catalog awareness, and  access removed device
not the login, is where it  location context surfaced  code flow as an option
| becomes visible. |     | the event instead. | going forward. |
| ---------------- | --- | ------------------ | -------------- |
44

Critical Factor 01 02 03 04 05 06
Critical Factor 05:
Agentic AI Is Pressurizing
Identity Management
Attackers have long preferred to log in rather
than break in, and when they arrive holding valid
credentials, traditional network boundaries do little.
Stolen credentials and hijacked sessions are hard
for signature-based defenses to catch because the
activity that follows looks like authorized work. As the
number of human and machine identities explodes,
the problem compounds. APIs, service accounts,
and AI agents are multiplying into a class of non-
human identities that organizations could struggle to
inventory or govern. This section examines why risk
now concentrates in identity, what attackers do once
they hold one, how fast the surface is growing, and
why continuous, AI-powered, identity-based security
is the path forward.
45

Critical Factor 01 02 03 04 05 06
Identity Is the Center of Risk
Risk signal concentrates in one place: identity. Across the incidents
Rapid7 investigated in their 2026 Global Threat Landscape Report, the
abuse of valid accounts, frequently enabled by missing or lax multi-factor
authentication, was the most common initial access vector, present in 43.9%
of cases.43 Its analysts drew a blunt conclusion for leadership: Unauthorized
access to legitimate user and service identities is the principal exposure
most organizations carry. One compromised credential can create the same
exposure as an unpatched, internet-facing system.
Credentials have also shifted further into the attack chain while staying
just as important. Attackers now often enter through edge device and VPN
exploits rather than a stolen password at the front door. The credentials,
frequently harvested through the social engineering covered earlier in this
report, do their heaviest work right after entry, across privilege escalation,
lateral movement, and data exfiltration.
Using stolen credentials and hijacked sessions, attackers mimic legitimate
users, and identity becomes the way in, the path to privilege, and the
mechanism for lateral movement.
Stolen credentials are for sale in bulk. Fortinet’s dark web monitoring
recorded 4.6 billion “stealer logs” (the credential files that infostealer
malware pulls off an infected machine), traded or shared on underground
marketplaces in 2025. Fortinet measured that as a 79.1% increase year over
year.44 Every log is a ready-made disguise: passwords, cookies, and session
tokens waiting to be leveraged against corporate systems.
Even the sign-in itself can be laundered. Residential proxy networks built
from compromised home devices (covered in the previous section of this
report) are used by attackers to replay stolen credentials from ordinary
residential IP addresses near their victims. The login attempt then passes
the location and reputation checks that would flag a login from overseas.
The Comcast Threat Research Lab helped expose one such network
operating at a national scale.45
Initial Access Vector
43.9% of incidents Rapid7 observed in 2025 were
attributed to missing or lax MFA
43 Rapid7 Labs, 2026 Global Threat Landscape Report
44 Fortinet, 2026 Fortinet Global Threat Landscape Report from FortiGuard Labs
45 Wall Street Journal, How Hackers Found a Back Door Into the American Living Room 46

Critical Factor 01 02 03 04 05 06
Identity Expansion Risks Outpacing Legacy Governance
The number and type of identities defenders must monitor is growing
faster than legacy governance models were built to handle. APIs, service
accounts, automation roles, and AI agents are multiplying. According to
Palo Alto Networks, there are now 109 machine identities for every human
identity in the enterprise.46 Risk is increased when non-human identities are
overprivileged, depend on long-lived credentials, and receive inconsistent
monitoring.
The inventory problem is already visible in the API layer. Akamai found
that only 23% of security teams who maintain what they consider a full API
inventory actually know which of their APIs return sensitive data.47 The same
gap runs through enterprise AI deployment. The agents and connectors
described in Factor 3 are non-human identities in their own right, and every
new AI integration adds another set of credentials and permissions that
someone has to own and monitor.
Once an Identity Is Compromised
Once an attacker holds a working credential, they operate as an
authenticated user, and the problem shifts from blocking known bad
indicators to spotting how legitimate access is being misused. Over the past
Comcast Business
year, Comcast Business observed the nature of misused identity at scale. We
blocked 105.8 million events mapped to exploitation for privilege escalation blocked 105.8 million
(T1068) and blocked 78,000 mapped to lateral movement. Attackers
privilege escalation
manipulate accounts to persist through unauthorized password resets,
malicious inbox-forwarding rules, and backdoor accounts built to survive events and 78,000
a standard password reset. Account manipulation was the top post-access
behavior Comcast Business detected in our MDR telemetry, at roughly lateral movement
62,500 alerts.
events in one year
Along the way, attackers attempt to harvest more keys. Comcast Business
detected 181 million events mapped to OS Credential Dumping (T1003),
almost all of them attempts to read the Linux credential files /etc/passwd
and /etc/shadow (T1003.008). That single sub-technique accounts for roughly
94% of all credential access activity we detected, and the volume reflects
automated scanning at perimeter scale rather than confirmed credential
theft. Attackers work quietly, living off the land inside authorized tools and
clearing logs behind them to frustrate forensics.
Multi-factor authentication is a must, though not a panacea. Adversaries
use MFA fatigue and adversary-in-the-middle tricks, forcing communication
between networks through an adversary-controlled system to bypass it.
Stealing a valid session token steps around the check entirely. Among the
credential access techniques detected by Comcast Business, Web Session
Cookie theft (T1539) accounted for 316,000 events and Adversary-in-the-
Middle (T1557) for 7,653, both targeting authentication while it is in transit.
They record attempts against authentication rather than confirmed session
theft. The adversary-in-the-middle total is dominated by DHCP spoofing, a
network-layer technique, rather than by session interception.
Both sit among the 15 distinct credential access techniques Comcast
Business observed over the reporting period, from brute force to MFA
bombing, Kerberoasting, and keylogging.
46 Palo Alto Networks, 2026 Identity Security Landscape Report
47 Akamai Security, 2026 State of the Internet 47

Critical Factor 01 02 03 04 05 06
Distinct Credential Access Techniques
Detected by Comcast Business
Detection has to continue after login. This activity slips past exploit-based and malware-based defenses
and surfaces only as authenticated behavior that does not fit the user or the moment. Catching it takes
continuous behavioral analysis and managed detection and response backed by a security operations
center staffed around the clock, since an anomalous session is only actionable while it is still open.
Technique ID What it is
Extracting credentials from operating
OS Credential Dumping T1003
system memory or files
Capturing credentials in transit across
Network Sniffing T1040
the network
Recording what a user types, including
Input Capture T1056
keylogging
Guessing, spraying, or stuffing
Brute Force T1110
credentials until one works
Coercing a system into authenticating
Forced Authentication T1187
to attacker infrastructure
Exploiting a software flaw to obtain
Exploitation for Credential Access T1212
credentials
Taking OAuth or application tokens to
Steal Application Access Token T1528
act as the user
Taking session cookies to resume an
Steal Web Session Cookie T1539
authenticated session
Finding credentials left in files,
Unsecured Credentials T1552
registries, or private keys
Pulling saved credentials from browsers
Credentials from Password Stores T1555
or password managers
Altering authentication so attacker
Modify Authentication Process T1556
access persists
Adversary-in-the-Middle T1557 Intercepting authentication in transit
Kerberoasting and AS-REP roasting
Steal or Forge Kerberos Tickets T1558
against Active Directory
Flooding a user with prompts until one
MFA Request Generation T1621
is approved
Abusing certificates to impersonate an
Steal or Forge Authentication Certificates T1649
identity
48

Critical Factor 01 02 03 04 05 06
What MDR Sees
Data from roughly 590,000 Comcast Business MDR alerts over a
12-month period confirms that identity-based events now drive the
majority of detections.
Identity leads Edge pressure Token theft
never stops is rising
Account manipulation
(62,500), valid account
abuse (46,600), and brute Session cookie theft and
force (40,700) are the three Failed VPN logins run in forged credentials both
largest mapped behaviors. the tens of thousands, climbed, the signature of
Nearly every top detection sustained across the full attackers bypassing MFA
is an authentication event. period. rather than breaking it.
The Architectural Answer:
Continuous Verification and Authorization
In Cisco and Splunk’s
CISO research
Verifying a user once at the front door offers little ongoing assurance
when one valid login can unlock lateral movement across the 98% 94%
environment, and the teams responsible for catching it are already
saturated. In Cisco and Splunk’s CISO research, 98% report high alert report struggle with
volumes and 94% struggle with high false alert rates.48 What matters is high alert high false
continuously confirming who or what is acting and whether that action volumes alert rates
is authorized at that moment. Validating identity and authorizing action
are separate problems, and for non-human identities especially, the
questions are:
• Who authorized this agent?
• For what purpose?
• What can it do right now?
In practice, identity becomes the control plane checked across every layer
of a zero-trust architecture, supported by continuous access evaluation,
shorter token lifetimes, least-privilege access, and microsegmentation
that contains the blast radius when a credential does fall. Sustaining that
verification across every layer takes orchestration that a managed security
provider can deliver.
Compromised identity is the precursor to business impact. Unauthorized
access to legitimate user and service identities can lead to ransomware,
business email compromise, and data theft.
48 Cisco-Splunk, The CISO Report 2026 49

Critical Factor 01 02 03 04 05 06
From Stolen Login to Ransom Note
Rapid7 reports that weak or missing multi-factor
authentication opened 43.9% of the intrusions
they investigated, the leading access vector in nine
of the last twelve quarters. Ransomware was
the outcome in 42% of those same investigations.49
Access brokers fuel this pipeline by selling compromised credentials directly
to ransomware affiliates who skip the initial breach step entirely. Comcast
Business MDR telemetry shows what happens once an attacker uses those
credentials to gain access. File analysis confirmed 21 distinct attacker tools
saved locally on compromised systems. This pre-ransomware kit included
credential theft utilities, Active Directory mapping software, and bulk
exfiltration tools. The “Friday Night Lateral Movement Contained Before the
Weekend” case study that follows this section shows how defenders can catch
this staging phase and interrupt the attack chain before encryption begins.
Recommendations for Leaders
Treat MFA as a baseline Verify continuously,
authorize continuously
Add OAuth application governance, token
binding where supported, privileged and just- Move to continuous access evaluation and
in-time access, named ownership for workload shorter token lifetimes, and confirm at the
identities, secret rotation, and removal of moment of action that both the identity and
inactive identities. the authorization still hold.
Govern the non-human population Check what an identity
may do, never only who it is
Build an automated inventory of APIs, service
accounts, and AI agents with their attributes, For non-human identities especially, validate
because it is impossible to secure what is not permissions continuously rather than at
properly mapped. onboarding.
Detect the login that lies
Anchor identity defense in behavioral analysis
and managed detection and response, because a
valid credential in the wrong hands produces no
malware signal to catch.
49 Rapid7 Labs, 2026 Global Threat Landscape Report 50

Critical Factor 01 02 03 04 05 06
SOC Casebook:
Friday Night Lateral
Movement Contained
Before the Weekend
SNAPSHOT
An attacker used stolen VPN credentials to enter a network on a Friday evening
and stage for a weekend ransomware deployment. MDR flagged the lateral
movement and credential dumping that evening, and the Comcast Business
SOC contained the intrusion before the window the attacker counted on.
Reading Ransomware Intent Before the Payload
A threat actor authenticated to a company’s VPN using compromised credentials
(T1078) on a Friday evening, entering through external remote services (T1133). The
attacker then began moving laterally (T1021) and exhibiting methodical expansion,
which often precedes a larger operation.
On one system, the attacker dumped Local Security Authority (LSA) credential
secrets (T1003.004), obtaining more credentials to fuel further movement. The
timing and observed techniques were consistent with staging for a weekend
ransomware deployment (T1486), often paired with attempts to inhibit system
recovery (T1490) before encryption. Timing attacks during weekends and holidays
could be a deliberate tactic to exploit reduced incident response availability.
Behavioral detection identified the lateral movement and credential dumping
in progress on Friday evening, correlating timing and technique against known
ransomware pre-staging patterns. Rather than treating it as a routine after-hours
alert, the SOC escalated with high priority, quarantined the impacted systems,
and contacted the customer, halting the chain and preventing the domain-wide
encryption the staging pointed toward.
51

| Critical Factor | 01 02 03 04 | 05 06 |     |
| --------------- | ----------- | ----- | --- |
Friday Night Lateral Movement
Contained Before the Weekend
SOC Insights
| Attackers      |     | Valid accounts  | Credential    |
| -------------- | --- | --------------- | ------------- |
| weaponize the  |     | bypass the      | dumping is a  |
| calendar       |     | perimeter       | pivot point   |
Because the attacker  LSA data extraction is
Threat actors often stage  logged in with  a clear staging step.
intrusions leading into the  compromised VPN  Catching it mid-chain
weekend or over holidays,  credentials, the initial  buys the window that
hoping for a slower  entry appeared perfectly  stops full deployment.
organizational response. legitimate.
52

Critical Factor 01 02 03 04 05 06
Critical Factor 06:
Supply Chain
Compromise Is a
Growing Threat
A highly leveraged path into a hardened
organization can run through less secure
trusted suppliers and integrations. Rather
than attacking each target directly,
adversaries attempt to compromise third-
party software, vendors, and privileged
integrations that hold standing access, so
a single upstream compromise becomes a
downstream event for everyone connected
to it. Supply chain compromise is among the
hardest activities to catch, because malicious
code rides inside legitimate software and
clears the controls designed to allow that
software through. These compromises often
require a combination of provenance controls,
runtime detection, threat intelligence, and
expert hunting. For many enterprises, the gap
is one of practice rather than awareness—
security leaders widely recognize the risk,
but few map their ecosystems or rehearse
recovery with the partners they depend on.
53

Critical Factor 01 02 03 04 05 06
Trust Is the Attack Surface
As businesses rely on more third-party software, systems, and vendors,
attackers gain opportunities to exploit trusted relationships instead of
attacking each organization directly. One compromised supplier gives an
attacker a pathway into every customer connected to it, and the customers
often cannot see where the risk originated.
Vendors hold pre-established VPN and remote-access tunnels into
their customers’ environments, standing pathways that carry the trust
of an approved relationship and rarely face the scrutiny applied to a
new connection. Palo Alto Networks’ Unit 42 showed how valuable that
privileged plumbing has become. It reported that 39% of observed
command-and-control techniques abused legitimate remote access
tools like the Remote Monitoring & Management (RMM) and Mobile
Device Management (MDM) platforms that hold administrative access to
downstream client tenants.50
258 days
Average time to identify and contain
supply chain compromises
SOURCE: IBM, Cost of a Data Breach Report, 2026
50 Palo Alto Networks, Unit 42 Global Incident Response Report 2026 54

Critical Factor 01 02 03 04 05 06
Why It Slips Through
Supply chain compromise clears controls because attackers hide
malicious code within trusted software those controls are designed
to allow. The malicious code is signed, expected, and delivered
through the same channels as every clean update, so it may pass
controls that trust the publisher, signature, repository, or update The
channel. Many compromises surface retroactively through threat
hunting, rather than through automated alerts, and the automated Dependency
supply-chain alerts that do fire frequently prove to be false positives
on review. Chain
This is a domain where expert human analysis carries the load.
Comcast Business detected just 78 events mapped to direct supply
Modern software is assembled,
chain compromise (T1195) over the course of a year, against millions
mostly from open-source
of events touching vendor connectivity, and the small count is the
packages. Each package pulls
story: each one marks the rare moment a weaponized software or
in packages of its own, called
update channel becomes visible at all. transitive dependencies,
that developers may never
Poisoning the Well see or review. One poisoned
library upstream can covertly
Developer resources have become a primary vector. Attackers hijack
install across thousands of
maintainer accounts and inject malicious code into widely used
organizations during routine
packages, poisoning the public repositories, so that one breach
builds. A software bill of
propagates at ecosystem scale.
materials (SBOM) can shorten
that discovery from weeks
The self-replicating Shai-Hulud worm showed the ceiling in
to hours when it is accurate,
September 2025, compromising over 500 npm packages by stealing
current, and connected to asset
developer credentials and abusing maintainer accounts. CISA
and dependency management.
documented the mechanism in an alert on September 23, 2025. The
malware scanned the developer environment for credentials, took
GitHub tokens and cloud API keys, then authenticated to the registry
as the compromised developer to publish more infected versions.
The tools a developer trusts became the means of harvest.51
The exposure runs deep in the stack. Cisco Talos found that about
25% of the top 100 most targeted vulnerabilities sit in frameworks
and libraries used across the software ecosystem. Components like
Log4j, Spring, and OpenSSL are foundational to how applications
and network appliances operate, which gives a single CVE mass-
exploitation potential across industries.52
51 CISA, Widespread Supply Chain Compromise Impacting npm Ecosystem
52 Cisco Talos, 2025 Year in Review 55

Critical Factor 01 02 03 04 05 06
The SaaS Extension
Exploitation of SaaS applications extends the problem of software granted
standing access into the cloud. SaaS integrations run on OAuth apps, API
keys, and automated workflows that carry persistent, often administrative
permissions, and a single trusted integration can become a path into many
connected environments at once.
The FBI documented the pattern in a September 2025 alert on two criminal
groups compromising Salesforce instances for data theft and extortion.
One group phoned help desks and talked privileged users into approving
a malicious connected app. The other stole OAuth tokens belonging to the
Salesloft Drift chatbot integration, then queried connected environments
as the trusted application. That single integration reached more than 700
organizations.53
Unit 42, meanwhile, found data from SaaS applications relevant to 23%
of its cases in 2025, up steadily from 6% in 2022.54 The governance gap is
measured, and it matches the pattern this section opened with. Among
large companies, 65% now rank third-party and supply chain vulnerabilities
as their greatest challenge, yet only 33% map their supply chain ecosystems
in detail and only 27% rehearse incident recovery with their partners.55
Awareness has arrived. Practice is still catching up.
65%
of large companies rank third-party and supply chain
vulnerabilities as their greatest challenge
33% map supply 27% rehearse
chain incident
ecosystems recovery with
in detail their partners
SOURCE: World Economic Forum
53 FBI, Cyber Criminal Groups UNC6040 and UNC6395 Compromising Salesforce Instances for Data Theft and Extortion
54 Palo Alto Networks, Unit 42 Global Incident Response Report 2026 56
55 World Economic Forum, Global Cybersecurity Outlook 2026

Critical Factor 01 02 03 04 05 06
Recommendations for Leaders
Maintain a dynamic software bill of Delay non-critical updates by at least
materials 24 hours, if possible
Track direct and transitive dependencies, and The broader security community surfaces most
connect the inventory to asset management so a malicious alterations quickly; a short buffer lets
poisoned upstream library is findable quickly. it work for you.
Govern vendor and integration access Map the ecosystem and rehearse
Apply least privilege to third-party integrations, recovery with partners
OAuth apps, and RMM and MDM tools, monitor Treat supply chain risk as continuous defense
how that access is used, and rotate keys on a rather than a compliance checklist.
schedule.
Hunt for what prevention clears
Because these intrusions arrive through allowed
channels, lean on threat hunting and behavioral
analysis to find the compromise that signature
tools were built to trust.
5577

4.0
Post-Quantum
Cryptography &
Data Sovereignty:
Preparing for the
Next Trust Boundary
Fully viable, fault-tolerant quantum
computers are still on the horizon, but the
risk they pose already exists.
Security agencies and industry experts warn that some
adversaries may be collecting encrypted data today with the
intent of decrypting it once a cryptanalytically relevant quantum
computer exists, a strategy known as “harvest now, decrypt
later.”56 For data with a long shelf life, including intellectual
property, health and financial records, contracts, and credentials,
the exposure window has already opened.
56 Cloud Security Alliance, Harvest Now, Decrypt Later: Quantum Risk to AI Infrastructure 58

Response, though, will at least in part follow policy. NIST finalized the first
post-quantum encryption standards in August 2024, giving engineering
teams stable targets.57 In June 2026, Executive Order 14412 directed the
Federal Acquisition Regulatory (FAR) Council to publish proposed rules for a
federal transition to post-quantum cryptography.58 While a proposed rule is
not yet a final binding contractor requirement, it signals a strong push toward
compliance with NIST standards by the end of 2030, a move that will likely pull
much of the private sector onto a similar timeline. The order also directs CISA
and NIST to develop guidance on minimum elements for a cryptographic
bill of materials, or CBOM, though it does not by itself define a mature
implementation standard. This effort extends the ingredient-list discipline the
supply chain section applies to software into encryption itself.
Comcast is already several steps into that work. The Comcast cybersecurity
team began a multi-year post-quantum cryptography (PQC) migration with a
practical roadmap and published the approach in March 2026. It establishes
a continuously maintained cryptographic inventory. An open-source risk
framework, CARAF, turns that inventory into migrate, phase-out, or accept-risk
decisions, seeded by discovery tooling called xIPHER that builds cryptographic
inventories and CBOMs. Crypto-agility through well-defined interfaces lets
dependent systems adopt new algorithms without rewrites.59
Every interaction with an AI model scatters
data further, as prompts and outputs are
logged, cached, or absorbed into training
sets across external infrastructure.
PQC readiness depends not only on stronger algorithms, but also on knowing
which systems, vendors, certificates, keys, protocols, and data stores rely on
vulnerable cryptography. That inventory shows an organization what needs
security and where its cryptography lives, but it only answers part of the overall
picture. Where the underlying data lives, and who governs it, is the domain of
data sovereignty.
Knowing where sensitive data resides has become difficult. Perimeterless
multicloud architectures have already dissolved the clear chain of custody that
traditional databases once provided, and enterprise AI accelerates this loss of
control. Every interaction with an AI model scatters data further, as prompts
and outputs are logged, cached, or absorbed into training sets across external
infrastructure. Meanwhile, autonomous agents can infer or reconstruct
confidential information, creating a scattered footprint where data origin and
location become nearly impossible to verify.
Securing this scattered information requires a firm understanding of data
sovereignty, which extends far beyond basic data lineage or provenance. Data
sovereignty defines where information physically resides, which regulatory
frameworks govern it, who holds operational control, and who can authorize
transfers across jurisdictions. Re-establishing this chain of custody is a
foundational step that directly supports post-quantum encryption readiness.
57 NIST, NIST Releases First 3 Finalized Post-Quantum Encryption Standards
58 White House, Securing the Nation Against Advanced Cryptographic Attacks 59
59 Comcast, Our Post-Quantum Cryptography Journey: From Awareness to Action

Post-Quantum
Readiness
Learn more about Comcast’s
quantum-readiness roadmap,
our threat analysis, and the
open-source PQC toolkit our
teams built to find and replace
vulnerable cryptography.
Quantum Computing:
Sovereign controls regulate how data moves, while post-quantum Supercharging the Future of
cryptography protects that data wherever it resides. Organizations Internet Delivery
can begin by auditing where their sensitive data and cryptographic
assets live, prioritizing long-lived records for protection, and Read more
embedding crypto-agility into vendor procurement. While provider-
operated SASE and secure-edge gateways can absorb part of
Our Post-Quantum
the transport burden, network upgrades alone are insufficient. Cryptography Journey:
A complete post-quantum transition requires a comprehensive From Awareness to Action
roadmap that accounts for applications, public key infrastructure,
endpoint hardware, protocols, digital certificates, and code signing Read more
across the vendor ecosystem.
That roadmap also has to cover the hybrid transition period, when Is the Cryptography
systems run classical and post-quantum algorithms side by side, Sky Falling?
and the certificate lifecycle work of reissuing, rotating, and retiring
Read more
the certificates that touch nearly every system.
Recommendations for Leaders
Manage PQC as a staged Build cryptographic inventories
migration program and CBOMs
Structure quantum readiness as an ongoing, phased Map all vulnerable algorithms, certificates, keys, protocols,
operational program with clear risk-scoring and exception- and data stores across internal and third-party environments.
handling procedures rather than a one-time upgrade.
Require vendor disclosures and Modernize certificate lifecycles and
crypto-agility test hybrid models
Mandate that vendors disclose algorithm dependencies Update certificate management processes and evaluate
and migration roadmaps while embedding crypto-agile hybrid PQC implementations in representative production
architecture into procurement requirements. environments.
Assert data sovereignty controls
Audit physical data locations and establish explicit guardrails
across multicloud and AI workflows.
60

5.0
Recommendations
and Actions for
the Machine Age
of Cybercrime
Each section of this report closes with specific
recommendations that contribute to an
overarching defensive strategy.
Those thirty-four actions can be distilled down to five key
strategic moves we consider critical. While the attack methods
described in this report vary widely, organizations can best
defend against them by adopting one consistent security
posture. These recommendations are drawn directly from
what the Comcast Business security engineers and analysts
see working across thousands of customer environments.
61

The five moves that
matter most
01 Shift to 02 Assume 03 Treat
machine- compromise identity as a
speed, and pivot to continuous
orchestrated behavioral control
defense threat hunting plane
Exploitation now begins Some intrusions succeed. When attackers log in
before patches exist, Some clicks land, some rather than break in,
and intrusions can reach credentials get phished, identity is the perimeter
exfiltration in minutes. and supply chain that matters. Enforce
Match machine speed with compromise arrives phishing-resistant MFA and
machine speed. Orchestrate through channels built to privileged account control,
detection and response trust it. Train employees and verify continuously
across network, endpoint, into a first line of defense, rather than once at the
and identity, automate then plan for the threats door. That means shorter
remediation, and prioritize that get through. Anchor token lifetimes, continuous
actively exploited flaws over detection in behavior rather access evaluation, and
raw severity scores. Put than known-bad indicators, checking authorization
DDoS mitigation upstream and make proactive, at the moment of access.
at the network layer, where hypothesis-driven hunting Extend the same discipline
subscription-scale attacks routine. to non-human identities,
are absorbed before they scoping every agent,
reach you. service account, and
vendor integration to least
privilege, with keys rotated
on schedule.
04 Govern the AI and 05 Extend zero trust to
software ecosystem harden a dissolving
continuously edge
You cannot secure what you cannot see. The perimeter now includes home routers, IoT
Inventory every AI system, agent, and equipment, browsers, and SaaS integrations.
integration, and give teams a sanctioned Patch public-facing systems quickly, retire
path so the safe route is also the fast one. default passwords, and inventory the always-
Track software dependencies through a on devices attackers favor as footholds. Where
bill of materials, delay non-critical updates exploitation moves faster than patching,
a day, and extend the same ingredient-list compensate with detection and least-
discipline to cryptography as post-quantum privilege access. Manage the browser like
deadlines arrive. infrastructure. Verify explicitly everywhere,
because the boundary has moved into every
device and session.
62

Why Orchestration Matters
These five strategic priorities cannot operate as isolated initiatives.
Orchestration is needed to bring individual security solutions together
and turn scattered signals into a unified response. And by applying
artificial intelligence across the entire environment, security teams
can match the speed and scale of AI-powered adversaries. Ultimately,
orchestration converts fresh threat intelligence into active detections and
automated responses that help safeguard operational continuity before
intrusions can escalate.
The question facing enterprise
security leaders is whether to
build this integrated defense in-
house or partner with a managed
services provider that already
executes it at scale.
What Lies Ahead for Enterprise
Cybersecurity Leaders
The honest planning assumption for the year ahead is more unknowns:
threats with no known signature, arriving faster than disclosure cycles.
That assumption favors behavioral analysis over known-bad matching,
and it favors running the same advanced discovery tools attackers use.
For Comcast Business, that means finding the vulnerabilities in customer
environments before someone else does.
Readiness can be quantified. It shows in containment speed inside a
window measured in hours, in how far behavioral coverage reaches into
identity and cloud, and in whether a cryptographic inventory exists at
all. The cryptographic question is already past the planning stage. Post-
quantum cryptography has moved from an awareness exercise to an
active migration with regulatory deadlines behind it.
63

6.0
How Comcast
Business Can
Help
The threat landscape this report describes is
too fast, too large, and too complex for point
solutions or siloed teams to manage alone.
Defending against it requires an orchestrator with a network
vantage point that pure-play security providers cannot match.
Operating from the network core to the far edge, Comcast
Business maintains sweeping visibility across a broad, multi-
vendor ecosystem. This perspective reveals not only the
threats hitting the perimeter, but also how malicious activity
moves once inside.
By connecting vast network intelligence, endpoint signals,
identity activity, and partner telemetry with human expertise,
Comcast Business makes sense of complex threat signals and
acts fast enough to matter. Rather than simply reporting on
threats, Comcast Business offers solutions to detect activity,
contain intrusions, and help protect businesses, using a
multilayered portfolio of security solutions.
64

Managed Detection and Response (MDR) Vulnerability Scanning and Exposure
Management
A fully managed Extended Detection and Response
(XDR) SecOps platform, MDR combines AI-enabled Designed to get ahead of attackers, these proactive
threat detection, Security Information and Event assessment services identify, prioritize, and remediate
Management (SIEM), 24/7 SOC monitoring, and human weaknesses such as unpatched software, open ports,
threat hunters who investigate and triage incidents and misconfigurations before attackers exploit them.
in real time. It is built for the central challenge of this With post-disclosure time-to-exploit continuing to shrink
year’s report: automated detection and response run and pre-disclosure exploits becoming more common,
continuously at machine speed, helping to contain ongoing automated scanning is critical to help keep the
threats before they can escalate into incidents. attack surface as small and well-fortified as possible.
Managed Endpoint Detection and Response
SecurityEdge™ and SecurityEdge™ Preferred
(EDR)
Built for small businesses, these solutions deliver
This service continuously monitors laptops, servers, network-native security. SecurityEdge™ uses DNS
and other endpoints, using AI and machine learning filtering to help block malware, phishing, ransomware,
to detect ransomware, malware, credential-theft tools, and botnet activity across every connected device,
and threats that evade traditional antivirus. When with threat intelligence refreshed every five minutes
EDR is combined with MDR, SOC analysts validate and hassle-free setup. SecurityEdge™ Preferred
alerts and trigger automated containment to prevent builds on that foundation, adding next-gen firewall
a single compromised device from becoming a and IP-based threat blocking to bring big-business
network-wide incident. protection to smaller teams.
Secure Access Service Edge (SASE) Comcast Government Services
Delivered via the cloud, SASE integrates SD-WAN These Managed Security Services are built for federal
connectivity with security functions under one centrally missions, delivered by Comcast Government Services
managed service: zero trust network access (ZTNA), powered by Comcast Business. A unified approach
secure web gateway (SWG), DNS security, cloud access integrates connectivity, cloud, and security operations,
security broker (CASB), and data loss prevention (DLP). pairing carrier-grade network intelligence with 24/7
AI-enhanced orchestration enables real-time, adaptive expert-led monitoring, detection, and response. Fully
policy enforcement as attack surfaces shift. managed and co-managed models help agencies
advance zero trust goals and meet evolving federal
requirements across complex, distributed environments.
Secure SD-WAN with Advanced Security
Built for resilience, this software-defined networking
The value of a Managed Security Partner
solution includes built-in unified threat management
controls, including next-generation firewall (NGFW), Security at machine speed requires expert human
intrusion prevention (IPS), URL filtering, and DLP. judgment working alongside AI-assisted automation.
The result is consistent policy enforcement and However, few organizations can staff that effort around
enterprise-grade security across distributed locations the clock without exposing themselves to internal team
and remote users. burnout. Comcast Business offers scalable managed
services backed by 24/7 monitoring and industry expertise
to strengthen performance and security. Comcast
Business connects billions of signals across the network,
endpoint, identity, and cloud to surface coordinated
DDoS Mitigation Services
campaigns. With Comcast Business managed security, you
Available with Ethernet Dedicated Internet service, can lead your business with confidence.
these services provide network-based monitoring and
mitigation that defends against volumetric and flood
attacks, state and TCP exhaustion, and application-
Learn more about how Comcast Business
layer attacks. This year’s data shows why it matters: we
can help protect your business today.
mitigated 57,000 DDoS attacks, with much of the volume
tied to the hyper-volumetric Aisuru-Kimwolf botnet and
Learn more
delivered as pulse-wave bursts and carpet bombing.
65

7.0
Acknowledgements
This report reflects the strength of a security ecosystem. The first-party telemetry
behind our findings is generated by Comcast Business solutions built with leading
technology partners. Their platforms help power the detection, mitigation, and
response capabilities Comcast Business uses to orchestrate the coordinated,
intelligent defense our customers rely on every day.
We are grateful to every partner listed here, each of whom contributed to the findings of this report. We
consulted with their threat intelligence teams during the report’s development, and they shared insights
drawn from vantage points well beyond a single network. That breadth gives this report its wide-angle
view of the threat landscape, and many of their threat research reports are cited in these pages.
The Technology Partners Powering
Comcast Business Security Solutions
66

Comcast Business simplifies enterprise cybersecurity
by delivering managed detection and response
powered by a 24/7 SOC. We combine expert analysts,
AI-driven detection, and continuous threat hunting
to help neutralize risks in real time. We can help
secure your network while reducing the
daily burden on your internal team.
Learn more about how Comcast Business can
help protect your business today.
Learn more
©2026 Comcast 67

<!-- CONVERSION_METADATA: {"source": "https://github.com/jacobdjwilson/awesome-annual-security-reports", "date": "2027-01-02", "model": "gemini-3.8-flash"} -->
