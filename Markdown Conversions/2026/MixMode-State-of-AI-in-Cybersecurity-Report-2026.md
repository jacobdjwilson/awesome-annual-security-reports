# State of AI in Cybersecurity Report 2026

**Ponemon Institute© Research Report**  
**Sponsored by MixMode**

MixMode.ai | 1 (858) 225-2352 | [info@mixmode.ai](mailto:info@mixmode.ai) | © MixMode, Inc.  
**Publication Date:** November 2026

## Table of Contents

- [A note before the research](#a-note-before-the-research)
- [Part 1. Introduction](#part-1-introduction)
- [Part 2. Key findings](#part-2-key-findings)
  - [Trends in AI adoption](#trends-in-ai-adoption)
  - [Critical AI staffing skills and roles](#critical-ai-staffing-skills-and-roles)
- [Part 3. Methodology](#part-3-methodology)
- [Part 4. Caveats to this study](#part-4-caveats-to-this-study)
- [Part 5. Appendix](#part-5-appendix)
  - [Survey Response](#survey-response)
  - [Screening Questions](#screening-questions)
  - [Part 1. AI’s transformation of IT security](#part-1-ais-transformation-of-it-security)

---

## A note before the research

MixMode sponsored this study for a simple reason. We wanted an independent read on whether the industry’s confidence in AI-powered defense is actually earned.

What came back is worth your time.

Every year the attacker gets a little faster and the defender tries to catch up. This year, the gap jumped.

Frontier-level AI in the hands of an adversary is not an incremental upgrade. It is a step function in the capability to invent a novel attack, in the efficacy of that attack, and in the efficiency of deploying it at scale. This is no longer hypothetical. In late 2025, a state-linked group turned a frontier coding model into an autonomous agent and ran a cyber-espionage campaign against roughly thirty companies and government agencies. The AI carried out the large majority of the intrusion work itself: finding the way in, moving through the network, pulling the data out. Months later, one frontier AI maker initially declined to broadly release its newest model, citing its ability to discover and exploit unknown vulnerabilities on its own.

The cost of creating an exploit for an attack no one has seen before has collapsed. And the attacks no one has seen before are exactly the ones that do the most damage, because there is no signature, no rule, and no indicator of compromise waiting to catch them. Their activity sits like a needle in a haystack.

At the same time, the haystack is exploding. This year, for the first time, bots passed humans on the web: roughly 57% of page requests to 43%, according to Cloudflare, more than a year ahead of its CEO’s own forecast. Traffic from AI agents grew nearly 8,000% in a single year, according to HUMAN Security. The volume of data a SOC has to inspect for hostile signals is now growing faster than any human analyst can keep up with, and faster than any language model can examine in full, in real time.

Which brings us to the uncomfortable part of this report.

A majority of defenders in this study rate their AI defenses as effective, yet their own numbers tell a different story. Half of the organizations using LLMs to hunt novel attacks call it effective, but nearly three in four say it has already missed attacks. Others trust correlation rules to catch attacks that, by definition, have no rule. And many grade their AI on how fast it detects.

Sit with that last one. You can only measure time-to-detect on an attack you eventually detected. The ones that never surface can’t lengthen the average. They hide in the blind spot, uncounted. The metric so many teams count on is the one metric structurally incapable of counting what it missed.

So how would you know if an attack was missed?

You wouldn’t.

Seventy-three percent of the organizations here were targeted by an AI attack in the last twelve months. The breaches anyone does catch still take the better part of a year to find and contain. A breach found eight months later was not detected. It was missed, then discovered. Confidence and these numbers do not reconcile. As you read, our one ask is the one this data makes for us: demand evidence, not claims.

LLMs, analysts, and agents still matter. They all have a role, but downstream of detection, not in place of it. The data is too large to read. It has to be understood at its own scale, directly on the raw telemetry, by self-supervised AI rather than an LLM. That is how the real signal surfaces, so people and agents can act on it fast.

Find what others miss, at machine speed, so you can contain and remediate faster.

Read on.

**The MixMode Team**

---

## Part 1. Introduction

**The 2026 Study on the State of AI in Cybersecurity**

AI-driven attacks are becoming more frequent and severe. Seventy-three percent of organizations represented in this research have experienced at least one AI attack in the past 12 months. In the 2025 report sponsored by MixMode, 51 percent reported at least one AI attack. According to the research, organizations are measuring the effectiveness of their AI on threat detection and believe AI improves their security posture because of the efficiencies it delivers.

Unknown and novel threat detection is a key measure of AI effectiveness. According to Figure 1, 61 percent of respondents say their organizations track AI’s ability to detect previously unknown threats and improvement of overall threat detection capabilities.

Other measures of effectiveness are the prevention of security incidents and critical vulnerabilities (57 percent of respondents), improved threat detection and incident response times (53 percent of respondents) and lower cybersecurity operating costs and total cost of ownership (52 percent of respondents). Despite staffing issues, only 39 percent of respondents measure AI’s effectiveness based on the reduction in analyst workload and staff burnout. As shown in this research, 55 percent of respondents say they have difficulty in recruiting personnel experienced in AI-based technologies.

### Figure 1. How do you evaluate the effectiveness of your organization’s AI?

_Five choices permitted_

![Horizontal bar chart showing how organizations evaluate the effectiveness of their AI across eleven criteria, ranging from 61% for detection of previously unknown threats to 7% for other.](figure-1)

| Evaluation Criterion | Percentage |
| --- | --- |
| Detection of previously unknown threats and improvement of overall threat detection capabilities | 61% |
| Prevention of security incidents and critical vulnerabilities | 57% |
| Improvement of threat detection and incident response times | 53% |
| Lower cybersecurity operating costs and total cost of ownership | 52% |
| Assistance in meeting security and regulatory compliance requirements | 51% |
| Effective integration with existing cybersecurity tools and workflows | 48% |
| Reduction of false positives and unnecessary security alerts | 45% |
| Improvement in staff productivity, efficiency and quality of work | 44% |
| Delivery of measurable business value relative to deployment costs | 43% |
| Reduction in analyst workload and staff burnout | 39% |
| Other | 7% |

The purpose of this research is to understand how organizations are leveraging artificial intelligence to enhance their security posture and effectively detect and respond to cyberattacks.

**Important takeaways from the research:**

- **LLMs are not closing the gap.** Seventy-four percent of organizations have adopted LLMs. Of these, 54 percent are using LLMs to analyze raw telemetry for attacks without a known signature or IOC. However, 73 percent of those respondents say an LLM has failed to identify a novel attack either frequently or occasionally. Forty-seven percent of these respondents use LLMs to analyze alerts from other detection tools. Only 50 percent say it is very effective (22 percent) or effective (28 percent).
- **AI is transforming IT security by enabling more proactive security operations and threat hunting.** Sixty-four percent of respondents say AI strengthens their security posture by enabling more proactive security operations and threat hunting. Of the 60 percent of respondents whose organizations use human threat hunting to detect attacks with no known signature, rule or indicator of compromise, 64 percent say its use is effective or very effective. Other AI benefits are greater SOC efficiency and productivity (60 percent of respondents) and automation of routine security operations (54 percent of respondents).
- **Preemptive AI is adopted to stop AI-driven cybercrimes.** Thirty-eight percent of respondents adopted AI-based preemptive security tools. Of these respondents, 63 percent say their organizations have adopted and invested in these technologies to stop AI-driven cybercrimes. Fifty-five percent of respondents believe that without preemptive AI, attackers will become more successful at operating at unprecedented speed and scale while evading traditional rule-based detection.
- **Enterprise gaps in AI-based controls impact the effectiveness of AI-based security technologies.** Organizations struggle to apply AI-based controls across the entire enterprise, according to 51 percent of respondents. Other barriers to effectiveness are the lack of needed AI tools/technology (46 percent of respondents) and the inability to create a unified view of AI users across the enterprise (43 percent of respondents).
- **Forty-four percent of respondents say their organizations use AI in the SOC and about half (54 percent) of these respondents rate the effectiveness of AI in the SOC as very or highly effective.** The primary uses for AI in the SOC are to build and orchestrate security automation workflows with little or no code (43 percent of respondents), AI agents that investigate alerts and perform autonomous containment actions (42 percent of respondents) and simplify complex security cases to improve analyst efficiency and collaboration (40 percent of respondents).
- **AI’s biggest benefit in the SOC is increased efficiency of IT security practices.** Sixty-seven percent of respondents say an AI-powered SOC resolves alerts faster. Other benefits are freeing up analyst bandwidth to focus on urgent incidents and strategic projects (52 percent of respondents) and improving the ability to triage, investigate and remediate the majority of Tier-1 and Tier-2 alerts (50 percent of respondents).
- **Organizations want vendors’ assurance and understanding about AI’s effectiveness and security in the SOC.** The most important feature is SOC 2 with AI scope, which expands a standard SOC cybersecurity evaluation to formally include AI models, training data and automated workflows. This is followed by automated workflow agents and by predictive analytics and transparent explainable AI models.
- **Reducing AI sprawl through consolidation is a goal.** Only 41 percent of respondents rate their ability to control AI sprawl as effective or very effective, while reducing AI sprawl and achieving consolidation is the top AI/ML investment goal reported by 47 percent of respondents.
- **When AI security staff can’t keep up with their organizations’ deployment of AI, the negative consequences of AI sprawl can occur.** Respondents were asked about the problems and/or consequences of AI sprawl and 41 percent stated they had to abandon AI tools due to a lack of integration and value. Thirty-eight percent of respondents indicated the inability to centralize controls and have oversight of AI tools in use was a consequence of AI sprawl.
- **Allocation of the IT security budget.** The average annual IT security budget for 2026 is $41 million and an average of 39.5 percent of the budget is allocated to AI/ML investments. In 2025, the average IT security budget was $37 million.
- **Staffing issues can prevent AI’s effectiveness.** Fifty-nine percent of respondents say it requires too much staff to implement and maintain AI-based technologies, 55 percent of respondents say they can’t recruit personnel experienced in AI-based technologies, 42 percent of respondents say IT and IT security functions are not aligned on the organization’s AI strategy and 40 percent of respondents say there is not enough time to integrate AI-based technologies into security workflows.
- **AI skills most valuable for security personnel and contractors are understanding and using AI/ML.** However, only an average of 36 percent of dedicated security personnel and contractors have formal AI/ML security training. Sixty-five percent of respondents say the number one skill is detection engineering involving the use of AI/ML to design, test and maintain rules that catch malicious activities across the network. Fifty-eight percent of respondents say it is the ability to ensure AI systems operate within ethical, legal and privacy regulations and 56 percent of respondents say it is to understand how AI and ML models work to better identify vulnerabilities.

---

## Part 2. Key findings

Ponemon Institute surveyed 598 IT and IT security practitioners in the U.S. who are familiar with their organizations’ use of AI for cybersecurity and have some level of responsibility for evaluating and/or selecting AI-based cybersecurity tools and vendors.

This section takes a deeper look at the findings. The complete research results are presented in the Appendix of this report. The following are the topics covered in this research. Whenever possible, the findings from the 2025 study are compared to the research in this year’s report.

- How AI is transforming IT security practices
- Trends in AI adoption, including AI in the SOC
- Critical AI staffing skills and roles

AI improves security posture by delivering greater efficiencies. According to Figure 2, 64 percent of respondents say AI strengthens their security posture by enabling more proactive security operations and threat hunting. Other AI benefits are greater SOC efficiency and productivity (60 percent of respondents) and automation of routine security operations (54 percent of respondents).

### Figure 2. How does AI improve your organization’s security posture?

_Five choices permitted_

![Horizontal bar chart showing how AI improves organizations' security posture across eleven options, led by enabling more proactive security operations and threat hunting at 64%.](figure-2)

| Improvement | Percentage |
| --- | --- |
| Enables more proactive security operations and threat hunting | 64% |
| Improves overall SOC efficiency and productivity | 60% |
| Automates routine security operations | 54% |
| Reduces security architecture complexity | 49% |
| Provides deeper visibility into threats, users, devices and network activity | 49% |
| Improves threat prioritization and analyst decision-making | 49% |
| Enables stronger AI governance and security oversight | 46% |
| Accelerates threat detection and incident response | 46% |
| Detects novel and previously unknown threats | 39% |
| Reduces false positives and false negatives | 37% |
| Other | 7% |

AI cyberattacks most often involve AI-enabled phishing and social engineering and zero-day and no signature attacks. Seventy-three percent of respondents report their organizations experienced at least one AI attack in the past 12 months. In 2025, 51 percent of respondents reported at least one AI attack.

According to Figure 3, the types of attacks most often reported are AI-enabled phishing & social engineering (39 percent of respondents), zero-day and no signature attacks (35 percent of respondents) and deepfake financial fraud/CEO scam (30 percent of respondents).

### Figure 3. What best describes the type of AI attacks experienced by your organization?

_More than one response permitted_

![Horizontal bar chart showing types of AI attacks experienced by organizations, led by AI-enabled phishing and social engineering at 39% and zero-day and no signature attacks at 35%.](figure-3)

| Attack Type | Percentage |
| --- | --- |
| AI-enabled phishing & social engineering | 39% |
| Zero-day and no signature attacks | 35% |
| Deepfake financial fraud/CEO scam | 30% |
| AI-driven ransomware | 25% |
| Automated reconnaissance | 24% |
| Data poisoning | 23% |
| Malicious GPTs | 21% |
| AI-assisted espionage | 19% |
| Prompt injection attacks | 18% |
| Adversarial AI/ML | 16% |
| Other | 2% |

In AI, LLM stands for large language model and is a specialized type of artificial intelligence trained on vast amounts of data to understand, summarize, translate and generate human-like text. This is accomplished with the use of complex mathematical algorithms that analyze the context of a sentence and predict the most logical next word.

_The following findings are based on the 74 percent of respondents who report they have or plan to integrate LLMs._

Seventy-four percent of organizations in this study plan to or have integrated generative AI LLMs into their cybersecurity operations (27 percent of respondents), integrated enterprise LLM deployments (25 percent of respondents) or integrated custom internal LLM apps (22 percent of respondents).

LLMs’ effectiveness can be limited. Fifty-four percent of these respondents say LLMs are used to analyze raw telemetry to detect attacks with no known signature, rule or indicator of compromise. Fifty-one percent of respondents say it is very effective or effective.

However, as shown in Figure 4, 73 percent of these respondents say an LLM analysis of raw telemetry failed to identify a novel attack that had no known signature or indicator of compromise, frequently (28 percent) or occasionally (45 percent). Forty-seven percent of these respondents use LLMs to analyze alerts from other detection tools. Only 50 percent say it is very effective (22 percent) or effective (28 percent).

### Figure 4. Has an LLM analysis of raw telemetry failed to identify a novel attack that had no known signature or indicator of compromise?

![Vertical column chart showing how often an LLM analysis of raw telemetry failed to identify a novel attack: Frequently (28%), Occasionally (45%), Never (23%), and Unsure (4%).](figure-4)

| Response | Percentage |
| --- | --- |
| Frequently | 28% |
| Occasionally | 45% |
| Never | 23% |
| Unsure | 4% |

As shown in Figure 5, the types of data most often sent to LLMs are incident reports and case notes (42 percent of respondents), configuration files (40 percent of respondents), source code or detection rules (38 percent of respondents) and threat intelligence reports (36 percent of respondents).

### Figure 5. What types of data are sent to LLMs as part of your security workflows?

_More than one response permitted_

![Horizontal bar chart showing types of data sent to LLMs as part of security workflows, led by incident reports and case notes at 42% and configuration files at 40%.](figure-5)

| Data Type | Percentage |
| --- | --- |
| Incident reports and case notes | 42% |
| Configuration files | 40% |
| Source code or detection rules | 38% |
| Threat intelligence reports | 36% |
| Raw logs (Zeek, CloudTrail, firewall, endpoint, etc.) | 30% |
| Alerts and findings from SIEM/NDR/EDR/XDR | 28% |
| Customer or business data encountered during investigation | 27% |
| Network packet captures or pcap summaries | 27% |
| Identity and access data (user/role information) | 26% |
| Other | 3% |

The LLM destinations that most often receive the data are consumer/personal-tier external LLMs (ChatGPT Free/Plus, Claude.ai, etc.) (41 percent of respondents) and enterprise tier external LLMs (ChatGPT Enterprise, Claude for Work, etc.) (37 percent of respondents), according to Figure 6.

### Figure 6. What LLM destinations receive these data types?

_More than one response permitted_

![Horizontal bar chart showing LLM destinations receiving security workflow data, led by consumer/personal-tier external LLMs at 41% and enterprise tier external LLMs at 37%.](figure-6)

| LLM Destination | Percentage |
| --- | --- |
| Consumer/personal-tier external LLMs (ChatGPT Free/Plus, Claude.ai, etc.) | 41% |
| Enterprise tier external LLMs (ChatGPT Enterprise, Claude for Work, etc.) | 37% |
| LLMs embedded in security tools (with vendor handling routing) | 36% |
| Cloud-hosted LLMs via vendor API (Azure OpenAI, AWS Bedrock, Google Vertex) | 29% |
| Self-hosted or on-prem open-weight models | 27% |
| Unsure | 5% |

The average monthly cost of LLMs (e.g., ChatGPT or Claude) is $45,975. Fifty-five percent of organizations expect to increase the amount spent to use LLMs. As shown in Figure 7, 23 percent say the cost will increase more than 25 percent primarily due to expanding use cases, 15 percent say it will increase more than 25 percent primarily due to upgrading to more AI models with higher costs and 17 percent say it will increase less than 25 percent. Fifteen percent of respondents indicated their spending is sufficient and have no plans to change their spending on LLM-related security.

### Figure 7. In the next 12 months, how will your organization’s LLM-related security spend change and what is the primary driver?

_One choice permitted_

![Horizontal bar chart showing expected changes in LLM-related security spend over the next 12 months and their primary drivers, led by spending increasing more than 25 percent due to expanding use cases at 23%.](figure-7)

| Spend Change and Primary Driver | Percentage |
| --- | --- |
| Spending will increase more than 25 percent primarily due to expanding use cases | 23% |
| Spending will increase less than 25 percent because current spend is more than sufficient | 17% |
| No change because spend is sufficient | 15% |
| Spending will increase more than 25 percent primarily due to upgrading to more AI models with higher costs | 15% |
| No change due to budget or governance limitations | 13% |
| Decrease due to reducing AI initiatives | 9% |
| Decrease because of price reductions or adopting cheaper/open-weight models | 8% |

According to Figure 8, increases in LLM spending in the next 12 months will be funded by adding to the existing IT security budget (23 percent of respondents), allocating additional funds from security staffing/headcount (23 percent of respondents), allocating additional funds from existing security tools such as SIEM and EDR (19 percent of respondents) and allocating funds from the non-security IT budget (17 percent of respondents). Fifteen percent of respondents say no additional funds will be needed.

### Figure 8. If LLM-related spending increases in the next 12 months, how will it be funded?

_One choice permitted_

![Horizontal bar chart showing funding sources for LLM-related spending increases in the next 12 months, tied at 23% for security staffing/headcount reallocation and adding to the existing IT security budget.](figure-8)

| Funding Source | Percentage |
| --- | --- |
| Allocate additional funds from security staffing/headcount | 23% |
| Added to existing IT security budget | 23% |
| Allocate additional funds from existing security tools such as SIEM and EDR | 19% |
| Allocate additional funds from non-security IT budget | 17% |
| Do not expect to need additional funds | 15% |
| Unsure | 3% |

Enterprise gaps in AI-based controls affect the effectiveness of AI-based technologies. As shown in Figure 9, organizations struggle to apply AI-based controls across the entire enterprise, according to 51 percent of respondents. Other barriers to effectiveness are the lack of needed AI tools/technology (46 percent of respondents) and the inability to create a unified view of AI users across the enterprise (43 percent of respondents).

### Figure 9. What are the barriers to the effectiveness of AI-based security technologies used by your organization?

_Three choices permitted_

![Horizontal bar chart showing barriers to the effectiveness of AI-based security technologies, led by inability to apply AI-based controls across the entire enterprise at 51%.](figure-9)

| Barrier | Percentage |
| --- | --- |
| We can’t apply AI-based controls that span across the entire enterprise | 51% |
| AI tools/technology we need are not available | 46% |
| We can’t create a unified view of AI users across the enterprise | 43% |
| There are errors and inaccuracies in AI decision rules | 37% |
| There are interoperability issues among AI technologies | 36% |
| There are errors and inaccuracies in data inputs ingested by AI technology (engine) | 31% |
| There is a lack of mature and/or stable AI technologies | 28% |
| There is a heavy reliance on legacy IT environments | 28% |

### Trends in AI adoption

Respondents were asked if they use human threat hunting and the following cybersecurity tools. They were also asked to rate their effectiveness.

- **Network detection and response (NDR)** is a cybersecurity tool that continuously monitors network traffic using behavioral analytics, machine learning and AI to spot and stop attacks in real time.
- **Endpoint detection and response (EDR)** is a cybersecurity tool that continuously monitors computers, phones and servers to detect, investigate and stop threats.
- **Human threat hunting** is a proactive, analyst-driven cybersecurity discipline where human specialists manually search through networks, endpoints, and security telemetry to uncover advanced persistent threats (APTs) and hidden attackers who have bypassed automated security solutions.
- **SIEM correlation rules** are the programmed logic that ties separate security events together to spot hidden threats.
- **User and entity behavior analytics (UEBA)** are cybersecurity solutions that use machine learning and statistical modeling to establish normal behavior baselines for users and non-user entities (like servers, devices, and applications) to detect anomalous, potentially malicious activity.

There is a gap between the adoption of cyber technologies and respondents’ perception about their effectiveness in detecting attacks. Figure 10 presents organizations’ use of cybersecurity tools and their effectiveness in detecting attacks on a scale from not effective to very effective. Figure 10 shows the effective or very effective responses.

As shown, NDR platforms with behavioral or ML-based detection to detect attacks are most often used (61 percent of respondents), but only a little more than half (53 percent) of respondents rate them as very effective or effective.

In contrast, only 25 percent of respondents say their organizations have adopted UEBA platforms, but 54 percent of respondents say they are very effective or effective. Another significant gap is between the adoption of SIEM correlation rules (52 percent of respondents) and their effectiveness (58 percent of respondents).

With the adoption of human threat hunting (60 percent adoption and 64 percent effectiveness) and EDR platforms (58 percent adoption and 56 percent effectiveness), adoption and effectiveness are more closely aligned.

#### Figure 10. The use and effectiveness of human threat hunting and cyber technologies

_Yes and Very effective and Effective responses presented_

![Grouped horizontal bar chart comparing adoption (Yes) and perceived effectiveness (Very effective & Effective) across five cybersecurity tools and practices.](figure-10)

| Tool / Practice | Yes (Adoption) | Very effective & Effective |
| --- | --- | --- |
| NDR platforms | 61% | 53% |
| Human threat hunting | 60% | 64% |
| EDR platforms | 58% | 56% |
| SIEM correlation rules | 52% | 58% |
| UEBA platforms | 25% | 54% |

AI-powered cybersecurity tools or solutions incorporate AI to perform tasks or make decisions typically requiring human intelligence. By leveraging advanced algorithms and machine learning techniques, AI-powered systems analyze vast amounts of data, identify patterns and adapt their behavior to improve performance over time. Fifty-two percent of respondents say their organizations have adopted AI-powered cybersecurity tools or solutions. Of these organizations, only 28 percent of respondents say they are fully deployed. According to Figure 11, the most popular solutions are SOAR/hyperautomation (57 percent of respondents) and AI-native SOC platforms (56 percent of respondents).

SOAR/hyperautomation combines traditional security orchestration, automation and response (SOAR) capabilities with advanced technologies like AI, machine learning (ML) and low-code/no-code workflows to move security operations from rigid static playbooks toward autonomous end-to-end incident handling.

Forty-eight percent of respondents plan to or have deployed application security posture management (ASPM), which is a cybersecurity approach that continuously evaluates, manages and improves the security of software applications across their entire lifecycle—from code development through deployment and production.

Forty-six percent of respondents say they plan to or have deployed AI security posture management (AI-SPM), which is a cybersecurity framework designed to discover, monitor and secure AI/ML systems across cloud and on-premises environments. AI-SPM addresses the unique, emerging risks tied directly to AI pipelines and models.

#### Figure 11. What AI-powered cybersecurity tools or solutions does your organization use or plan to use?

_(From the 52 percent of respondents that indicated their organization adopted AI-powered cybersecurity tools or solutions.)_  
_More than one response permitted_

![Horizontal bar chart showing AI-powered cybersecurity tools or solutions used or planned among adopters, led by SOAR/hyperautomation at 57% and AI-native SOC platforms at 56%.](figure-11)

| Tool / Solution | Percentage |
| --- | --- |
| SOAR/hyperautomation | 57% |
| AI-native SOC platforms | 56% |
| Application security posture management | 48% |
| AI-security posture management | 46% |
| Identity threat detection and response | 38% |
| Other | 3% |

The top two uses for AI in the SOC are to build and orchestrate security automation workflows with little or no code and AI agents to investigate alerts and perform autonomous containment actions. Forty-four percent of respondents say their organizations use AI in the SOC and 54 percent of respondents rate the effectiveness of AI in the SOC as very or highly effective (7+ on a scale from 1 = not effective to 10 = highly effective).

As shown in Figure 12, 43 percent of respondents say they build and orchestrate security automation workflows with little or no code and 42 percent of respondents say they use AI agents that investigate alerts and perform autonomous containment actions. Forty percent of respondents say AI can simplify complex security cases to improve analyst efficiency and collaboration.

#### Figure 12. How does your organization use AI in the SOC?

_More than one response permitted_

![Horizontal bar chart showing uses of AI in the SOC, led by building and orchestrating security automation workflows with little or no code at 43% and AI agents investigating alerts and performing autonomous containment at 42%.](figure-12)

| SOC Use Case | Percentage |
| --- | --- |
| Build and orchestrate security automation workflows with little or no code | 43% |
| AI agents that investigate alerts and perform autonomous containment actions | 42% |
| Simplify complex security cases to improve analyst efficiency and collaboration | 40% |
| Correlate data across the security stack to provide a unified view of the security environment | 35% |
| Prioritize, assign, track and manage security incidents | 35% |
| Natural language querying of security telemetry | 35% |
| AI-generated incident summaries and automated documentation | 29% |
| Generate executive and board-level security reports | 28% |
| AI-generated detection rules and threat hunting | 27% |
| Other | 2% |

AI’s biggest benefit in the SOC is increased efficiency of IT security practices. As shown in Figure 13, 67 percent of respondents say an AI-powered SOC resolves alerts faster, a significant increase from 57 percent in 2025. Other benefits are freeing up analyst bandwidth to focus on urgent incidents and strategic projects (52 percent of respondents vs. 55 percent in 2025) and improving the ability to triage, investigate and remediate the majority of Tier-1 and Tier-2 alerts (50 percent of respondents).

#### Figure 13. What are the primary benefits of an AI-powered SOC?

_Three choices permitted_

![Grouped horizontal bar chart comparing primary benefits of an AI-powered SOC between FY2025 and FY2026 across six benefit categories.](figure-13)

| Primary Benefit | FY2025 | FY2026 |
| --- | --- | --- |
| Speeds up the time to resolve more alerts faster | 57% | 67% |
| Frees up analyst bandwidth to focus on urgent incidents and strategic projects | 55% | 52% |
| Improves the ability to triage, investigate and remediate the majority of Tier-1 and Tier-2 alerts | 47% | 50% |
| Applies real-time intelligence to identify patterns and detect emerging threats | 50% | 49% |
| Reduces the number of irrelevant alerts | 45% | 42% |
| Reduces analyst burnout | 46% | 40% |

Organizations want vendors to provide assurance and understanding about AI solutions in the SOC. Figure 14 lists the most important AI SOC features provided by vendors. Number one is SOC 2 with AI scope (42 percent of respondents). A SOC 2 with AI scope expands a standard SOC cybersecurity evaluation to formally include AI models, training data and automated workflows.

This is followed by automated workflow agents (38 percent of respondents), predictive analytics and transparent explainable AI models (37 percent of respondents) and AI/ML model cards (37 percent of respondents).

#### Figure 14. What are the most important AI SOC features provided by vendors?

_More than one response permitted_

![Horizontal bar chart showing the most important AI SOC features provided by vendors, led by SOC 2 with AI scope at 42% and automated workflow agents at 38%.](figure-14)

| Feature | Percentage |
| --- | --- |
| SOC 2 with AI scope | 42% |
| Automated workflow agents | 38% |
| Predictive analytics and transparent explainable AI models | 37% |
| AI/ML model cards | 37% |
| Red-teaming evidence | 31% |
| Training programs | 28% |
| Third-party AI audits | 28% |
| Data residency | 26% |
| AI vulnerability disclosure programs | 26% |
| AI data sheets | 21% |
| High-level APIs and custom webhooks for integration with existing systems (ERP, CRM) | 20% |
| Service Level Agreements or availability, performance metrics for accuracy and ROI calculators | 19% |
| On premise/private deployment | 17% |

Fewer organizations are adopting preemptive security tools. In 2025, 43 percent of organizations were using preemptive security tools. In this year’s report, only 38 percent of respondents say their organizations adopted AI-based preemptive security tools.

Of the 38 percent of respondents using preemptive security tools, 57 percent are using AI analytics in preemptive security tools to identify patterns that signal impending threats and 56 percent of respondents say they use these tools to collect vast amounts of online metadata from various sources as an input to predictive analytics, as shown in Figure 15.

Sixty-three percent of these organizations strongly agree or agree that their organizations are investing in preemptive AI to stop AI-driven cybercrimes. Fifty-five percent of respondents say without preemptive AI solutions, cybercriminals will become more successful at directing targeted attacks at an unprecedented speed and scale while going undetected by traditional, rule-based detection.

#### Figure 15. How does your organization use preemptive security?

_More than one response permitted_

![Grouped horizontal bar chart comparing how organizations use preemptive security in FY2025 versus FY2026 across five use cases.](figure-15)

| Preemptive Security Use Case | FY2025 | FY2026 |
| --- | --- | --- |
| AI analytics to identify patterns that signal impending threats | 60% | 57% |
| Data collection for harnessing vast amounts of online metadata from various sources as an input to predictive analytics | 52% | 56% |
| Predictive threat intelligence to predict adversaries’ next move | 49% | 41% |
| Risk assessment to identify emerging threats and potential impact | 57% | 38% |
| Simulation and modeling that replicates real-world cyber attacks | 38% | 32% |

AI sprawl refers to the uncontrolled proliferation of, and reliance on, disparate AI tools, models and agents across an organization without centralized governance, security oversight, or integration. As adoption outpaces management, this leads to fragmented workflows, high security risks and significant “work sprawl” where employees waste time switching between too many, often redundant AI applications.

AI convergence is aimed at reversing AI sprawl by integrating fragmented AI tools into a unified platform, connecting workflows, data and communication.

When AI security staff can’t keep up with their organizations’ deployment of AI technologies, the negative consequences of AI sprawl can occur. Only 41 percent of respondents rate the ability to control AI sprawl as effective or very effective.

When asked about the problems and/or consequences of AI sprawl, 41 percent of respondents say a consequence was having to abandon AI tools due to lack of integration and value and 38 percent of respondents say a problem was the inability to centralize controls and oversight of AI tools in use as shown in Figure 16.

#### Figure 16. What problems and consequences of AI sprawl are the biggest barriers to AI’s effectiveness?

_Two responses permitted_

![Horizontal bar chart showing problems and consequences of AI sprawl that create barriers to AI effectiveness, led by abandonment of AI tools due to lack of integration and value at 41%.](figure-16)

| Problem / Consequence | Percentage |
| --- | --- |
| Abandonment of AI tools due to lack of integration and value | 41% |
| Inability to centralize control and oversight of AI tools in use | 38% |
| Unchecked adoption causes “shadow AI” | 33% |
| The perception that the effort of using AI outweighs benefits | 32% |
| Higher costs due to redundant AI tools | 28% |
| Loss of productivity due to wasted time switching between multiple tools | 28% |

Organizations’ AI investments focus on reducing AI sprawl. Forty-seven percent of respondents say their organizations are adopting an AI convergence strategy to reduce AI sprawl. Of these respondents, 63 percent of respondents say they have established centralized governance to monitor real-time resource consumption and ROI and 55 percent of respondents say they assign clear ownership for every agent to ensure it serves a business purpose.

As shown in Figure 17, two main investment goals are to reduce AI sprawl and achieve consolidation (47 percent of respondents) and accelerate innovation and AI transformation (46 percent of respondents).

#### Figure 17. Over the next year, what are the two main investment goals in AI/ML?

_Two choices permitted_

![Horizontal bar chart showing the two main AI/ML investment goals over the next year, led by reducing AI sprawl and achieving consolidation at 47% and accelerating innovation and AI transformation at 46%.](figure-17)

| Investment Goal | Percentage |
| --- | --- |
| Reduce AI sprawl and achieve consolidation | 47% |
| Accelerate innovation & AI transformation | 46% |
| Reskill IT security staff | 43% |
| Reduce headcount | 32% |
| Increase automation | 28% |
| Other | 4% |

### Critical AI staffing skills and roles

Staffing issues can affect AI’s effectiveness. According to Figure 18, 59 percent of respondents say it requires too much staff to implement and maintain AI-based technologies, 55 percent of respondents say they can’t recruit personnel experienced in AI-based technologies, 42 percent of respondents say IT and IT security functions are not aligned on the organization’s AI strategy and 40 percent of respondents say there is not enough time to integrate AI-based technologies into security workflows.

#### Figure 18. The top three organizational or governance challenges to successfully deploying AI-based security technologies within our organization.

_Three choices permitted_

![Horizontal bar chart showing organizational or governance challenges to deploying AI-based security technologies, led by requiring too much staff to implement and maintain them at 59%.](figure-18)

| Challenge | Percentage |
| --- | --- |
| It requires too much staff to implement and maintain AI-based technologies | 59% |
| We can’t recruit personnel experienced in AI-based technologies | 55% |
| IT and IT security functions are not aligned on the organization’s AI strategy | 42% |
| There is not enough time to integrate AI-based technologies into security workflows | 40% |
| We don’t have the internal expertise to validate vendors’ claims | 39% |
| There is insufficient supervision and oversight of AI learning and decision-making | 33% |
| There is insufficient budget for AI-based technologies | 30% |
| Other | 2% |

The AI response actions that do not always require human review are shown in Figure 19. These are response actions that have low severity (isolate host, disable account, block IP) (54 percent of respondents), response actions with all degrees of severity from low to high (46 percent of respondents) and alert triage and prioritization (45 percent of respondents).

#### Figure 19. Which AI response actions do not always require human review?

_More than one response permitted_

![Horizontal bar chart showing AI response actions that do not always require human review, led by low-severity response actions at 54% and response actions with all degrees of severity at 46%.](figure-19)

| Response Action | Percentage |
| --- | --- |
| Response actions that have low severity (isolate host, disable account, block IP) | 54% |
| Response actions with all degrees of severity from low to high | 46% |
| Alert triage and prioritization | 45% |
| Enrichment and contextualization | 41% |
| Remediation actions (revoke tokens, kill processes, restore files) | 39% |
| Full investigation and response for defined alerts about anomalies, security threats or critical events | 38% |

AI skills most valuable for security personnel and contractors are understanding and using AI/ML. However, only an average of 36 percent of dedicated security personnel and contractors have formal AI/ML security training.

As shown in Figure 20, 65 percent of respondents say the number one skill is detection engineering involving the use of AI/ML to design, test and maintain rules that catch malicious activities across the network.

Fifty-eight percent of respondents say it is the ability to ensure AI systems operate within ethical, legal and privacy regulations and 56 percent of respondents say it is to understand how AI and ML models work to better identify vulnerabilities.

#### Figure 20. What are the five most important AI skills security personnel and contractors should have?

_Five responses permitted_

![Horizontal bar chart showing the five most important AI skills for security personnel and contractors, led by detection engineering at 65%.](figure-20)

| AI Skill | Percentage |
| --- | --- |
| Detection engineering (the use of ML/AI to design, test and maintain rules that catch malicious activities across the network) | 65% |
| Ensure AI systems operate within ethical, legal and privacy regulations | 58% |
| Understand how AI and ML models work to better identify vulnerabilities | 56% |
| How to defend against adversarial inputs, data poisoning and model evasion attacks | 53% |
| Use AI to analyze behavioral patterns, identify anomalies in network traffic and automate log analysis | 51% |
| Author such rules for fairness, transparency, accountability, privacy and security solutions with AI assistance | 48% |
| Communicate how AI tools like ChatGPT potentially work in their organizations | 45% |
| Manage non-human identities (agents/bots) and enforce least privilege to prevent AI agents from having excessive access | 44% |
| Secure AI systems that operate within cloud environments such as AWS, Azure and Google Cloud | 41% |
| Understand prompt injection and secure RAG (retrieval-augmented generation) applications to prevent data leaks | 39% |

AI security personnel’s familiarity with supervised machine learning and deep learning and neural networks has increased significantly since 2025. Respondents were asked their security personnel’s familiarity with AI technologies on a scale from very familiar to not familiar. As shown in Figure 21, familiarity with supervised machine learning increased significantly from 56 percent in 2025 to 65 percent of respondents in 2026. Familiarity with deep learning and neural networks increased from only 38 percent of respondents in 2025 to 55 percent in this year’s research.

#### Figure 21. Familiarity with machine learning, deep learning and natural language processing

_Very familiar and Familiar responses combined_

![Grouped horizontal bar chart comparing AI security personnel familiarity with machine learning, deep learning, and natural language processing in FY2025 versus FY2026.](figure-21)

| AI Technology | FY2025 | FY2026 |
| --- | --- | --- |
| Familiarity with supervised machine learning (trained on select data sets) | 56% | 65% |
| Familiarity with unsupervised machine learning (trained on unlabeled data) | 60% | 59% |
| Familiarity with self-supervised machine learning (learns and adapts on its own) | 49% | 55% |
| Familiarity with deep learning and neural networks | 38% | 55% |
| Familiarity with natural language processing | 41% | 49% |

---

## Part 3. Methodology

In total, 16,445 IT and IT security practitioners in the U.S. who are familiar with their organizations’ use of AI for cybersecurity and have some level of responsibility for evaluating and/or selecting AI-based cybersecurity tools and vendors were invited to participate in this survey. Table 1 shows 681 total returns. Reliability checks required the removal of 83 surveys. Our final sample consisted of 598 surveys or a 3.6 percent response rate.

### Table 1. Sample response

| Metric | Freq | Pct% |
| --- | --- | --- |
| Sampling frame | 16,445 | 100.0% |
| Total returns | 681 | 4.1% |
| Rejected or screened surveys | 83 | 0.5% |
| Final sample | 598 | 3.6% |

Pie chart 1 reports the respondent’s organizational level within participating organizations. By design, more than half (63 percent) of respondents are at or above the supervisory level.

### Pie chart 1. Current position within the organization

![Pie chart displaying respondents' current positions within their organizations across eight categories (Executive/VP, Director, Manager, Supervisor, Staff/technician, Administrative, Consultant, Other), with slice values of 7%, 8%, 10%, 19%, 7%, 13%, 25%, and 11% (more than half, 63%, are at or above the supervisory level).](pie-chart-1)

- **Categories:** Executive/VP, Director, Manager, Supervisor, Staff/technician, Administrative, Consultant, Other
- **Reported slice values:** 7%, 8%, 10%, 19%, 7%, 13%, 25%, 11%

Pie chart 2 identifies the department or team the respondents are located in. Twenty-seven percent of respondents are in IT Security/InfoSec. This is followed by IT Operations (19 percent of respondents), Infrastructure (13 percent of respondents), DevOps/DevSecOps (10 percent of respondents), Networking (9 percent of respondents) and Engineering (8 percent of respondents).

### Pie chart 2. What best describes your department or team?

![Pie chart displaying respondents' departments or teams across eight categories: IT Security/InfoSec (27%), IT Operations (19%), Infrastructure (13%), DevOps/DevSecOps (10%), Networking (9%), Engineering (8%), Risk & Compliance, and Other (remaining slices 8% and 6%).](pie-chart-2)

- IT Security/InfoSec: 27%
- IT Operations: 19%
- Infrastructure: 13%
- DevOps/DevSecOps: 10%
- Networking: 9%
- Engineering: 8%
- Risk & Compliance / Other (remaining slices): 8%, 6%

As shown in Pie chart 3, 55 percent of respondents are from organizations with a headcount of more than 5,000 employees.

### Pie chart 3. Full-time headcount

![Pie chart displaying organizations' full-time employee headcount across six tiers, with 55% from organizations of more than 5,000 employees (10%, 13%, 16%, 16%, 21%, 24%).](pie-chart-3)

- **Categories:** More than 75,000; 25,001 to 75,000; 10,001 to 25,000; 5,001 to 10,000; 1,000 to 5,000; Less than 1,000
- **Reported slice values:** 10%, 13%, 16%, 16%, 21%, 24% (with 55% having more than 5,000 employees)

Pie chart 4 reports the industry classification of respondents’ organizations. This chart identifies financial services (18 percent) as the largest industry focus, which includes banking, investment management, insurance, brokerage, payments and credit cards. This is followed by industrial and manufacturing (11 percent of respondents), technology and software (11 percent of respondents), services (10 percent of respondents), healthcare and pharmaceuticals (9 percent of respondents), energy and utilities (8 percent of respondents) and retail (7 percent of respondents).

### Pie chart 4. Primary industry classification

![Pie chart displaying the primary industry classification of respondents' organizations across thirteen categories, led by Financial services (18%), Industrial & manufacturing (11%), Technology & software (11%), Services (10%), Healthcare & pharmaceutical (9%), Energy & utilities (8%), and Retail (7%).](pie-chart-4)

- Financial services: 18%
- Industrial & manufacturing: 11%
- Technology & software: 11%
- Services: 10%
- Healthcare & pharmaceutical: 9%
- Energy & utilities: 8%
- Retail: 7%
- Transportation, Communications, Consumer products, Education & research, Agriculture & food services, Other (remaining slices): 6%, 5%, 5%, 5%, 3%, 2%

---

## Part 4. Caveats to this study

There are inherent limitations to survey research that need to be carefully considered before drawing inferences from findings. The following items are specific limitations that are germane to most web-based surveys.

- **Non-response bias:** The current findings are based on a sample of survey returns. We sent surveys to a representative sample of individuals, resulting in a large number of usable returned responses. Despite non-response tests, it is always possible that individuals who did not participate are substantially different in terms of underlying beliefs from those who completed the instrument.
- **Sampling-frame bias:** The accuracy is based on contact information and the degree to which the list is representative of individuals who are IT or IT security practitioners. We also acknowledge that the results may be biased by external events such as media coverage. Finally, because we used a web-based collection method, it is possible that non-web responses by mailed survey or telephone call would result in a different pattern of findings.
- **Self-reported results:** The quality of survey research is based on the integrity of confidential responses received from subjects. While certain checks and balances can be incorporated into the survey process, there is always the possibility that a subject did not provide accurate responses.

---

## Part 5. Appendix

The following tables provide the frequency or percentage frequency of responses to all survey questions contained in this study. All survey responses were captured in July 2026.

### Survey Response

| Survey Response | FY2026 |
| --- | --- |
| Total sampling frame | 16,445 |
| Total survey returns | 681 |
| Rejected survey returns | 83 |
| Final sample | 598 |
| Response rate | 3.6% |

### Screening Questions

**S1a. Has your organization adopted AI? Please select one choice only.**

| Response | FY2026 |
| --- | --- |
| Yes, fully deployed | 31% |
| Yes, partially deployed | 46% |
| Not deployed (stop) | 23% |
| **Total** | **100%** |

**S1b. If AI is deployed, where is it embedded within your organization? Please select one choice only.**

| Response | FY2026 |
| --- | --- |
| IT security | 33% |
| Business operations | 27% |
| Both IT security and business operations | 25% |
| None of the above (stop) | 15% |
| **Total** | **100%** |

**S2. How familiar are you with your organization’s use of AI for cybersecurity?**

| Response | FY2026 |
| --- | --- |
| Very familiar | 45% |
| Familiar | 33% |
| Somewhat familiar | 22% |
| No knowledge (stop) | 0% |
| **Total** | **100%** |

**S3. Do you have any responsibility for evaluating and/or selecting AI-based cybersecurity tools and vendors?**

| Response | FY2026 |
| --- | --- |
| Yes, full responsibility | 35% |
| Yes, some responsibility | 47% |
| Yes, minimal responsibility | 18% |
| No responsibility (stop) | 0% |
| **Total** | **100%** |

### Part 1. AI’s transformation of IT security

**Q1. What best describes your role in the organization? Please select one choice only.**

| Role | FY2026 |
| --- | --- |
| CISO | 13% |
| ML SecOps lead | 8% |
| AI/ML security engineer | 9% |
| IT security director/manager | 23% |
| CIO | 10% |
| SOC director | 14% |
| Member of the SOC team | 8% |
| Security architect | 15% |
| **Total** | **100%** |

**Q2. How does AI improve your organization’s security posture? Please select the top five improvements**

| Improvement | FY2026 |
| --- | --- |
| Enables more proactive security operations and threat hunting | 64% |
| Improves overall SOC efficiency and productivity | 60% |
| Automates routine security operations | 54% |
| Improves threat prioritization and analyst decision-making | 49% |
| Provides deeper visibility into threats, users, devices and network activity | 49% |
| Reduces security architecture complexity | 49% |
| Accelerates threat detection and incident response | 46% |
| Enables stronger AI governance and security oversight | 46% |
| Detects novel and previously unknown threats | 39% |
| Reduces false positives and false negatives | 37% |
| Other (please specify) | 7% |
| **Total** | **500%** |

**Q3. How do you evaluate the effectiveness of your organization’s AI? Please select the top five measures.**

| Measure | FY2026 |
| --- | --- |
| Detection of previously unknown threats and improvement of overall threat detection capabilities | 61% |
| Reduction of false positives and unnecessary security alerts | 45% |
| Prevention of security incidents and critical vulnerabilities | 57% |
| Improvement of threat detection and incident response times | 53% |
| Improvement in staff productivity, efficiency and quality of work | 44% |
| Reduction in analyst workload and staff burnout | 39% |
| Lower cybersecurity operating costs and total cost of ownership (TCO) | 52% |
| Delivery of measurable business value relative to deployment costs | 43% |
| Effective integration with existing cybersecurity tools and workflows | 48% |
| Assistance in meeting security and regulatory compliance requirements | 51% |
| Other (please specify) | 7% |
| **Total** | **500%** |

**Q4. What percentage of dedicated security personnel (including contractors) have formal AI/ML security training?**

| Percentage Range | FY2026 |
| --- | --- |
| None | 16% |
| Less than 10% | 13% |
| 10% to 25% | 19% |
| 26% to 50% | 23% |
| 51% to 75% | 13% |
| 76% to 99% | 6% |
| 100% | 10% |
| **Total** | **100%** |
| **Extrapolated average** | **36.3%** |

**Q5. What are the five most important AI skills security personnel and contractors should have? Please select the top five skills.**

| Skill | FY2026 |
| --- | --- |
| Detection engineering (the use of AI/ML to design, test and maintain rules that catch malicious activities across the network) | 65% |
| Author such rules for fairness, transparency, accountability, privacy and security solutions with AI assistance | 48% |
| How to defend against adversarial inputs, data poisoning and model evasion attacks | 53% |
| Use AI to analyze behavioral patterns, identify anomalies in network traffic and automate log analysis | 51% |
| Understand how AI and ML models work to better identify vulnerabilities | 56% |
| Communicate how AI tools like ChatGPT potentially work in their organizations | 45% |
| Ensure AI systems operate within ethical, legal and privacy regulations | 58% |
| Secure AI systems that operate within cloud environments such as AWS, Azure and Google Cloud | 41% |
| Understand prompt injection and secure RAG (retrieval-augmented generation) applications to prevent data leaks | 39% |
| Manage non-human identities (agents/bots) and enforce least privilege to prevent AI agents from having excessive access | 44% |
| **Total** | **500%** |

**Q6a. How familiar are your organization’s AI security personnel with supervised machine learning (trained on select data sets)?**

---

| FY2026  | FY2025  |     |
| --- | --- | ------- | ------- | --- |
Very familiar
|           |     |     | 29%  | 29%  |
| --------- | --- | --- | ---- | ---- |
| Familiar  |     |     | 36%  | 27%  |
Somewhat familiar
|               |     |     | 22%   | 30%   |
| ------------- | --- | --- | ----- | ----- |
| Not familiar  |     |     | 13%   | 14%   |
| Total         |     |     | 100%  | 100%  |
|               |     |     |       |       |
Q6b. How familiar are your organization’s AI security personnel with
unsupervised machine learning (trained on unlabeled data)?
|                |     | FY2026  | FY2025  |      |
| -------------- | --- | ------- | ------- | ---- |
| Very familiar  |     |         | 21%     | 31%  |
| Familiar       |     |         | 38%     | 29%  |
Somewhat familiar
|               |     |     | 23%   | 24%   |
| ------------- | --- | --- | ----- | ----- |
| Not familiar  |     |     | 18%   | 16%   |
| Total         |     |     | 100%  | 100%  |
|               |     |     |       |       |

| 	   |     |     | Page 30  |     |
| --- | --- | --- | -------- | --- |
33  |  MixMode.ai 1 (858) 225-2352        info@mixmode.ai        © MixMode, Inc.

State of AI in Cybersecurity Report 2026
| 	   | 	   |     |     |     | 	   |
| --- | --- | --- | --- | --- | --- |
Q6c. How familiar are your organization’s AI security personnel with
self-supervised machine learning (learns and adapts on its own)?
|                |     | FY2026  |      | FY2025  |      |
| -------------- | --- | ------- | ---- | ------- | ---- |
| Very familiar  |     |         | 18%  |         | 26%  |
Familiar
|     |     |     | 37%  |     | 23%  |
| --- | --- | --- | ---- | --- | ---- |
Somewhat familiar
|               |     |     | 24%   |     | 27%   |
| ------------- | --- | --- | ----- | --- | ----- |
| Not familiar  |     |     | 21%   |     | 24%   |
| Total         |     |     | 100%  |     | 100%  |
|               |     |     |       |     |       |
Q6d. How familiar are your organization’s AI security personnel with
| natural language processing (NLP)  |     | FY2026  |      | FY2025  |      |
| ---------------------------------- | --- | ------- | ---- | ------- | ---- |
| Very familiar                      |     |         | 17%  |         | 18%  |
Familiar
|     |     |     | 32%  |     | 23%  |
| --- | --- | --- | ---- | --- | ---- |
Somewhat familiar
|               |     |     | 23%   |     | 21%   |
| ------------- | --- | --- | ----- | --- | ----- |
| Not familiar  |     |     | 28%   |     | 38%   |
| Total         |     |     | 100%  |     | 100%  |
|               |     |     |       |     |       |
Q6e. How familiar are your organization’s AI security personnel with
| deep learning and neural networks?  |     | FY2026  |      | FY2025  |      |
| ----------------------------------- | --- | ------- | ---- | ------- | ---- |
| Very familiar                       |     |         | 21%  |         | 18%  |
Familiar
|                    |     |     | 34%   |     | 20%   |
| ------------------ | --- | --- | ----- | --- | ----- |
| Somewhat familiar  |     |     | 26%   |     | 20%   |
| Not familiar       |     |     | 19%   |     | 42%   |
| Total              |     |     | 100%  |     | 100%  |
|                    |     |     |       |     |       |
Q7. Have you integrated, or do you plan to integrate, generative AI
| LLMs into your cybersecurity operations?  |     | FY2026  |     |     |     |
| ----------------------------------------- | --- | ------- | --- | --- | --- |

Yes
|     |     |     | 27%  |     |     |
| --- | --- | --- | ---- | --- | --- |
Yes, enterprise LLM deployments
|                                |     |     | 25%  |     |     |
| ------------------------------ | --- | --- | ---- | --- | --- |
| Yes, custom internal LLM apps  |     |     | 22%  |     |     |

| No (please skip to Q15a)  |     |     | 26%  |     |     |
| ------------------------- | --- | --- | ---- | --- | --- |

| Total  |     |     | 100%  |     |     |
| ------ | --- | --- | ----- | --- | --- |
|        |     |     |       |     |     |
Q8. What does your organization spend monthly on the use of LLMs
| (e.g. ChatGPT or Claude)?  |     | FY2026  |     |     |     |
| -------------------------- | --- | ------- | --- | --- | --- |

Less than $1,000
|     |     |     | 15%  |     |     |
| --- | --- | --- | ---- | --- | --- |
$1,000 to $10,000
|                     |     |     | 18%  |     |     |
| ------------------- | --- | --- | ---- | --- | --- |
| $10,001 to $50,000  |     |     | 27%  |     |     |

$50,001 to $100,000
|                     |     |     | 25%   |     |     |
| ------------------- | --- | --- | ----- | --- | --- |
| More than $100,000  |     |     | 15%   |     |     |
| Total               |     |     | 100%  |     |     |

| Extrapolated average  |     |  $         45,975   |     |     |     |
| --------------------- | --- | ------------------- | --- | --- | --- |

| 	   |     |     |     | Page 31  |     |
| --- | --- | --- | --- | -------- | --- |
34  |  MixMode.ai 1 (858) 225-2352        info@mixmode.ai        © MixMode, Inc.

State of AI in Cybersecurity Report 2026
| 	   | 	   |     |     |     | 	   |
| --- | --- | --- | --- | --- | --- |
|     |     |     |     |     |     |
Q9. What types of data are sent to LLMs as part of your security
| workflows? Please select all that apply.  |     | FY2026  |     |     |     |
| ----------------------------------------- | --- | ------- | --- | --- | --- |

| Raw logs (Zeek, CloudTrail, firewall, endpoint, etc.)  |     |     | 30%  |     |     |
| ------------------------------------------------------ | --- | --- | ---- | --- | --- |

Alerts and findings from SIEM/NDR/EDR/XDR
|     |     |     | 28%  |     |     |
| --- | --- | --- | ---- | --- | --- |
Threat intelligence reports
|                                  |     |     | 36%  |     |     |
| -------------------------------- | --- | --- | ---- | --- | --- |
| Incident reports and case notes  |     |     | 42%  |     |     |

Source code or detection rules
|     |     |     | 38%  |     |     |
| --- | --- | --- | ---- | --- | --- |
Configuration files
|                                            |     |     | 40%  |     |     |
| ------------------------------------------ | --- | --- | ---- | --- | --- |
| Network packet captures or pcap summaries  |     |     | 27%  |     |     |

Identity and access data (user/role information)
|     |     |     | 26%  |     |     |
| --- | --- | --- | ---- | --- | --- |
Customer or business data encountered during investigation
|                         |     |     | 27%  |     |     |
| ----------------------- | --- | --- | ---- | --- | --- |
| Other (please specify)  |     |     | 3%   |     |     |

| Total  |     |     | 297%  |     |     |
| ------ | --- | --- | ----- | --- | --- |

|     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- |
Q10. What LLM destinations receive this data? Please select all that
| apply.  |     | FY2026  |     |     |     |
| ------- | --- | ------- | --- | --- | --- |
Consumer/personal-tier external LLMs (ChatGPT Free/Plus, Claude.ai,
| etc.)  |     |     | 41%  |     |     |
| ------ | --- | --- | ---- | --- | --- |

Enterprise tier external LLMs (ChatGPT Enterprise, Claude for Work,
| etc.)  |     |     | 37%  |     |     |
| ------ | --- | --- | ---- | --- | --- |

Cloud-hosted LLMs via vendor API (Azure OpenAI, AWS Bedrock,
| Google Vertex)  |     |     | 29%  |     |     |
| --------------- | --- | --- | ---- | --- | --- |
Self-hosted or on-prem open-weight models
|     |     |     | 27%  |     |     |
| --- | --- | --- | ---- | --- | --- |
LLMs embedded in security tools (with vendor handling routing)  36%

Unsure
|        |     |     | 5%    |     |     |
| ------ | --- | --- | ----- | --- | --- |
| Total  |     |     | 175%  |     |     |
|        |     |     |       |     |     |
Q11. In the next 12 months, how will your organization’s LLM-related
security spend change and what is the primary driver? Please select
| one choice only.  |     | FY2026  |     |     |     |
| ----------------- | --- | ------- | --- | --- | --- |
Spending will increase more than 25 percent primarily due to expanding
| use cases  |     |     | 23%  |     |     |
| ---------- | --- | --- | ---- | --- | --- |
Spending will increase more than 25 percent primarily due to upgrading
| to more AI models with higher costs  |     |     | 15%  |     |     |
| ------------------------------------ | --- | --- | ---- | --- | --- |
Spending will increase less than 25 percent because current spend is
| more than sufficient  |     |     | 17%  |     |     |
| --------------------- | --- | --- | ---- | --- | --- |

No change due to budget or governance limitations (please skip to
| Q13a)  |     |     | 13%  |     |     |
| ------ | --- | --- | ---- | --- | --- |
No change because spend is sufficient (please skip to Q13a)
|     |     |     | 15%  |     |     |
| --- | --- | --- | ---- | --- | --- |
Decrease because of price reductions or adopting cheaper/open-weight
| models (please skip to Q13a)  |     |     | 8%  |     |     |
| ----------------------------- | --- | --- | --- | --- | --- |

Decrease due to reducing AI initiatives (please skip to Q13a)  9%

| Total  |     |       | 100%  |          |     |
| ------ | --- | ----- | ----- | -------- | --- |
|        |     |       |       |          |     |
|        |     |       |       |          |     |
|        |     |       |       |          |     |
| 	      |     |       |       | Page 32  |     |
35  |  MixMode.ai 1 (858) 225-2352        info@mixmode.ai        © MixMode, Inc.

State of AI in Cybersecurity Report 2026
| 	   | 	   |     | 	   |
| --- | --- | --- | --- |
Q12. If LLM-related spending increases in the next 12 months, how will
it be funded? Please select one choice only.
|                                       |     | FY2026  |     |
| ------------------------------------- | --- | ------- | --- |
| Added to existing IT security budget  |     | 23%     |     |

Allocate additional funds from existing security tools such as SIEM and
| EDR  |     | 19%  |     |
| ---- | --- | ---- | --- |

Allocate additional funds from non-security IT budget
|     |     | 17%  |     |
| --- | --- | ---- | --- |
Allocate additional funds from security staffing/headcount  23%
| Do not expect to need additional funds  |     | 15%  |     |
| --------------------------------------- | --- | ---- | --- |

Unsure
|        |     | 3%    |     |
| ------ | --- | ----- | --- |
| Total  |     | 100%  |     |
|        |     |       |     |
Q13a. Does your organization use LLMs to analyze raw telemetry to
detect attacks with no known signature, rule or indicator of
| compromise?  |     | FY2026  |     |
| ------------ | --- | ------- | --- |
| Yes          |     | 54%     |     |
| No           |     | 46%     |     |

| Total  |     | 100%  |     |
| ------ | --- | ----- | --- |
|        |     |       |     |
Q13b. If yes, how effective is LLM analysis of raw telemetry in detecting
attacks with no known signature, rule or indicator of compromise?  FY2026

| Very effective  |     | 22%  |     |
| --------------- | --- | ---- | --- |

Effective
|     |     | 29%  |     |
| --- | --- | ---- | --- |
Somewhat effective
|                |     | 30%  |     |
| -------------- | --- | ---- | --- |
| Not effective  |     | 19%  |     |

| Total  |     | 100%  |     |
| ------ | --- | ----- | --- |
|        |     |       |     |
Q13c. Has an LLM analysis of raw telemetry failed to identify a novel
attack that had no known signature or indicator of compromise?  FY2026

| Frequently  |     | 28%  |     |
| ----------- | --- | ---- | --- |

Occasionally
|        |     | 45%  |     |
| ------ | --- | ---- | --- |
| Never  |     | 23%  |     |

| Unsure  |     | 4%  |     |
| ------- | --- | --- | --- |

| Total  |     | 100%  |     |
| ------ | --- | ----- | --- |
|        |     |       |     |
Q14a. Does your organization use LLMs to analyze alerts from other
| detection tools?  |     | FY2026  |     |
| ----------------- | --- | ------- | --- |

| Yes    |     | 47%   |     |
| ------ | --- | ----- | --- |
| No     |     | 53%   |     |
| Total  |     | 100%  |     |

| 	   |     | Page 33  |     |
| --- | --- | -------- | --- |
36  |  MixMode.ai 1 (858) 225-2352        info@mixmode.ai        © MixMode, Inc.

State of AI in Cybersecurity Report 2026
| 	   | 	   |     | 	   |
| --- | --- | --- | --- |
Q14b. If yes, how effective is LLM analysis of alerts from other
detection tools in detecting attacks with no known signature, rule or
| indicator of compromise?  |     | FY2026  |     |
| ------------------------- | --- | ------- | --- |
| Very effective            |     | 22%     |     |

Effective
|     |     | 28%  |     |
| --- | --- | ---- | --- |
Somewhat effective
|                |     | 26%  |     |
| -------------- | --- | ---- | --- |
| Not effective  |     | 24%  |     |

| Total  |     | 100%  |     |
| ------ | --- | ----- | --- |

|     |     |     |     |
| --- | --- | --- | --- |
Q15a. Does your organization use NDR platforms with behavioral or
ML-based detection to detect attacks with no known signature, rule or
| indicator of compromise?  |     | FY2026  |     |
| ------------------------- | --- | ------- | --- |
| Yes                       |     | 61%     |     |

| No     |     | 39%   |     |
| ------ | --- | ----- | --- |
| Total  |     | 100%  |     |
|        |     |       |     |
Q15b. If yes, how effective are NDR platforms with behavioral or ML-
based detection in detecting attacks with no known signature, rule or
| indicator of compromise?  |     | FY2026  |     |
| ------------------------- | --- | ------- | --- |
Very effective
|            |     | 24%  |     |
| ---------- | --- | ---- | --- |
| Effective  |     | 29%  |     |

| Somewhat effective  |     | 31%  |     |
| ------------------- | --- | ---- | --- |

Not effective
|        |     | 16%   |     |
| ------ | --- | ----- | --- |
| Total  |     | 100%  |     |

|     |     |     |     |
| --- | --- | --- | --- |
Q16a. Does your organization use EDR platforms with behavioral or
ML-based detection to detect attacks with no known signature, rule or
| indicator of compromise?  |     | FY2026  |     |
| ------------------------- | --- | ------- | --- |
| Yes                       |     | 58%     |     |
| No                        |     | 42%     |     |

| Total  |     | 100%  |     |
| ------ | --- | ----- | --- |
|        |     |       |     |
Q16b. If yes, how effective are EDR platforms with behavioral or ML-
based detection in detecting attacks with no known signature, rule or
| indicator of compromise?  |     | FY2026  |     |
| ------------------------- | --- | ------- | --- |

Very effective
|     |     | 24%  |     |
| --- | --- | ---- | --- |
Effective
|                     |     | 32%  |     |
| ------------------- | --- | ---- | --- |
| Somewhat effective  |     | 23%  |     |
| Not effective       |     | 21%  |     |

| Total  |     | 100%  |     |
| ------ | --- | ----- | --- |

| 	   |     | Page 34  |     |
| --- | --- | -------- | --- |
37  |  MixMode.ai 1 (858) 225-2352        info@mixmode.ai        © MixMode, Inc.

State of AI in Cybersecurity Report 2026
| 	   | 	   |     | 	   |
| --- | --- | --- | --- |
Q17a. Does your organization use UEBA platforms to detect attacks
with no known signature, rule or indicator of compromise?
|      | FY2026  |      |     |
| ---- | ------- | ---- | --- |
| Yes  |         | 25%  |     |

| No     |     | 75%   |     |
| ------ | --- | ----- | --- |
| Total  |     | 100%  |     |

Q17b. If yes, how effective are UEBA platforms in detecting attacks
with no known signature, rule or indicator of compromise?  FY2026

Very effective
|     |     | 18%  |     |
| --- | --- | ---- | --- |
Effective
|                     |     | 36%  |     |
| ------------------- | --- | ---- | --- |
| Somewhat effective  |     | 25%  |     |

Not effective
|        |     | 21%   |     |
| ------ | --- | ----- | --- |
| Total  |     | 100%  |     |

Q18a. Does your organization use SIEM correlation rules to detect
attacks with no known signature, rule or indicator of compromise?
|      | FY2026  |      |     |
| ---- | ------- | ---- | --- |
| Yes  |         | 52%  |     |
| No   |         | 48%  |     |

| Total  |     | 100%  |     |
| ------ | --- | ----- | --- |

Q18b. If yes, how effective are SIEM correlation rules in detecting
attacks with no known signature, rule or indicator of compromise?  FY2026
| Very effective  |     | 25%  |     |
| --------------- | --- | ---- | --- |

Effective
|     |     | 33%  |     |
| --- | --- | ---- | --- |
Somewhat effective
|                |     | 25%  |     |
| -------------- | --- | ---- | --- |
| Not effective  |     | 17%  |     |

| Total  |     | 100%  |     |
| ------ | --- | ----- | --- |

Q19a. Does your organization use human threat hunting to detect
attacks with no known signature, rule or indicator of compromise?  FY2026

| Yes  |     | 60%  |     |
| ---- | --- | ---- | --- |

| No     |     | 40%   |     |
| ------ | --- | ----- | --- |
| Total  |     | 100%  |     |

Q19b. If yes, how effective is human threat hunting in detecting attacks
with no known signature, rule or indicator of compromise?
|     | FY2026  |     |     |
| --- | ------- | --- | --- |
Very effective
|            |     | 32%  |     |
| ---------- | --- | ---- | --- |
| Effective  |     | 32%  |     |

Somewhat effective
|     |     | 19%  |     |
| --- | --- | ---- | --- |
Not effective
|        |     | 17%   |     |
| ------ | --- | ----- | --- |
| Total  |     | 100%  |     |

| 	   |     | Page 35  |     |
| --- | --- | -------- | --- |
38  |  MixMode.ai 1 (858) 225-2352        info@mixmode.ai        © MixMode, Inc.

State of AI in Cybersecurity Report 2026
| 	   | 	   |     |     |     | 	   |     |
| --- | --- | --- | --- | --- | --- | --- |
|     |     |     |     |     |     |     |
Part 2. AI cyberattacks and security risks
|     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- |
|     |     |     |     |     |     |     |
Q20. Has your organization experienced one or more AI attacks in the
| past 12 months?  |     | FY2026  |     |     | FY2025  |     |
| ---------------- | --- | ------- | --- | --- | ------- | --- |
Yes, only one
|                          |     |     | 43%  |     |     | 34%  |
| ------------------------ | --- | --- | ---- | --- | --- | ---- |
| Yes, more than one       |     |     | 30%  |     |     | 17%  |
| No (please skip to Q24)  |     |     | 25%  |     |     | 43%  |
Unsure (please skip to Q24)
|        |     |     | 2%    |     |       | 6%  |
| ------ | --- | --- | ----- | --- | ----- | --- |
| Total  |     |     | 100%  |     | 100%  |     |
|        |     |     |       |     |       |     |
Q21. If yes, what best describes the type of AI attacks experienced by
your organization? Please select all that apply.
|     |     | FY2026  |     |     |     |     |
| --- | --- | ------- | --- | --- | --- | --- |
Deepfake financial fraud/CEO scam
|                                    |     |     | 30%  |     |     |     |
| ---------------------------------- | --- | --- | ---- | --- | --- | --- |
| Zero-day and no signature attacks  |     |     | 35%  |     |     |     |

| AI-enabled phishing & social engineering  |     |     | 39%  |     |     |     |
| ----------------------------------------- | --- | --- | ---- | --- | --- | --- |

AI-driven ransomware
|                        |     |     | 25%  |     |     |     |
| ---------------------- | --- | --- | ---- | --- | --- | --- |
| Data poisoning         |     |     | 23%  |     |     |     |
| AI-assisted espionage  |     |     | 19%  |     |     |     |

Automated reconnaissance
|     |     |     | 24%  |     |     |     |
| --- | --- | --- | ---- | --- | --- | --- |
Adversarial AI/ML
|                 |     |     | 16%  |     |     |     |
| --------------- | --- | --- | ---- | --- | --- | --- |
| Malicious GPTs  |     |     | 21%  |     |     |     |

Prompt injection attacks
|     |     |     | 18%  |     |     |     |
| --- | --- | --- | ---- | --- | --- | --- |
Other (please specify)
|        |     |     | 2%    |     |     |     |
| ------ | --- | --- | ----- | --- | --- | --- |
| Total  |     |     | 252%  |     |     |     |

|     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- |
Q22. How would you describe your organization’s effectiveness in
mitigating attacks against its AI from 1 = not effective to 10 = very
| effective?  |     | FY2026  |      |     |     |     |
| ----------- | --- | ------- | ---- | --- | --- | --- |
| 1 or 2      |     |         | 12%  |     |     |     |
| 3 or 4      |     |         | 14%  |     |     |     |

| 5 or 6   |     |     | 17%  |     |     |     |
| -------- | --- | --- | ---- | --- | --- | --- |
| 7 or 8   |     |     | 26%  |     |     |     |
| 9 or 10  |     |     | 31%  |     |     |     |

| Total  |     |     | 100%  |     |     |     |
| ------ | --- | --- | ----- | --- | --- | --- |
|        |     |     |       |     |     |     |

| 	   |     |     |     | Page 36  |     |     |
| --- | --- | --- | --- | -------- | --- | --- |
39  |  MixMode.ai 1 (858) 225-2352        info@mixmode.ai        © MixMode, Inc.

State of AI in Cybersecurity Report 2026
| 	   | 	   |     | 	   |     |
| --- | --- | --- | --- | --- |
Q23. Does your organization take any of the following steps to manage
security risks created by AI? Please select all that apply.
|     |     | FY2026  |     |     |
| --- | --- | ------- | --- | --- |
Establish an organizational task force to manage AI risk management

| activities   |     | 40%  |     |     |
| ------------ | --- | ---- | --- | --- |

Adversarial robustness testing
|     |     | 31%  |     |     |
| --- | --- | ---- | --- | --- |
AI red teaming to uncover vulnerabilities and failure in AI systems
|                         |     | 37%  |     |     |
| ----------------------- | --- | ---- | --- | --- |
| Model drift monitoring  |     | 28%  |     |     |

Prompt injection testing
|     |     | 21%  |     |     |
| --- | --- | ---- | --- | --- |
Create one unified approach to managing both AI and privacy security
| risks  |     | 19%  |     |     |
| ------ | --- | ---- | --- | --- |
Make sure all records from all operations performed by AI are logged
| and placed into an audit trail  |     | 23%  |     |     |
| ------------------------------- | --- | ---- | --- | --- |
| Other (please specify)          |     | 3%   |     |     |

| Total                       |     | 202%  |     |     |
| --------------------------- | --- | ----- | --- | --- |
|                             |     |       |     |     |
| Part 3. AI adoption trends  |     |       |     |     |

Q24. Please select the top three organizational or governance
challenges to successfully deploying AI-based security technologies
| within your organization.  |     | FY2026  | FY2025  |     |
| -------------------------- | --- | ------- | ------- | --- |
It requires too much staff to implement and maintain AI-based
| technologies   |     | 59%  |     | 36%  |
| -------------- | --- | ---- | --- | ---- |
There is not enough time to integrate AI-based technologies into
| security workflows  |     | 40%  |     | 45%  |
| ------------------- | --- | ---- | --- | ---- |
We can’t recruit personnel experienced in AI-based technologies  55%  33%
We don’t have the internal expertise to validate vendors’ claims
|     |     | 39%  |     | 59%  |
| --- | --- | ---- | --- | ---- |
There is insufficient budget for AI-based technologies
|     |     | 30%  |     | 59%  |
| --- | --- | ---- | --- | ---- |
There is insufficient supervision and oversight of AI learning and
| decision-making  |     | 33%  |     | 27%  |
| ---------------- | --- | ---- | --- | ---- |
IT and IT security functions are not aligned on the organization’s AI
| strategy  |     | 42%  |     | 35%  |
| --------- | --- | ---- | --- | ---- |
Other (please specify)
|        |     | 2%    |       | 6%  |
| ------ | --- | ----- | ----- | --- |
| Total  |     | 300%  | 300%  |     |

Q25. Which of the following are barriers to the effectiveness of AI-
based security technologies used by your organization today? Please
| select the top three barriers.                 |     | FY2026  |     |     |
| ---------------------------------------------- | --- | ------- | --- | --- |
| AI tools/technology we need are not available  |     | 46%     |     |     |
We can’t apply AI-based controls that span across the entire enterprise
51%
We can’t create a unified view of AI users across the enterprise
43%
| There are errors and inaccuracies in AI decision rules  |     | 37%  |     |     |
| ------------------------------------------------------- | --- | ---- | --- | --- |
There are errors and inaccuracies in data inputs ingested by AI
| technology (engine)  |     | 31%  |     |     |
| -------------------- | --- | ---- | --- | --- |
There is a heavy reliance on legacy IT environments
28%
There are interoperability issues among AI technologies  36%
There is a lack of mature and/or stable AI technologies  28%
Other (please specify)
0%
| Total  |     | 300%  |          |     |
| ------ | --- | ----- | -------- | --- |
| 	      |     |       | Page 37  |     |
40  |  MixMode.ai 1 (858) 225-2352        info@mixmode.ai        © MixMode, Inc.

State of AI in Cybersecurity Report 2026
| 	   | 	   |     |     |     | 	   |     |
| --- | --- | --- | --- | --- | --- | --- |
Q26a. Has your organization adopted AI-powered cybersecurity tools or
| solutions?  |     | FY2026  |      |     |     |     |
| ----------- | --- | ------- | ---- | --- | --- | --- |
| Yes         |     |         | 52%  |     |     |     |

| No (please skip to Q28)  |     |     | 48%   |     |     |     |
| ------------------------ | --- | --- | ----- | --- | --- | --- |
| Total                    |     |     | 100%  |     |     |     |
|                          |     |     |       |     |     |     |
Q26b. If yes, what best describes the level of deployment?
|                 |     | FY2026  |      |     |     |     |
| --------------- | --- | ------- | ---- | --- | --- | --- |
| Fully deployed  |     |         | 28%  |     |     |     |

Partially deployed
|        |     |     | 72%   |     |     |     |
| ------ | --- | --- | ----- | --- | --- | --- |
| Total  |     |     | 100%  |     |     |     |
|        |     |     |       |     |     |     |
Q27. What AI-powered cybersecurity tools or solutions does your
organization use or plan to use? Please select all that apply.
|     |     | FY2026  |     |     |     |     |
| --- | --- | ------- | --- | --- | --- | --- |
SOAR/hyperautomation
|                                          |     |     | 57%  |     |     |     |
| ---------------------------------------- | --- | --- | ---- | --- | --- | --- |
| Application security posture management  |     |     | 48%  |     |     |     |

| Identity threat detection and response   |     |     | 38%  |     |     |     |
| ---------------------------------------- | --- | --- | ---- | --- | --- | --- |

AI-native SOC platforms
|     |     |     | 56%  |     |     |     |
| --- | --- | --- | ---- | --- | --- | --- |
AI security posture management
|                         |     |     | 46%  |     |     |     |
| ----------------------- | --- | --- | ---- | --- | --- | --- |
| Other (please specify)  |     |     | 3%   |     |     |     |

Total
|                                                  |     |         | 248%  |     |     |     |
| ------------------------------------------------ | --- | ------- | ----- | --- | --- | --- |
|                                                  |     |         |       |     |     |     |
| Q28. Does your organization use AI in the SOC?   |     | FY2026  |       |     |     |     |

| Yes                      |     |     | 44%   |     |     |     |
| ------------------------ | --- | --- | ----- | --- | --- | --- |
| No (please skip to Q33)  |     |     | 56%   |     |     |     |
| Total                    |     |     | 100%  |     |     |     |

Q29. If yes, how does your organization use AI in the SOC? Please
| select all that apply.  |     | FY2026  |     |     |     |     |
| ----------------------- | --- | ------- | --- | --- | --- | --- |

AI-generated detection rules and threat hunting
|     |     |     | 27%  |     |     |     |
| --- | --- | --- | ---- | --- | --- | --- |
Natural language querying of security telemetry
|     |     |     | 35%  |     |     |     |
| --- | --- | --- | ---- | --- | --- | --- |
AI-generated incident summaries and automated documentation  29%

AI agents that investigate alerts and perform autonomous containment
| actions  |     |     | 42%  |     |     |     |
| -------- | --- | --- | ---- | --- | --- | --- |

Prioritize, assign, track and manage security incidents
|     |     |     | 35%  |     |     |     |
| --- | --- | --- | ---- | --- | --- | --- |
Build and orchestrate security automation workflows with little or no
| code  |     |     | 43%  |     |     |     |
| ----- | --- | --- | ---- | --- | --- | --- |
Simplify complex security cases to improve analyst efficiency and
| collaboration   |     |     | 40%  |     |     |     |
| --------------- | --- | --- | ---- | --- | --- | --- |

| Generate executive and board-level security reports  |     |     | 28%  |     |     |     |
| ---------------------------------------------------- | --- | --- | ---- | --- | --- | --- |

Correlate data across the security stack to provide a unified view of the
security environment
|                         |     |     | 35%   |     |     |     |
| ----------------------- | --- | --- | ----- | --- | --- | --- |
| Other (please specify)  |     |     | 2%    |     |     |     |
| Total                   |     |     | 316%  |     |     |     |

| 	   |     |     |     | Page 38  |     |     |
| --- | --- | --- | --- | -------- | --- | --- |
41  |  MixMode.ai 1 (858) 225-2352        info@mixmode.ai        © MixMode, Inc.

State of AI in Cybersecurity Report 2026
| 	   | 	   |     |     | 	   |
| --- | --- | --- | --- | --- |
|     |     |     |     |     |
Q30. Using the 10-point scale, please rate the effectiveness of AI in the
SOC in detecting and responding to unknown/novel threats from 1 = not
| effective to 10 = highly effective.  |     | FY2026  |     |     |
| ------------------------------------ | --- | ------- | --- | --- |

| 1 or 2  |     |     | 8%  |     |
| ------- | --- | --- | --- | --- |

| 3 or 4  |     |     | 15%  |     |
| ------- | --- | --- | ---- | --- |
| 5 or 6  |     |     | 23%  |     |
| 7 or 8  |     |     | 23%  |     |

| 9 or 10  |     |     | 31%   |     |
| -------- | --- | --- | ----- | --- |
| Total    |     |     | 100%  |     |
|          |     |     |       |     |
Q31. What are the primary benefits of an AI-powered SOC? Please
select the top three benefits only.
|     |     | FY2026  | FY2025  |     |
| --- | --- | ------- | ------- | --- |
Improves the ability to triage, investigate and remediate the majority of
Tier-1 and Tier-2 alerts
|     |     |     | 50%  | 47%  |
| --- | --- | --- | ---- | ---- |
Applies real-time intelligence to identify patterns and detect emerging
| threats                                  |     |     | 49%  | 50%  |
| ---------------------------------------- | --- | --- | ---- | ---- |
| Reduces the number of irrelevant alerts  |     |     | 42%  | 45%  |
Speeds up the time to resolve more alerts faster
|     |     |     | 67%  | 57%  |
| --- | --- | --- | ---- | ---- |
Frees up analyst bandwidth to focus on urgent incidents and strategic
| projects                 |     |     | 52%   | 55%   |
| ------------------------ | --- | --- | ----- | ----- |
| Reduces analyst burnout  |     |     | 40%   | 46%   |
| Total                    |     |     | 300%  | 300%  |

Q32. What are the most important AI SOC features provided by
vendors? Please select all that apply.
|     |     | FY2026  |     |     |
| --- | --- | ------- | --- | --- |
AI machine learning model cards
|                 |     |     | 37%  |     |
| --------------- | --- | --- | ---- | --- |
| AI data sheets  |     |     | 21%  |     |

Third-party AI audits
|     |     |     | 28%  |     |
| --- | --- | --- | ---- | --- |
SOC 2 with AI scope
|                       |     |     | 42%  |     |
| --------------------- | --- | --- | ---- | --- |
| Red-teaming evidence  |     |     | 31%  |     |

Automated workflow agents
|     |     |     | 38%  |     |
| --- | --- | --- | ---- | --- |
Predictive analytics and transparent explainable AI models
|                                       |     |     | 37%  |     |
| ------------------------------------- | --- | --- | ---- | --- |
| AI vulnerability disclosure programs  |     |     | 26%  |     |

High-level APIs and custom webhooks for integration with existing
| systems (ERP, CRM)  |     |     | 20%  |     |
| ------------------- | --- | --- | ---- | --- |

Service Level Agreements (SLAs) for availability, performance metrics
for accuracy and ROI calculators
|     |     |     | 19%  |     |
| --- | --- | --- | ---- | --- |
Data residency
|                                |     |     | 26%  |     |
| ------------------------------ | --- | --- | ---- | --- |
| On premise/private deployment  |     |     | 17%  |     |

| Training programs  |     |     | 28%      |     |
| ------------------ | --- | --- | -------- | --- |
| Total              |     |     | 370%     |     |
|                    |     |     |          |     |
| 	                  |     |     | Page 39  |     |
42  |  MixMode.ai 1 (858) 225-2352        info@mixmode.ai        © MixMode, Inc.

State of AI in Cybersecurity Report 2026
| 	   | 	   |     | 	   |
| --- | --- | --- | --- |
Q33. How effective is your organization in controlling AI sprawl from 1 =
not effective to 10 = very effective?
|         |     | FY2026  |     |
| ------- | --- | ------- | --- |
| 1 or 2  |     | 14%     |     |

| 3 or 4  |     | 24%  |     |
| ------- | --- | ---- | --- |
| 5 or 6  |     | 21%  |     |
| 7 or 8  |     | 24%  |     |

| 9 or 10  |     | 17%  |     |
| -------- | --- | ---- | --- |

| Total  |     | 100%  |     |
| ------ | --- | ----- | --- |
|        |     |       |     |
Q34. What problems and consequences of AI sprawl are the two
biggest barriers to AI’s effectiveness? Please select the top two most
| significant problems and consequences.   |     | FY2026  |     |
| ---------------------------------------- | --- | ------- | --- |

Loss of productivity due to wasted time switching between multiple
| tools  |     | 28%  |     |
| ------ | --- | ---- | --- |
Abandonment of AI tools due to lack of integration and value
|                                        |     | 41%  |     |
| -------------------------------------- | --- | ---- | --- |
| Unchecked adoption causes “shadow AI”  |     | 33%  |     |

The perception that the effort of using AI outweighs benefits
|     |     | 32%  |     |
| --- | --- | ---- | --- |
Higher costs due to redundant AI tools
|     |     | 28%  |     |
| --- | --- | ---- | --- |
Inability to centralize control and oversight of AI tools in use  38%
| Total  |     | 200%  |     |
| ------ | --- | ----- | --- |

Q35. Is your organization adopting an AI convergence strategy to
| reduce AI sprawl?  |     | FY2026  |     |
| ------------------ | --- | ------- | --- |
Yes
|                               |     | 47%  |     |
| ----------------------------- | --- | ---- | --- |
| No (please skip to Q37a)      |     | 50%  |     |
| Unsure (please skip to Q37a)  |     | 3%   |     |

| Total  |     | 100%  |     |
| ------ | --- | ----- | --- |
|        |     |       |     |
Q36. If yes, what steps is your organization taking? Please select all
| that apply.  |     | FY2026  |     |
| ------------ | --- | ------- | --- |

Establish centralized governance to monitor real-time resource
| consumption and ROI  |     | 63%  |     |
| -------------------- | --- | ---- | --- |

Use mandatory human validation for AI-generated decisions to reduce
| risk  |     | 47%  |     |
| ----- | --- | ---- | --- |
Prioritize integration by choosing tools that integrate into existing
| workflows rather than stand-alone apps.  |     | 36%  |     |
| ---------------------------------------- | --- | ---- | --- |
Assign clear ownership for every agent to ensure it serves a business
| purpose  |     | 55%  |     |
| -------- | --- | ---- | --- |

Identify and eliminate duplicate or underutilized tools
|     |     | 32%  |     |
| --- | --- | ---- | --- |
Other (please specify)
|        |     | 4%    |     |
| ------ | --- | ----- | --- |
| Total  |     | 237%  |     |

|     |     |     |     |
| --- | --- | --- | --- |

| 	   |     | Page 40  |     |
| --- | --- | -------- | --- |
43  |  MixMode.ai 1 (858) 225-2352        info@mixmode.ai        © MixMode, Inc.

State of AI in Cybersecurity Report 2026
| 	   | 	   |     | 	   |     |
| --- | --- | --- | --- | --- |
Q37a. Has your organization adopted preemptive security tools in the
use of AI to anticipate and prevent future attacks?  FY2026  FY2025
| Yes  |     | 38%  |     | 43%  |
| ---- | --- | ---- | --- | ---- |
No (please skip to Q39a)
|        |     | 62%   |       | 57%  |
| ------ | --- | ----- | ----- | ---- |
| Total  |     | 100%  | 100%  |      |
|        |     |       |       |      |
Q37b. If yes, how does your organization use preemptive security?
Please select all that apply.
|     |     | FY2026  | FY2025  |     |
| --- | --- | ------- | ------- | --- |
Risk assessment to identify emerging threats and potential impact
|     |     | 38%  |     | 57%  |
| --- | --- | ---- | --- | ---- |
Data collection for harnessing vast amounts of online metadata from
various sources as an input to predictive analytics  56%  52%
AI analytics to identify patterns that signal impending threats
|     |     | 57%  |     | 60%  |
| --- | --- | ---- | --- | ---- |
Predictive threat intelligence to predict adversaries’ next move
|     |     | 41%  |     | 49%  |
| --- | --- | ---- | --- | ---- |
Simulation and modeling that replicates real-world cyber attacks  32%  38%
| Total  |     | 224%  | 256%  |     |
| ------ | --- | ----- | ----- | --- |

Q38a. Without preemptive AI solutions, cybercriminals will become
more successful at directing targeted attacks at unprecedented speed
and scale while going undetected by traditional, rule-based detection.
|                    |     | FY2026  | FY2025  |      |
| ------------------ | --- | ------- | ------- | ---- |
| Strongly agree     |     | 21%     |         | 27%  |
| Agree              |     | 34%     |         | 25%  |
| Unsure             |     | 16%     |         | 15%  |
| Disagree           |     | 18%     |         | 22%  |
| Strongly disagree  |     | 11%     |         | 11%  |
| Total              |     | 100%    | 100%    |      |
|                    |     |         |         |      |
Q38b. Our organization is investing in preemptive AI to stop AI-driven
| cybercrimes.       |     | FY2026  | FY2025  |      |
| ------------------ | --- | ------- | ------- | ---- |
| Strongly agree     |     | 32%     |         | 23%  |
| Agree              |     | 31%     |         | 26%  |
| Unsure             |     | 12%     |         | 16%  |
| Disagree           |     | 15%     |         | 22%  |
| Strongly disagree  |     | 10%     |         | 13%  |
| Total              |     | 100%    | 100%    |      |
|                    |     |         |         |      |
Q39a. In your organization, do humans review some or all AI actions?
|                           |     | FY2026  |     |     |
| ------------------------- | --- | ------- | --- | --- |
| Yes (please skip to Q40)  |     | 36%     |     |     |

No
|        |     | 64%   |     |     |
| ------ | --- | ----- | --- | --- |
| Total  |     | 100%  |     |     |
|        |     |       |     |     |

| 	   |     |     | Page 41  |     |
| --- | --- | --- | -------- | --- |
44  |  MixMode.ai 1 (858) 225-2352        info@mixmode.ai        © MixMode, Inc.

State of AI in Cybersecurity Report 2026
| 	   | 	   |     |     | 	   |
| --- | --- | --- | --- | --- |
Q39b. Which AI response actions do not always require human
review? Please select all that apply.
|                                  |     | FY2026  |      |     |
| -------------------------------- | --- | ------- | ---- | --- |
| Alert triage and prioritization  |     |         | 45%  |     |

Enrichment and contextualization
|     |     |     | 41%  |     |
| --- | --- | --- | ---- | --- |
Response actions that have low severity (isolate host, disable account,
| block IP)  |     |     | 54%  |     |
| ---------- | --- | --- | ---- | --- |
Response actions with all degrees of severity from low to high  46%
Remediation actions (revoke tokens, kill processes, restore files)  39%

Full investigation and response for defined alerts about anomalies,
security threats or critical events
|        |     |     | 38%   |     |
| ------ | --- | --- | ----- | --- |
| Total  |     |     | 263%  |     |

Part 4. The ROI of AI and budget
|     |     |     |     |     |
| --- | --- | --- | --- | --- |
Q40. What is the total IT security budget for 2026?  FY2026  FY2025
Less than $1 million
|     |     |     | 5%  | 3%  |
| --- | --- | --- | --- | --- |
$1 to $5 million
|                    |     |     | 4%  | 8%  |
| ------------------ | --- | --- | --- | --- |
| $6 to $10 million  |     |     | 5%  | 8%  |
$11 to $15 million
|     |     |     | 8%  | 16%  |
| --- | --- | --- | --- | ---- |
$16 to $20 million
|                     |     |     | 9%   | 12%  |
| ------------------- | --- | --- | ---- | ---- |
| $21 to $25 million  |     |     | 23%  | 13%  |
| $26 to $50 million  |     |     | 19%  | 16%  |
$51 to $100 million
|                         |     |     | 17%   | 15%   |
| ----------------------- | --- | --- | ----- | ----- |
| More than $100 million  |     |     | 10%   | 9%    |
| Total                   |     |     | 100%  | 100%  |
Extrapolated average ($ millions)
|     |     |  $            40.9   |  $            36.8   |     |
| --- | --- | -------------------- | -------------------- | --- |
|     |     |                      |                      |     |
Q41. What percentage of the total 2026 IT security budget is allocated
| to AI/ML investments?  |     | FY2026  |     |     |
| ---------------------- | --- | ------- | --- | --- |

1% to 10%
|     |     |     | 13%  |     |
| --- | --- | --- | ---- | --- |
11% to 25%
|             |     |     | 23%  |     |
| ----------- | --- | --- | ---- | --- |
| 26% to 50%  |     |     | 31%  |     |

| 51% to 75%  |     |     | 22%  |     |
| ----------- | --- | --- | ---- | --- |

More than 75%
|                       |     |     | 11%    |     |
| --------------------- | --- | --- | ------ | --- |
| Total                 |     |     | 100%   |     |
| Extrapolated average  |     |     | 39.5%  |     |

|     |     |     |     |     |
| --- | --- | --- | --- | --- |

| 	   |     |     | Page 42  |     |
| --- | --- | --- | -------- | --- |
45  |  MixMode.ai 1 (858) 225-2352        info@mixmode.ai        © MixMode, Inc.

State of AI in Cybersecurity Report 2026
| 	   | 	   |     | 	   |     |
| --- | --- | --- | --- | --- |
Q42. Over the next year, what are the two main investment goals in
AI/ML? Please select two choices only.
|                   |     | FY2026  |     |     |
| ----------------- | --- | ------- | --- | --- |
| Reduce headcount  |     | 32%     |     |     |

Reskill IT security staff
|     |     | 43%  |     |     |
| --- | --- | ---- | --- | --- |
Reduce AI sprawl and achieve consolidation
|                                            |     | 47%  |     |     |
| ------------------------------------------ | --- | ---- | --- | --- |
| Accelerate innovation & AI transformation  |     | 46%  |     |     |

| Increase automation  |     | 28%  |     |     |
| -------------------- | --- | ---- | --- | --- |

Other (please specify)
|        |     | 4%    |     |     |
| ------ | --- | ----- | --- | --- |
| Total  |     | 200%  |     |     |

| Part 5. Organization and respondents’ demographics  |     |     |     |     |
| --------------------------------------------------- | --- | --- | --- | --- |

|     |     |     |     |     |
| --- | --- | --- | --- | --- |
D1. What best describes your position level within the organization?
|     |     | FY2026  |     |     |
| --- | --- | ------- | --- | --- |
Executive/VP
|           |     | 8%   |     |     |
| --------- | --- | ---- | --- | --- |
| Director  |     | 19%  |     |     |

Manager
|     |     | 25%  |     |     |
| --- | --- | ---- | --- | --- |
Supervisor
|                   |     | 11%  |     |     |
| ----------------- | --- | ---- | --- | --- |
| Staff/technician  |     | 13%  |     |     |

| Administrative  |     | 7%  |     |     |
| --------------- | --- | --- | --- | --- |

Consultant
|     |     | 10%  |     |     |
| --- | --- | ---- | --- | --- |
Other (please specify)
|        |     | 7%    |     |     |
| ------ | --- | ----- | --- | --- |
| Total  |     | 100%  |     |     |

|     |     |     |     |     |
| --- | --- | --- | --- | --- |
D2. What best describes your department or team?
|                        |     | FY2026  |     |     |
| ---------------------- | --- | ------- | --- | --- |
| IT Security / InfoSec  |     | 27%     |     |     |

IT Operations
|     |     | 19%  |     |     |
| --- | --- | ---- | --- | --- |
Infrastructure
|              |     | 13%  |     |     |
| ------------ | --- | ---- | --- | --- |
| Engineering  |     | 8%   |     |     |

| Networking  |     | 9%  |     |     |
| ----------- | --- | --- | --- | --- |

Risk & Compliance
|     |     | 8%  |     |     |
| --- | --- | --- | --- | --- |
DevOps / DevSecOps
|                         |     | 10%  |     |     |
| ----------------------- | --- | ---- | --- | --- |
| Other (please specify)  |     | 6%   |     |     |

Total
|     |     | 100%  |     |     |
| --- | --- | ----- | --- | --- |
|     |     |       |     |     |

| 	   |     |     | Page 43  |     |
| --- | --- | --- | -------- | --- |
46  |  MixMode.ai 1 (858) 225-2352        info@mixmode.ai        © MixMode, Inc.

State of AI in Cybersecurity Report 2026
| 	   | 	   |     | 	   |
| --- | --- | --- | --- |
D3. What range best describes the full-time headcount of your
| organization?    |     | FY2026  |     |
| ---------------- | --- | ------- | --- |
| Less than 1,000  |     | 24%     |     |

| 1,000 to 5,000    |     | 21%  |     |
| ----------------- | --- | ---- | --- |
| 5,001 to 10,000   |     | 16%  |     |
| 10,001 to 25,000  |     | 16%  |     |
| 25,001 to 75,000  |     | 13%  |     |

| More than 75,000  |     | 10%   |     |
| ----------------- | --- | ----- | --- |
| Total             |     | 100%  |     |

D4.  What best describes your organization’s primary industry
| classification?              |     | FY2026  |     |
| ---------------------------- | --- | ------- | --- |
| Agriculture & food services  |     | 2%      |     |

| Communications        |     | 5%  |     |
| --------------------- | --- | --- | --- |
| Consumer products     |     | 5%  |     |
| Education & research  |     | 3%  |     |

| Energy & utilities           |     | 8%   |     |
| ---------------------------- | --- | ---- | --- |
| Financial services           |     | 18%  |     |
| Healthcare & pharmaceutical  |     | 9%   |     |

| Industrial & manufacturing  |     | 11%  |     |
| --------------------------- | --- | ---- | --- |

| Retail                 |     | 7%   |     |
| ---------------------- | --- | ---- | --- |
| Services               |     | 10%  |     |
| Technology & software  |     | 11%  |     |

| Transportation          |     | 6%    |     |
| ----------------------- | --- | ----- | --- |
| Other (please specify)  |     | 5%    |     |
| Total                   |     | 100%  |     |

For more information about this study, please contact Ponemon Institute by sending an email
to research@ponemon.org or call at 1.800.887.3118.

Ponemon Institute
Advancing Responsible Information Management

Ponemon Institute is dedicated to independent research and education that advances responsible
information and privacy management practices within business and government.  Our mission is to
conduct high quality, empirical studies on critical issues affecting the management and security of
sensitive information about people and organizations.

We uphold strict data confidentiality, privacy and ethical research standards.  We do not collect any
personally identifiable information from individuals (or company identifiable information in our business
research). Furthermore, we have strict quality standards to ensure that subjects are not asked
extraneous, irrelevant or improper questions.

| 	   |     | Page 44  |     |
| --- | --- | -------- | --- |
47  |  MixMode.ai 1 (858) 225-2352        info@mixmode.ai        © MixMode, Inc.

MixMode.ai
1 (858) 225-2352 info@mixmode.ai © MixMode, Inc.

<!-- CONVERSION_METADATA: {"source": "https://github.com/jacobdjwilson/awesome-annual-security-reports", "date": "2026-12-12", "model": "gemini-4-hydrogen"} -->
