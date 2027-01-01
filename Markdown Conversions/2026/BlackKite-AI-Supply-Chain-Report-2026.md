# 2026 AI Supply Chain Report: The Risks Behind Your AI Relationships

**By the Black Kite Research Group™**

An outside look at the security of more than 18,000 AI companies, what they build, where they build it, and the risks their customers inherit.

Explore the interactive version of this report and its data at [blackkite.com/report/ai-supply-chain-report-2026](https://blackkite.com/report/ai-supply-chain-report-2026)

## Table of Contents

- [01 Introduction](#01-introduction)
  - [Speed is the real pressure on AI risk](#speed-is-the-real-pressure-on-ai-risk)
- [Key Findings](#key-findings)
  - [Who’s Building AI](#whos-building-ai)
  - [Layer 1: The AI Company](#layer-1-the-ai-company)
  - [Layer 2: The Components](#layer-2-the-components)
  - [Layer 3: The Integrations](#layer-3-the-integrations)
- [Original Report Table of Contents and Reading Guide](#original-report-table-of-contents-and-reading-guide)
  - [How to Read These Findings](#how-to-read-these-findings)
- [02 Who Is Building AI](#02-who-is-building-ai)
  - [AI Companies Get Breached Too](#ai-companies-get-breached-too)
  - [The AI Ecosystem Is Larger Than Its Most Visible Names](#the-ai-ecosystem-is-larger-than-its-most-visible-names)
  - [An AI Supplier Is Not One Kind of Company](#an-ai-supplier-is-not-one-kind-of-company)
  - [Where AI Is Being Built, and for What](#where-ai-is-being-built-and-for-what)
  - [One-Third of the Ecosystem Has 10 or Fewer Visible Assets](#one-third-of-the-ecosystem-has-10-or-fewer-visible-assets)
- [03 Unpatched and Exploited: Known Weaknesses Attackers Already Use](#03-unpatched-and-exploited-known-weaknesses-attackers-already-use)
  - [A Few Known Vulnerabilities Account for Much of the Exposure](#a-few-known-vulnerabilities-account-for-much-of-the-exposure)
  - [As this report went to press: PHP2Shell](#as-this-report-went-to-press-php2shell)
  - [One Known Vulnerability Can Still Be a Major Problem](#one-known-vulnerability-can-still-be-a-major-problem)
  - [Basic Email Security Remains a Widespread Gap](#basic-email-security-remains-a-widespread-gap)
- [04 Beyond Patching: Signs of Malicious Activity and Stolen Credentials](#04-beyond-patching-signs-of-malicious-activity-and-stolen-credentials)
  - [Botnet Infection](#botnet-infection)
  - [Unusual network behavior](#unusual-network-behavior)
  - [Stolen credentials](#stolen-credentials)
  - [Three in Ten AI Companies Reach the Critical Ransomware Susceptibility Threshold](#three-in-ten-ai-companies-reach-the-critical-ransomware-susceptibility-threshold)
  - [Security Findings Differ by What AI Companies Build](#security-findings-differ-by-what-ai-companies-build)
  - [Security Findings Also Differ by Region](#security-findings-also-differ-by-region)
- [05 Security Findings Among the Forbes AI 50](#05-security-findings-among-the-forbes-ai-50)
- [06 Behind Every AI Supplier Is a Supply Chain of Its Own](#06-behind-every-ai-supplier-is-a-supply-chain-of-its-own)
  - [When Common AI Tools Become Shared Security Weaknesses](#when-common-ai-tools-become-shared-security-weaknesses)
  - [Reuse makes one component everybody’s component](#reuse-makes-one-component-everybodys-component)
  - [Case Study: LiteLLM and Mercor: Forty minutes on a package repository](#case-study-litellm-and-mercor-forty-minutes-on-a-package-repository)
- [07 MCP: The Connector That Turns an AI Tool Into an Access Path](#07-mcp-the-connector-that-turns-an-ai-tool-into-an-access-path)
  - [What the scan results show](#what-the-scan-results-show)
  - [MCP Findings in the Forbes AI 50](#mcp-findings-in-the-forbes-ai-50)
  - [Case Study: Salesloft Drift: An AI chat tool with standing access to Salesforce](#case-study-salesloft-drift-an-ai-chat-tool-with-standing-access-to-salesforce)
- [08 What Organizations Should Do Next](#08-what-organizations-should-do-next)
  - [01 Identify AI Suppliers and Understand Their Role](#01-identify-ai-suppliers-and-understand-their-role)
  - [02 Turn Known Vulnerabilities Into Remediation Actions](#02-turn-known-vulnerabilities-into-remediation-actions)
  - [03 Prioritize Suppliers by Ransomware Exposure and Business Impact](#03-prioritize-suppliers-by-ransomware-exposure-and-business-impact)

---

## 01 Introduction

Organizations are increasingly buying AI capabilities rather than building every solution internally. Menlo Ventures’ 2025 research found that 76% of organizational AI use cases were purchased from vendors rather than built in-house, up from 53% a year earlier. The number of AI tools inside each organization is rising with it, and the next wave, agentic AI, gives those tools the ability to act on an organization’s systems and data on its behalf.

Every one of those purchases is a supplier relationship.

When a company adopts an AI service, it is not only acquiring a capability; it is handing its data, parts of its business processes, and sometimes direct access to its systems to another company.

### Speed is the real pressure on AI risk

_COMMENTARY BY DR. FERHAT DIKBIYIK, CHIEF RESEARCH & INTELLIGENCE OFFICER, BLACK KITE_

> AI adoption is moving faster than cyber due diligence. In heavily regulated industries like finance, I see more care. Many institutions have AI governance committees and formal review. Most organizations don’t have that level of scrutiny, and SMBs often have very little.
>
> Even careful teams are still learning. GenAI models are non-deterministic, so we can’t predict every problem we will face, and the pressure to move faster doesn’t let up.
>
> My view is that the answer is not to slow down. Due diligence shouldn’t be skipped, and it shouldn’t become the bottleneck either. It has to keep pace with adoption, and that takes visibility that is continuous, not periodic.

Behind that company sits a supply chain of its own: The models it runs, the open source components it builds on, and the integrations through which its product reaches into customer environments. A weakness anywhere in that chain can affect the customer, including through software or services the customer never purchased directly.

Much of the public conversation about AI security is about what AI itself might do. This report is about something more immediate for a third-party cyber risk management (TPCRM) team: who the companies selling AI actually are, what they build, and what their customers inherit when they sign.

To answer that, Black Kite assessed the cybersecurity of more than 18,000 AI companies worldwide and examined what they build, where they operate, and the risks their customers may inherit.

The report examines three connected layers:

1. The AI company itself
2. The components its products depend on
3. The integrations through which those products access business systems

The findings point to a practical conclusion: Assess the supplier behind the capability. An innovative AI product does not remove the need for the supplier to patch its systems, protect its credentials, and control what its product can reach inside a customer’s environment.

---

## Key Findings

### Who’s Building AI

The United States and China have different profiles in AI development. Business applications account for 32.5% of US AI companies, compared with 13.1% in China. China’s AI companies show a stronger concentration in models, computing infrastructure, and data services, at 22.5% versus 11.3% in the US, and in industrial applications, at 22.7% versus 5.3%.

### Layer 1: The AI Company

- **One in three AI companies has a critical unpatched vulnerability.** Black Kite identified critical vulnerabilities at 34.2% of the more than 18,000 AI companies in the study. One in ten (9.8%) had a vulnerability listed in CISA's Known Exploited Vulnerabilities catalog.
- **More than four in ten AI companies show unusual network activity.** Black Kite identified network behavior that departed from a company’s own baseline at 44.3% of the AI companies in the study, and Botnet Infection findings at 6.5%.
- **Three in ten AI companies reach Black Kite’s critical ransomware susceptibility threshold.** Across all AI companies in the study, 29.7% had a Ransomware Susceptibility Index® (RSI®) at or above 0.4. In China, that share reached 48.5%, compared with 24.3% in the United States.
- **Stolen corporate login information was associated with 6.8% of AI companies.** Black Kite identified more than 18,600 related finding records, involving company services and third-party business applications used by employees.

### Layer 2: The Components

- **A compromised component reaches an AI supplier’s customers.** AI products are assembled from shared tools that hold the credentials connecting them to other systems. Black Kite found CVE-2025-68613, a known exploited remote code execution flaw in the n8n workflow platform, at 93 AI companies, and the March 2026 LiteLLM compromise showed the path in practice: a poisoned package reached AI data provider Mercor, and through Mercor’s systems, its customers.

### Layer 3: The Integrations

- **AI integrations create a powerful new attack surface.** In Black Kite’s separate analysis of Model Context Protocol (MCP) components, the software that connects AI applications to business systems, 48.8% of the 1,732 recorded security findings were rated High or Critical. Among the 77 Critical findings, 87.0% involved code or command injection, highlighting the potential risks to the systems and information those connections reach.

---

## Original Report Table of Contents and Reading Guide

| Section | Title | Description | Page |
| :--- | :--- | :--- | :--- |
| 01 | **Introduction: The AI Supply Chain Problem** | Most AI is bought, not built. What you inherit when you sign. | 02 |
| 02 | **Who is Building AI** | 18,000+ companies, six groups, and what each region specializes in. | 07 |
| **LAYER 1: THE AI COMPANY** | | | |
| 03 | **Unpatched and Exploited** | One in three AI companies carries a critical vulnerability. | 18 |
| 04 | **Beyond Patching** | Botnet findings, stolen credentials, ransomware susceptibility, and who carries the most risk. | 23 |
| 05 | **The Forbes AI 50** | Market recognition is not a security assessment. | 32 |
| **LAYER 2: THE COMPONENTS** | | | |
| 06 | **AI Suppliers Have Suppliers** | Shared components, concentration risk, and the LiteLLM compromise. | 34 |
| **LAYER 3: THE INTEGRATIONS** | | | |
| 07 | **MCP and Integration Access** | When an AI tool becomes a path into your systems. | 38 |
| 08 | **What to Do Next** | Six actions to identify, prioritize, and reduce AI supplier risk. | 42 |
| 09 | **Methodology** | How the research was conducted and how to read it. | 47 |
| 10 | **FAQ** | Quick answers to the questions TPCRM professionals ask most. | 49 |
| 11 | **Appendix** | Security findings by company size, age, and funding | 53 |

### How to Read These Findings

These findings describe externally observed security conditions, not confirmed compromise at every company. Company percentages refer to the stated research population. MCP percentages describe findings in publicly discoverable components, not the prevalence of vulnerable production deployments. Ransomware susceptibility is an indicator used to prioritize review, not a probability of an attack.

> **NEXT — 02 WHO IS BUILDING AI:** AI adoption happens in a sequence. First you choose a company. Then you choose which of its components your product will use. Then you connect it to your systems. Start by understanding what kind of companies these are.

---

## 02 Who Is Building AI

### AI Companies Get Breached Too

In one respect, AI companies are no different from any other supplier: they get breached. In the past two years, a model developer left a database of user chat logs open to the internet, a training-data provider exposed client project documents through public links, a model-hosting platform detected an intruder on its systems, the best-known AI company in the world lost customer contact data through its analytics vendor, an AI productivity tool’s integration became the way into a customer’s environment, and Straive, an AI data services company, turned up on a ransomware leak site.

Six companies, six different doors. The question for anyone buying AI is not whether their suppliers can be breached, but what they are handing those suppliers, and what happens when one of them is.

### The AI Ecosystem Is Larger Than Its Most Visible Names

When people think of AI, they often picture the companies behind the world's best-known models and chatbots. But those companies represent only one part of a much larger ecosystem.

AI is also being developed for everyday business needs and specialized industries. A law firm may use AI to review documents, a manufacturer to inspect production lines, and a customer service team to respond to thousands of inquiries. Behind each application is a company with its own technology, infrastructure, and suppliers.

### An AI Supplier Is Not One Kind of Company

Black Kite identified more than 18,000 AI companies spanning this ecosystem. To understand what these companies represent, the research examined not only where they operate, but what they actually build and the role they play in delivering AI products and services.

Not all AI companies serve the same purpose. Some develop the models, computing infrastructure, and data that make AI possible. Others help businesses develop and implement AI systems. A third group builds AI-powered products for everyday work or specific industries.

Black Kite classified the companies into six broad groups based on their primary AI activity; the percentages below are shares of all AI companies in the study. This distinction helps explain the different roles companies play in the AI supply chain, and why assessing them all in the same way can overlook important differences.

#### 10.0% — Companies Building the Foundations of AI

These companies develop the technologies that other AI products depend on. They include companies building AI models and platforms (6.9%), providing the computing infrastructure needed to train and run AI systems (2.0%), and specializing in the data and labeling used to develop and improve models (1.1%).

This group includes the companies creating the models themselves, the hardware and computing systems that power them, and the data services that support their development.

#### 22.7% — Companies Helping Businesses Develop and Implement AI

Not every business has the expertise or resources to build its own AI systems. This group includes companies that help organizations develop, integrate, and operate AI technologies.

The largest subgroup consists of AI consulting and development companies (13.8%) that build or implement AI solutions for clients. The remaining companies specialize in software development (3.2%), data and analytics (3.1%), and cloud solutions (2.7%).

Unlike companies selling a finished AI product for a specific task, many businesses in this group provide the technical expertise, software, or infrastructure that other organizations need to build their own AI capabilities.

#### 31.3% — AI for Everyday Business Operations

This is the largest group in the research. These companies develop AI-powered products that help businesses carry out everyday work, from serving customers and managing sales to creating marketing campaigns, recruiting employees, and automating internal processes.

The largest categories are business productivity and workflow automation (8.5%), customer service (7.3%), and marketing and advertising (6.0%). Others focus on sales (3.2%), HR and recruiting (2.3%), cybersecurity (1.8%), legal services (1.5%), and finance and accounting tasks (0.7%).

Depending on their purpose, these applications may process customer conversations, business documents, employee information, or other operational data.

#### 13.1% — AI for Content, Entertainment, and Consumers

This group includes companies bringing AI to consumers, creators, and digital entertainment.

Content creation and design is the largest category, with 6.0% of the study population developing AI-powered creative tools. Another 4.0% focus on consumer and lifestyle applications, while the remaining companies work in media and entertainment (1.5%), travel and hospitality (0.9%), and gaming (0.6%).

Many of these products are designed around creative work, personal use, and consumer-facing experiences rather than internal business operations. Their security considerations may involve personal information, user-generated content, and connections to external digital services.

#### 6.9% — AI for Industry and the Physical World

AI development is not limited to software applications and digital services. Companies are also applying AI to physical operations, equipment, and infrastructure.

The largest category focuses on manufacturing and industrial applications (2.1%), followed by real estate and construction (1.6%), transportation and automotive technologies (1.2%), and supply chain and logistics (0.7%). Smaller groups work in energy and utilities (0.4%), food and beverage (0.4%), agriculture (0.3%), and telecommunications (0.2%).

These applications can support equipment monitoring, production processes, transportation, and operational decision-making.

For customers, cybersecurity risks in these environments may extend beyond information security to the availability and reliability of the operations supported by AI.

#### 14.3% — AI for Healthcare, Financial Services, Education, and Other Specialized Sectors

Some AI companies develop products for industries with distinct operational needs, sensitive information, or specialized requirements.

Healthcare and life sciences is the largest category in this group, representing 4.6% of the study population. Financial services and insurance accounts for 3.2%, followed by retail and e-commerce (2.6%), education (2.4%), and government, defense, and scientific research (1.5%).

These applications serve very different environments. An AI product supporting a hospital, a financial institution, a school, or a government agency may process different types of sensitive information and interact with different systems.

Understanding the supplier's intended industry and use case helps determine which security requirements matter most.

A further 1.7% of companies could not be assigned to a sufficiently specific AI activity category and are not included in the six groups above.

The distribution reveals an important characteristic of the AI ecosystem: Most companies are not developing foundational AI models or infrastructure. They are building applications, developing solutions for other businesses, or applying AI to specific industries.

Together, companies developing AI for everyday business operations and those helping other organizations build and implement AI account for more than half of the companies identified in the study.

This distinction matters. An AI model provider, a company developing a custom AI solution, and a supplier offering an AI-powered customer service platform may have very different relationships with their customers. They may process different types of information, depend on different technologies, and require different levels of access to customer systems.

Understanding what an AI company actually provides is therefore an important first step in understanding the cyber risks associated with using its products or services.

### Where AI Is Being Built, and for What

The global AI ecosystem is not developing in the same way everywhere. While AI companies can be found across a wide range of countries, the technologies and applications they focus on vary considerably between major regions.

The United States accounts for 39.7% of the companies in the study, followed by Europe at 25.0%, India at 7.2%, China at 6.7%, and Canada at 3.6%. Taiwan, which accounts for 1.7%, is considered separately from China.

The more interesting finding is what they are building.

The United States and Europe show a strong focus on AI for everyday business operations. Nearly one-third of US AI companies (32.5%) develop applications for activities such as customer service, sales, marketing, and workplace productivity. Europe shows a similar concentration at 33.4%.

India stands out for AI development and implementation. This is its largest category, at 35.2%, followed by everyday business applications at 29.6%. Canada is more evenly divided between business applications, at 29.3%, and development and implementation, at 28.4%.

China presents a notably different picture.

While business applications dominate the AI company profiles of the United States and Europe, the Chinese companies in Black Kite's research show a much stronger concentration in foundational AI technologies and industrial applications.

Approximately 22.5% of the Chinese AI companies develop the underlying technologies that power AI, including models, computing infrastructure, and data services. That is nearly twice the corresponding share in the United States (11.3%).

The difference becomes particularly interesting when looking at the technologies within this category.

Computing and infrastructure specialists account for 10.7% of the Chinese AI companies in the study, compared with 1.7% in the United States. In absolute terms, the study includes 129 computing-infrastructure companies in China and 119 in the United States, even though the US group is six times larger. Model and platform developers represent more similar shares: 9.2% in China and 8.7% in the US. The larger difference within foundational AI is therefore in computing infrastructure, rather than in the share of companies developing models and platforms.

Another major difference appears in industrial applications. Among Chinese AI companies, 22.7% focus on industries connected to the physical economy, compared with just 5.3% in the United States.

Manufacturing and industrial applications account for 10.9% of the Chinese AI companies in the study, compared with 1.1% in the United States. Transportation and automotive applications represent 6.9% and 0.7%, respectively.

These results reveal different areas of concentration within the AI ecosystems identified by the research. Business applications represent a larger share of the US group, while computing infrastructure, manufacturing, and transportation-related AI represent larger shares of the China region.

For organizations evaluating AI suppliers, these differences are more than a geographic observation.

An AI company providing a customer service application, a company developing AI systems for manufacturers, and a provider of AI computing infrastructure occupy very different positions in the technology supply chain.

Their cybersecurity risks may therefore involve different assets, dependencies, and forms of customer access.

These distinctions matter more as AI products and services become part of increasingly complex technology supply chains.

Capital tells the same story from another angle. Funding is disclosed for roughly one in four companies in the study, 4,686 in all, and those disclosures total $632 billion. More than four-fifths of it sits with companies building models, computing infrastructure, and data, a group that makes up one in ten AI companies; three of them, OpenAI, Anthropic, and xAI, account for two-thirds of the total on their own. The rest of the ecosystem, the application and integration companies most organizations actually contract with, is built on a median of about $2 million in disclosed funding.

The country where an AI company is headquartered is only one part of that picture. The more important questions are what the supplier builds, which technologies it depends on, and what information or systems its customers entrust to it.

### One-Third of the Ecosystem Has 10 or Fewer Visible Assets

For 33.2% of the AI companies in the study (6,032 of 18,160), Black Kite can observe 10 or fewer externally visible assets: domains, subdomains, and IP addresses combined. The typical AI company has just under 20. The median is 18 assets in every region, and only a thin tail of companies reaches into the thousands.

The pattern is consistent across regions. The share with 10 or fewer assets runs from 29.3% in Taiwan to 38.9% in India, and the six activity groups are spread similarly in each. There is also no sharp line at 10 assets. Footprints form a continuum, so a company with 11 assets has little more to observe than one with 9. The threshold is a convenient cut, not a separate class of company.

> In every region, the median AI company has 15 to 20 externally visible assets, about a third have ten or fewer, and the six activity groups spread similarly.

Footprint doesn’t explain the regional differences. Because the typical footprint is alike across regions, it does not by itself explain the regional differences in security findings. The US and China, for example, both have a median of 19 assets, and 32.6% and 30.9% of their companies, respectively, have 10 or fewer. Yet critical vulnerabilities appear at 54.5% of China’s AI companies against 28.7% of the US companies, a gap the next sections examine.

At a small company, a short list of findings says less. Findings can only appear where there is something to observe, so at a company with few visible assets, a short list of findings, or none, says less than the same result would at a larger one. That doesn’t mean the company is secure, and it doesn’t mean it isn’t. It means less of it can be seen.

A footprint isn’t fixed. As a company adds products, domains, and infrastructure, what can be observed changes, and so do the findings. Continuous monitoring picks up that change as it happens, while a point-in-time review captures only the footprint that existed on the day it was done. That makes it practical to adopt an AI vendor now and keep watching as its footprint develops, instead of waiting for more evidence before deciding.

How findings change with company size, age, and funding is covered in the appendix.

> **NEXT — 03 UNPATCHED AND EXPLOITED: KNOWN WEAKNESSES ATTACKERS ALREADY USE:** Knowing who builds AI is the starting point. The next question is how well those companies protect themselves. Black Kite measured the first layer, the AI company itself, from the outside.

---

## 03 Unpatched and Exploited: Known Weaknesses Attackers Already Use

**LAYER 1: THE AI COMPANY**

One of the clearest questions about an AI supplier is whether critical weaknesses in its internet-facing systems remain unresolved. Depending on the vulnerability, attackers may be able to access sensitive information, execute unauthorized code, or disrupt services that customers rely on.

Black Kite identified at least one critical unpatched vulnerability at 34.2% of the AI companies in the study.

A vulnerability is counted as critical when an internet-facing system, whether an application, an operating system, or a network device such as a router or firewall, is observed running a software version with publicly disclosed, critical-severity vulnerabilities that remain unpatched. The flaws in this category typically allow remote code execution, denial of service, or data theft. Black Kite does not test exploitation; the findings describe potential exposure identified from the outside.

A smaller group carries a particularly important category of security weakness: vulnerabilities that attackers have already exploited in real-world attacks.

The U.S. Cybersecurity and Infrastructure Security Agency (CISA) maintains the Known Exploited Vulnerabilities (KEV) catalog, a list of software vulnerabilities with confirmed evidence of exploitation.

Black Kite identified at least one vulnerability from CISA’s Known Exploited Vulnerabilities catalog at 9.8% of the AI companies in the study, one in ten.

This distinction matters. These are vulnerabilities with a documented history of exploitation, giving third-party cyber risk teams concrete reasons to prioritize remediation.

### A Few Known Vulnerabilities Account for Much of the Exposure

Known-exploited vulnerability exposure is heavily concentrated.

> Just ten vulnerabilities account for about nine in ten recorded company-vulnerability matches.

A relatively small set of widely known weaknesses therefore contributes to a large share of the observed exposure.

One example is HTTP/2 Rapid Reset, a vulnerability that can be used to overwhelm services and disrupt their availability. Because the attack only works where HTTP/2 is enabled, Black Kite did not rely on software versions alone and counted the vulnerability only where a direct check of the company’s internet-facing systems confirmed the precondition. On that basis it was present at 963 AI companies, 5.3% of the study and 54% of the 1,771 companies with a known exploited vulnerability. The second most common is CVE-2024-38475, a 2024 flaw in the Apache HTTP Server, found at 703 AI companies; unlike Rapid Reset, it can expose files and data on the affected server.

Many of these vulnerabilities are publicly documented and have available fixes. This gives a practical starting point: ask suppliers about specific security issues, verify remediation plans, and determine whether the affected services are important to business operations.

### As this report went to press: PHP2Shell

On October 21, 2026, the PHP project released fixes for two critical flaws in the PHP runtime itself, CVE-2026-109618 and CVE-2026-109619, known together as PHP2Shell. Both allow unauthenticated remote code execution on affected web servers; exploitation attempts were observed before public disclosure, and proof-of-concept code circulated within hours.

In the week after the fixes, Black Kite’s scans flagged affected PHP versions on the internet-facing systems of 939 AI companies in this study, 5.2%, with the highest shares in Taiwan (9.9%) and China (8.6%) and the lowest in the United States (3.4%).

None of these companies chose PHP as an AI decision; it sits underneath their websites, APIs, and admin panels. That is what concentration risk looks like in practice: a component nobody lists as part of the AI product becomes everybody’s emergency on the same day.

The flag is based on software versions and describes potential exposure, and it is exactly the kind of signal a third-party cyber risk program should act on the week it appears.

### One Known Vulnerability Can Still Be a Major Problem

The number of vulnerabilities found at a supplier does not necessarily tell the full story about the risk it creates for customers.

About 84% of the 1,771 companies with a known exploited vulnerability had exactly one recorded KEV, while fewer than 2% had five or more. But even a single vulnerability can have serious consequences if it affects a critical system or a service handling sensitive information.

The priority is understanding what those weaknesses could allow an attacker to do, which services are affected, and how the supplier plans to address them.

### Basic Email Security Remains a Widespread Gap

Email authentication is one of the most basic layers of corporate cybersecurity. Three published records tell the world’s mail servers which messages genuinely come from a company’s domain: SPF lists the servers allowed to send mail on the domain’s behalf, DKIM adds a digital signature that proves a message was not altered in transit, and DMARC tells receiving servers what to do when a message fails those checks. Together they make it much harder for an attacker to send email that appears to come from the company, which is the starting point of most phishing and payment-fraud campaigns.

Across the AI companies in the study, Black Kite found DMARC weaknesses at 61.7%, DKIM weaknesses at 37.3%, and SPF weaknesses at 11.2%. The three records are independent, so a company may fail one while passing the others, and the share failing all three is far smaller than any single figure. The pattern is familiar: the record that is easiest to publish, SPF, is mostly in place, while the one that actually enforces a policy, DMARC, is missing or misconfigured at six in ten companies.

The scale of these findings highlights a fundamental challenge: companies developing sophisticated AI technologies can still have weaknesses in basic security protections that help safeguard employees, customers, and business partners.

> **NEXT — 04 BEYOND PATCHING: SIGNS OF MALICIOUS ACTIVITY AND STOLEN CREDENTIALS:** Unpatched systems show what attackers can reach. The next set of signals shows what may already be happening.

---

## 04 Beyond Patching: Signs of Malicious Activity and Stolen Credentials

**LAYER 1: THE AI COMPANY**

Identifying vulnerable software is only one part of understanding a supplier's cybersecurity risk. A broader assessment also considers suspicious network activity, signs of botnet involvement, and corporate login information that may have been stolen by malware.

### Botnet Infection

Black Kite identified Botnet Infection findings at 6.5% of the 18,160 AI companies in the study. These findings link IP addresses associated with the companies to sources reporting botnet activity. Botnets are networks of compromised devices used by attackers to distribute malware, send spam, and launch cyberattacks.

Such findings warrant investigation into potentially malicious activity involving a supplier's infrastructure, although an IP reputation match alone does not confirm that the company experienced a compromise.

The two findings also overlap: of the 1,771 AI companies with a known exploited vulnerability, 14.7% (260 companies) also had Botnet Infection findings, meaning the same supplier shows both an exploitable weakness and infrastructure already associated with malicious activity.

This overlap matters. These suppliers present two different security concerns: a vulnerability with a documented history of exploitation and network infrastructure associated with botnet activity. Their coexistence gives security teams a stronger reason to investigate the affected supplier and determine whether the findings involve business-critical systems.

### Unusual network behavior

Black Kite identified unusual network activity at 44.3% of the AI companies in the study. Every organization’s network has a normal rhythm: the systems it talks to, the volume of data it moves, and the ports it uses. Black Kite analyzes network traffic records (NetFlow) to establish that baseline for each company and flags significant departures from it, such as connections to high-risk or never-before-seen addresses, sudden spikes in outbound data, or traffic on unexpected ports. These are the patterns that typically accompany data theft or communication with attacker-controlled servers, which is why they deserve investigation even when no vulnerability has been found.

### Stolen credentials

Information-stealing malware can collect saved usernames, passwords, and other login details from infected computers. Those records may later become available to criminals, creating opportunities for unauthorized account access.

Corporate login information associated with 6.8% of the AI companies in the study appeared in records collected by information-stealing malware. These included credentials related to company services and third-party business applications such as cloud platforms and collaboration tools.

For customers, the concern extends beyond the AI supplier's own systems. Corporate credentials may also provide access to cloud platforms, development environments, collaboration tools, and other services supporting the AI product.

If stolen credentials remain valid and are misused, an attacker may be able to reach systems or information that the supplier uses to serve its customers. This creates a potential path for an incident originating at the supplier to affect organizations that depend on its services.

For a customer evaluating an AI supplier, these results broaden the question beyond whether the supplier patches. They point to whether it notices when something goes wrong, protects its people’s credentials, and would tell its customers.

### Three in Ten AI Companies Reach the Critical Ransomware Susceptibility Threshold

Vulnerabilities, botnet findings, and exposed credentials rarely appear alone. The Ransomware Susceptibility Index® (RSI®) combines them into a single view of how exposed a supplier is to ransomware.

Ransomware does not skip AI companies. In February 2026, Straive, a Singapore-based provider of AI data and content services, appeared on the Qilin ransomware leak site. Black Kite’s Ransomware Susceptibility Index (RSI) for the company had sat above the critical threshold since November 2025, three months before the listing, and rose to nearly 0.9 after it.

RSI measures the externally visible conditions that put a company on ransomware groups’ radar: exploitable vulnerabilities, exposed remote access, stolen credentials, botnet activity, and misconfigurations, weighted by real-world exploitability. It runs from 0.0 to 1.0. In Black Kite’s analysis of ransomware victims between April 2025 and March 2026, 41% of companies with an RSI above 0.8 were attacked, 5.1% of those between 0.4 and 0.6, and 0.14% of those below 0.2: a company in the top band was 291 times more likely to be hit than one in the bottom band.

Across the AI companies in this study, 29.7% scored at or above 0.4, and 11.5% at or above 0.6. The distribution below shows where the population sits: most companies cluster between 0.2 and 0.4, a long tail reaches into the bands where attack rates climb steeply.

Is that better or worse than the industries that buy AI? Black Kite’s assessments of manufacturing, healthcare, and IT vendors put 37% to 39% at or above the threshold. The AI average looks lower only because thousands of very small AI companies have almost no visible infrastructure. Among AI companies with a visible footprint, 37.8% were at or above 0.4, the same level as those industries. At the high end AI companies stand apart: 11.5% scored 0.6 or above, against 4.6% to 10.3% in the reference groups.

This identifies a group of suppliers that warrants closer attention, particularly when their services process sensitive customer information or support critical business operations.

### Security Findings Differ by What AI Companies Build

The roles described earlier in this report do not carry the same security profile. For the most visible weakness, the picture is flat: critical unpatched vulnerabilities appeared at roughly one in three companies in every group, from model and infrastructure developers (36.2%) to companies building everyday business applications (35.2%) and industrial AI (38.1%). The weakness is not concentrated in one corner of the ecosystem. The only group below that level is content, entertainment, and consumer AI, at 25.0%, which also has the largest share of companies with a small external footprint.

Stolen credentials tell a different story, and it follows the supplier’s role. Infostealer-related findings were most common among companies that develop and implement AI for other organizations (10.0%), nearly three times the rate among consumer-facing AI companies (3.6%) and well above the rate among model and infrastructure developers (6.0%). Looking at specific activities, cloud solution providers (19.9%), data and labeling companies (13.9%), and customer service platforms (11.5%) recorded the highest rates in the study, while model and platform developers recorded one of the lowest (4.1%). The pattern holds when companies with a small external footprint are excluded.

The activities with the highest infostealer exposure are the ones whose work takes them deepest into customer environments: integrators, cloud providers, data handlers, and platforms that process customer conversations. The same group also had the highest share at or above the critical ransomware susceptibility threshold (32.9%). For a third-party cyber risk program, this is the practical conclusion of the classification: the supplier's role helps identify which security weaknesses deserve closer attention.

### Security Findings Also Differ by Region

Geographic differences extend beyond the technologies companies develop. Black Kite also identified different cybersecurity profiles across the major AI regions.

China’s AI companies had nearly twice the US rate of critical unpatched vulnerabilities: 54.5% of China's AI companies, compared with 28.7% of US AI companies. The share reaching Black Kite’s critical ransomware susceptibility threshold was also approximately twice as high, at 48.5% versus 24.3%.

Known exploited vulnerabilities are spread more evenly. They appeared at 8.6% of China’s AI companies and 8.2% of US AI companies, with Europe at 9.4% and India highest at 12.6%, mostly because of Rapid Reset. Excluding that vulnerability, the regions sit within a narrow band: 5.3% in China, 4.4% in the US, 5.6% in Europe and India.

The results do not point in the same direction across every measure. Botnet Infection findings were similar across regions, from 4.6% in India to 7.5% in the United States, with China at 6.1%. These signals should be read alongside the other findings rather than treated as a standalone ranking.

India stands out for exposed corporate credentials. Infostealer-related findings appeared at 12.5% of Indian AI companies, compared with 5.4% in the United States. Critical vulnerabilities were present at 38.4%, and 33.4% reached the critical ransomware susceptibility threshold.

Europe and Canada had critical vulnerability rates of 33.8% and 30.4%, respectively. Their shares at or above the ransomware threshold were 29.6% and 27.6%. Taiwan, analyzed separately from China, recorded 44.9% for critical vulnerabilities and 40.5% for the ransomware threshold.

Footprint and ransomware susceptibility move together in every region, but not at the same pace. In the United States the median RSI stays below the threshold even among companies with thousands of assets; in China and India it crosses 0.4 once a company has more than about 30 visible assets.

These comparisons identify the security conditions that deserve attention within different supplier populations. The final decision should still reflect the individual supplier’s security posture, business role, dependencies, and access to customer systems.

> **NEXT — 05 SECURITY FINDINGS AMONG THE FORBES AI 50:** Do the best-known names look different? Black Kite tested 50 of them.

---

## 05 Security Findings Among the Forbes AI 50

**LAYER 1: THE AI COMPANY**

Cybersecurity exposure is not limited to emerging or lesser-known AI companies. Black Kite separately assessed 50 companies from the Forbes AI 50 list to examine security findings among some of the industry's most recognized names.

Black Kite identified critical unpatched vulnerabilities at 52% of Forbes AI 50 companies, known-exploited vulnerabilities at 26%, and Botnet Infection findings at 34%. Infostealer records contained corporate login information associated with 28%.

Email authentication findings were less common in this cohort: 10% had DMARC-related findings, 4% had DKIM-related findings, and none had SPF-related findings.

The results challenge the assumption that market recognition is a substitute for security assessment. Critical vulnerabilities appeared at 52% of Forbes AI 50 companies, compared with 34.2% of the broader AI population. Infostealer-related exposure was also more frequently observed, at 28% versus 6.8%.

Larger or more visible digital footprints can create more opportunities for external findings to be detected. What the results demonstrate is that a supplier's reputation cannot replace an assessment of its actual cybersecurity exposure.

The Forbes AI 50 run far larger infrastructures, a median of 220 externally visible assets against 18 across the study, yet their ransomware susceptibility is spread much like the ecosystem’s: 16 of the 50 sit at or above the critical threshold.

> **NEXT — 06 BEHIND EVERY AI SUPPLIER IS A SUPPLY CHAIN OF ITS OWN:** A supplier's own security is only the first layer. Behind every AI company sits a supply chain of its own: the models, workflow tools, and packages its product is built on. A weakness there reaches the supplier, and through the supplier, you.

---

## 06 Behind Every AI Supplier Is a Supply Chain of Its Own

**LAYER 2: THE COMPONENTS**

An AI product is assembled largely from parts the vendor did not build: workflow platforms, model-routing tools, databases, software libraries, and pre-trained models. NIST’s generative AI profile describes value chains that “involve many third-party components such as procured datasets, pre-trained models, and software libraries”. Each of those components is a supplier of the vendor, and through the vendor a supplier of its customers. Even a model file is a security object: in common machine learning formats, loading a model can execute code it carries, which is why joint guidance from the cybersecurity agencies of seven countries treats serialized model files as a supply-chain risk.

This supply chain exposure is not just a theoretical concern. Black Kite's research identified security findings associated with AI workflow platforms and model-routing tools across multiple companies.

The examples below connect these findings with vulnerabilities documented by CISA and a real-world software supply chain attack. Together, they show why assessing an AI supplier requires looking beyond the company's own infrastructure to the technologies its products depend on.

### When Common AI Tools Become Shared Security Weaknesses

CISA’s KEV catalog also lists flaws in software built for AI work, and those flaws sit at AI companies in this population. They are recent, and the tools they affect hold the connections an AI product uses to reach other systems.

The largest group concerns n8n, a workflow automation platform widely used to build AI agents and to connect models to business systems. Black Kite identified CVE-2025-68613 at 93 AI companies. The vulnerability affects n8n’s workflow expression evaluation and can allow unauthorized code execution.

What makes n8n relevant to a customer is what it holds. A workflow platform stores the credentials its workflows use to reach other services, so control of the platform reaches those services as well. In January 2026, Endor Labs found malicious packages posing as n8n integrations that used this position to steal stored OAuth tokens, and its researchers noted that such add-ons run “with the same level of access as n8n itself”.

Langflow, a visual builder for AI agents and retrieval workflows, shows how such a tool accumulates exposure when it falls behind. CISA’s catalog lists Langflow vulnerabilities as exploited and records the first of them as used in ransomware campaigns. Langflow-related findings appeared at five AI companies, four of which carry both KEV-listed Langflow vulnerabilities, CVE-2025-3248 and CVE-2025-34291.

LiteLLM-related FocusTags® appeared at seven AI companies. The open-source model-routing tool became the source of a supply-chain incident when malicious releases in March 2026 introduced credential-harvesting code into environments that installed them.

Across n8n, Langflow, and LiteLLM, Black Kite identified 105 distinct AI companies with related findings. Their importance lies in the role these components can play: connecting AI applications to workflows, credentials, and other services.

These technologies serve different purposes, but they share an important characteristic: they can sit between AI applications and other software services, often handling credentials, workflows, or access to external systems.

This creates a security consideration that goes beyond the supplier's own infrastructure. The components used to build an AI product can introduce risks that are difficult to recognize by assessing the supplier's internet-facing systems alone.

### Reuse makes one component everybody’s component

The parts are drawn from a shallow pool. A 2025 study traced the components behind 3,859 AI applications and found that of the 109,211 models involved, 98,436, or 90.1%, could be traced back to just 161 core models. The software beneath the applications showed the same concentration, with 49% of them depending on libraries that carry known vulnerabilities.

> Of the 109,211 models behind 3,859 AI applications, 90.1% traced back to just 161 core models.
>
> — _2025 study of AI application supply chains, arXiv_

A related pattern of recurring exposure appears in Black Kite’s findings. The AI-tool examples show how a component-level weakness can recur across suppliers. At the general infrastructure layer, HTTP/2 Rapid Reset was confirmed at 963 AI companies, 5.3% of the study, after a direct check of the affected systems.

The PHP2Shell flaws disclosed as this report went to press, found at 939 AI companies within a week, are the latest example.

That concentration is what turns a component problem into a supply chain problem. Five AI companies in a supplier register may look independent while resting on the same few base models and the same handful of packages. If a shared component is compromised, several otherwise independent suppliers may be exposed to the same incident, potentially creating a common point of failure across AI products that customers purchased and assessed separately.

Third-party cyber risk programs already have a name for this. Concentration risk is what a program is managing when many of its suppliers run on one cloud platform or clear through one payment processor, and it is managed by knowing where the concentration sits. In an AI supply chain it sits in components, one level below what a supplier register records, which is why a program can hold an accurate vendor inventory and still not know that several of its tools fail together. The case below follows that sequence from one compromised package to an AI vendor and on to that vendor’s customers, in the space of days.

### Case Study: LiteLLM and Mercor: Forty minutes on a package repository

In March 2026, attackers published malicious versions of LiteLLM, an open source tool widely used to route application requests to different language models, to PyPI, the Python package repository. The malicious code harvested credentials from the environments that installed it.

One of those environments belonged to Mercor, a company that supplies AI training data and handles the data sets and workflows of model developers. Mercor disclosed the breach on March 31 and said it was “the result of a hack of the open source tool LiteLLM”, which had “harbored credential harvesting malware” for 40 minutes. That figure is how long the compromised package was available for download, not the length of the intrusion: the credentials taken in that window were then used to reach further systems and accounts.

Mercor’s investigation, conducted with Google’s Mandiant and Latacora, concluded in June 2026. The company reported that sensitive information belonging to “a very limited subset” of its nearly five million experts was affected, that the impact on customer information was limited because many customers operate on their own platforms, and that no employee data was affected. Its remediation included auditing all third-party dependencies, rotating credentials across cloud, GitHub, and SaaS systems, and adding managed detection and response: the controls a customer should ask an AI supplier about before an incident rather than after one.

The important lesson is how the incident moved through the supply chain. Mercor's customers did not choose the compromised LiteLLM package themselves. The security risk entered through software used by their supplier.

This raises a practical question for organizations adopting AI services: does the supplier know which software components its product depends on, and can it respond quickly when one of those components becomes a security problem?

1. **THE COMPONENT**: Malicious LiteLLM package on PyPI — March 2026. Downloadable for 40 minutes.
2. **THE SUPPLIER**: Mercor installs it. Credentials harvested and used to reach further systems. — Disclosed March 31.
3. **THE CUSTOMERS**: Data belonging to a limited subset of Mercor’s experts affected. — Investigation closed June 25.

Mercor’s customers did not choose the compromised package. The risk arrived through software their supplier used.

> **NEXT — 07 MCP: THE CONNECTOR THAT TURNS AN AI TOOL INTO AN ACCESS PATH:** Components determine what a supplier is built from. Integrations determine what it can reach. When an AI product connects to your systems, the access it holds becomes part of your attack surface.

---

## 07 MCP: The Connector That Turns an AI Tool Into an Access Path

**LAYER 3: THE INTEGRATIONS**

AI applications are increasingly moving beyond generating answers to interacting directly with business systems. They can retrieve documents, query databases, update records, and perform actions through connected tools.

The Model Context Protocol (MCP), introduced in late 2024, provides a standardized way for AI applications to connect to external tools and data sources. An MCP server can expose functions that allow an AI application to interact with services such as databases, file repositories, development environments, or business platforms.

This introduces a different dimension of cybersecurity risk. When an AI application can act on external systems, the security of those connections becomes just as important as the security of the AI application itself.

A vulnerable MCP component may expose information or functionality available through its connections. If it operates with powerful permissions, the consequences can extend beyond the AI application to the business systems it interacts with.

Research into the rapidly growing MCP ecosystem has revealed significant security concerns.

A 2025 academic study examined 8,060 MCP server projects across six marketplaces and found that 11.2% contained code potentially invoking security-sensitive APIs. The researchers also identified uneven maintenance practices and widespread reuse of software dependencies.

By May 2026, Censys had identified more than 21,000 internet-accessible MCP server instances. A separate study published in July 2026 dynamically audited 414 internet-facing MCP servers and found that 91.8% lacked OAuth authentication.

These findings illustrate how quickly AI-connected infrastructure is expanding and why authentication, access controls, and the security of connected tools deserve attention.

The analysis covers publicly discoverable MCP-related software and services, including published repositories, packages, and hosted components. These entries are associated with company domains but do not necessarily represent live production deployments. Private MCP deployments inside company environments are outside the scope of this analysis.

### What the scan results show

Black Kite's separate analysis covered 1,732 security findings across 305 publicly discoverable MCP server entries attributed to 179 AI companies. Of those findings, 48.8% were rated High or Critical. Critical findings accounted for 4.4%, High for 44.3%, Medium for 47.4%, and Low for 3.8%.

Among Critical findings, 51.9% involved code injection, 35.1% command injection, and 13.0% data exfiltration. Together, code and command injection represented 87.0% of Critical findings.

Code and command injection vulnerabilities may allow attackers to execute unauthorized instructions or commands, while data exfiltration weaknesses may expose information accessible through the affected component.

For organizations using AI applications connected to internal systems, these findings highlight the importance of securing the software that enables those connections. When a vulnerable component has access to sensitive data, customer environments, or operational systems, successful exploitation could have consequences beyond the AI application itself.

Separately, Black Kite's platform identified publicly accessible MCP servers at four AI companies. This measures publicly reachable services and is distinct from the vulnerability analysis of MCP-related software.

### MCP Findings in the Forbes AI 50

Publicly discoverable MCP-related entries were associated with 34% of the Forbes AI 50 company domains. Entries associated with 32% of the cohort had at least one vulnerability finding.

The latest scans of these entries contained 201 findings. Within this separate MCP analysis, 45.8% of the 201 findings were rated High and 0.5% Critical. Medium-severity findings accounted for roughly half, and Low-severity findings for 5.0%. The Critical finding involved code injection.

These results extend the Forbes AI 50 assessment beyond traditional internet-facing infrastructure and into the software components that can connect AI applications to external tools and business data. The potential impact of a vulnerability depends on how the affected component is deployed and what systems it can access.

These results are reported separately from the broader MCP analysis.

### Case Study: Salesloft Drift: An AI chat tool with standing access to Salesforce

The Salesloft Drift incident predates broad MCP adoption, but it shows what standing integration access can do once it is compromised.

Drift, an AI chat tool that Salesloft offered to sales and marketing teams, connected to its customers’ Salesforce environments through OAuth tokens, the standing credentials that let an integration act on a customer’s data without a new login.

Between August 8 and 18, 2025, a threat actor used stolen Drift tokens to export data from the Salesforce environments of companies that had integrated the tool. According to Black Kite’s analysis of the incident, the attackers had accessed Salesloft’s GitHub account between March and June 2025 and reached Drift’s cloud environment, where they obtained the tokens. In the exported data they searched for further credentials, including Amazon Web Services access keys, passwords and Snowflake-related tokens.

The campaign reached far beyond one vendor. Google estimated that more than 700 companies may have been attacked, and Cloudflare, Zscaler and Palo Alto Networks were among those that confirmed exposure. Salesloft and Salesforce revoked all active Drift tokens on August 20, and Salesforce removed the app from its marketplace while the investigation ran.

The Salesloft Drift incident illustrates a challenge for third-party cyber risk teams: organizations can grant integration access to business systems without fully understanding how that access could be misused if the integration is compromised.

When evaluating an AI supplier, customers need to understand which systems the product connects to, what information it can access, what actions it can perform, and how quickly those permissions can be restricted or revoked.

1. **THE SUPPLIER**: Attackers reach Salesloft’s GitHub and Drift’s cloud environment. — March to June 2025.
2. **THE INTEGRATION**: Drift’s OAuth tokens stolen. Standing access to customer Salesforce data. — August 8 to 18. Tokens revoked August 20.
3. **THE CUSTOMER SYSTEMS**: Data exported from Salesforce environments. More than 700 companies possibly affected.

No external scan of Salesloft would have shown a customer that Drift held standing access to its Salesforce data.

> **NEXT — 08 WHAT ORGANIZATIONS SHOULD DO NEXT:** Across all three layers the pattern is the same: the risk sits with a supplier you chose, in components you did not, behind access you granted. Six actions address each layer.

---

## 08 What Organizations Should Do Next

Managing AI supply chain risk takes more than a single cyber rating or a one-time vendor assessment.

The findings in this report reveal several distinct challenges: critical vulnerabilities across AI suppliers, signs of malicious activity, stolen corporate credentials, shared software dependencies, and integrations that can provide access to customer systems.

These risks require different responses. Some can be identified and monitored through external cybersecurity intelligence. Others require direct engagement with suppliers to understand the technologies they use, the information they process, and the access their products receive.

The following six actions connect Black Kite’s research findings to practical steps organizations can take to identify, prioritize, and reduce AI supply chain risk.

**LAYER 1: THE AI COMPANY**

### 01 Identify AI Suppliers and Understand Their Role

> 33.2% of AI companies have a limited publicly visible digital presence.

- Flag every supplier that provides AI capability, including AI features built into products not marketed as AI services.
- Record what each one does: what the product does, what information it processes, which business operations depend on it, and whether it reaches into your systems.
- Sort suppliers by role before you assess them. A model provider, a company building custom AI for you, and a packaged AI application carry different risks and warrant different questions.
- Where a supplier’s external footprint is small, pair observable findings with direct assessment and security documentation.

**WHERE BLACK KITE HELPS**

Continuous external visibility into the cybersecurity posture of every supplier in your vendor ecosystem. For suppliers with little observable infrastructure, that external view is a starting point rather than a complete picture, and direct assessment fills the gap.

### 02 Turn Known Vulnerabilities Into Remediation Actions

> 34.2% of AI companies have a critical unpatched vulnerability. 9.8% carry at least one listed in CISA’s Known Exploited Vulnerabilities catalog.

- Start with KEV-listed vulnerabilities. These have a documented history of exploitation, which makes them the easiest findings to prioritize and the hardest for a supplier to deprioritize.
- Identify the affected assets and determine whether they support services your business depends on.
- Ask the supplier for a remediation date, not an acknowledgment.
- Track each finding to confirmed remediation rather than to first response.

**WHERE BLACK KITE HELPS**

Continuous monitoring and FocusTags® identify which suppliers are exposed to specific vulnerabilities and emerging threats. Through The Bridge®, you can raise a finding with the supplier directly and follow remediation to close.

### 03 Prioritize Suppliers by Ransomware Exposure and Business Impact

> 29.7% of AI companies reach or exceed the critical ransomware susceptibility threshold.

- Measure each AI supplier against the critical threshold to identify the group that warrants closer attention.
- Cross that

---

**Conversion Note (Incomplete Source Text):** The raw extracted content provided in the prompt cuts off mid-sentence at `"Cross that"` on page 43 inside Section 08, Action 03. Consequently, the remainder of Section 08 (including Actions 04–06), Section 09 (Methodology, p. 47), Section 10 (FAQ, p. 49), and Section 11 (Appendix, p. 53) listed in the report's Table of Contents were not present in the provided source text and cannot be converted without the remaining pages.

---

list with business context: which suppliers support essential operations, and which
process sensitive information.
Escalate the overlap first. A supplier with elevated susceptibility and a critical business role is a
different problem from one with the same security profile and limited impact.
Reassess after remediation. Susceptibility changes as a supplier’s exposure changes.
2026 AI SUPPLY CHAIN REPORT 43

WHERE BLACK KITE HELPS
The Ransomware Susceptibility Index® evaluates the weaknesses commonly associated with
ransomware attacks, including vulnerable internet-facing systems, exposed remote-access
services, and compromised credentials. Because it updates continuously, the priority list
reflects a supplier’s current posture rather than its posture on the day it was last assessed.
04 Investigate Suspicious Activity and Stolen Credentials
44.3% of AI companies showed unusual network behavior. 6.5% had Botnet
Infection findings. Corporate login information was associated with 6.8%.
Treat these findings as questions for the supplier, not conclusions about it. An IP reputation
match does not confirm a compromise.
Ask four things: has the activity been investigated, were affected credentials rotated, were
customer-facing services involved, and what changed afterward.
Prioritize suppliers carrying more than one signal. Among the 1,771 AI companies with a known
exploited vulnerability, 14.7% also had Botnet Infection findings.
For credential findings, establish whether the exposed logins relate to systems that support the
service you buy, including cloud platforms, development environments, and collaboration tools.
WHERE BLACK KITE HELPS
Continuous monitoring and threat intelligence surface these signals across your monitored
suppliers. When a finding appears, that evidence is what initiates a targeted review rather than a
scheduled one.
LAYER 2: THE COMPONENTS
05 Identify Shared Dependencies Behind AI Products
105 AI companies carried security findings tied to n8n, Langflow, or LiteLLM.
2026 AI SUPPLY CHAIN REPORT 44

Ask every AI supplier which components its product depends on: models, software libraries,
workflow platforms, and cloud infrastructure.
Map those components across your suppliers to find where several depend on the same thing.
Suppliers that look independent in a vendor register often are not one level down.
Ask how the supplier learns that a component has been compromised, and how quickly it can
respond when one is.
Manage shared components as concentration risk, the same way you already manage several
critical vendors running on one cloud platform.
WHERE BLACK KITE HELPS
FocusTags provide vendor-specific intelligence about significant technology vulnerabilities and
threat campaigns. Supply chain visibility extends that view into supplier relationships and
shared dependencies, so the components sitting beneath several suppliers become visible
before an incident makes them visible.
LAYER 3: THE INTEGRATIONS
06 Understand and Limit What AI Tools Can Access
48.8% of recorded MCP security findings were rated High or Critical. Among
Critical findings, 87.0% involved code or command injection.
Inventory every system each AI product connects to, what information it can reach, and what
actions it can perform.
Apply least privilege to integration permissions, and grant standing access only where the
product cannot work without it.
Ask whether the product runs MCP servers, how those connections are authenticated, and what
they can reach.
Establish how quickly access can be revoked, and confirm the procedure works before you
need it.
Review integration permissions on a schedule. Access granted at onboarding tends to outlive
the reason it was granted.
WHERE BLACK KITE HELPS
External cybersecurity intelligence identifies observable exposures associated with your
suppliers and their publicly accessible services. The permissions granted to integrations inside
your own environment sit outside any external view, so those remain yours to review and
control directly.
2026 AI SUPPLY CHAIN REPORT 45

IT’S TIME TO MANAGE
AI SUPPLY CHAIN RISK
AI innovation should not come at the expense of supply chain
visibility. Understand the suppliers, technologies, and connections
behind AI to manage the risks they introduce.
Black Kite shows you which ones they are, what they’re exposed to,
and when that changes.
BOOK A DEMO
09 METHODOLOGY
NEXT
Discover the methodology of this report.
2026 AI SUPPLY CHAIN REPORT 46

09
METHODOLOGY
Black Kite built the study population from a widely used commercial company database. A
company was included when its category metadata identified it as an AI company or referenced AI
technologies, including generative AI, machine learning, deep learning, neural networks, natural
language processing, computer vision, large language models, AI infrastructure, and chatbots. Each
candidate was then reviewed against its business description and public website to confirm that AI
is central to its products or services; companies that only use AI incidentally were excluded.
Black Kite assessed the external cybersecurity posture of 18,160 AI companies and examined their
primary business activities and geographic distribution. AI activity was determined through
business and technology classifications and a review of company products and services. Activities
are presented in six broad groups, with a small unclassified category.
Geographic comparisons use recorded headquarters locations. Europe is defined geographically
and includes the EU-27, the United Kingdom, Switzerland, Norway, and the rest of the continent,
excluding Russia and Türkiye. Taiwan is considered separate from China. Company-level findings
are reported as percentages, with each company counted once per category. Country and regional
percentages refer to the companies within the relevant geographic group; different security
categories may overlap.
Company size, founding year, and funding information come from the same company database
used to build the study population; size is available for 86% of companies, founding year for 88%,
and disclosed funding for 26%.
Industry comparisons of ransomware susceptibility are based on Black Kite assessments of four
reference groups: 632 manufacturing vendors, 735 healthcare vendors, 2,690 IT vendors, and
10,000 finance vendors.
2026 AI SUPPLY CHAIN REPORT 47

The assessment covers critical vulnerabilities, CISA Known Exploited Vulnerabilities, email
authentication, Botnet Infection, unusual network activity, corporate credentials found in
information-stealing malware records, and ransomware susceptibility. Critical vulnerabilities are
identified by matching the observed versions of internet-facing software, operating systems, and
network devices against publicly disclosed, critical-severity CVEs. Credential findings include
company services and third-party business applications. All assessments were conducted
externally, without access to company systems, using only publicly observable information.
Unusual network behavior is identified from NetFlow traffic records compared against each
company's own historical baseline. Every vulnerability reported here is a potential exposure
identified from the outside; the research did not test exploitation, and the findings are not, by
themselves, confirmation of a successful attack.
Rapid Reset (CVE-2023-44487) is counted only where a direct check of internet-facing systems
confirmed that HTTP/2 was enabled.
MCP results come from a separate dataset of publicly discoverable repositories, packages, and
hosted components. MCP severity percentages describe recorded findings rather than companies.
Domain attribution does not establish production deployment, and private MCP environments are
outside the analysis. Forbes AI 50 results describe a separate supplementary cohort.
Company security observations draw on Black Kite platform data from September and October
2026. KEV references use CISA’s catalog as of October 8, 2026.
PHP2Shell figures come from a supplementary scan completed in the week after the October 21,
2026 fixes and are based on observed PHP versions on internet-facing systems.
10 AI SUPPLY CHAIN RISK FAQS
NEXT
Frequently asked questions about AI supply chain risk.
2026 AI SUPPLY CHAIN REPORT 48

10
AI SUPPLY CHAIN RISK FAQS
What is AI supply chain risk?
AI supply chain risk refers to the cybersecurity exposure organizations inherit through AI suppliers
and the technologies those suppliers depend on, including models, software libraries, cloud
infrastructure, and integrations with business systems.
A weakness in any of these components can affect organizations relying on the AI product. Black
Kite’s 2026 AI Supply Chain Report assessed more than 18,000 AI companies and found known-
exploited vulnerabilities at 9.8%.
The findings highlight why organizations must evaluate not only the AI products they adopt, but
also the suppliers and underlying technologies supporting them.
What is third-party AI risk management?
Third-party AI risk management is the part of a third-party cyber risk management (TPCRM)
program that covers suppliers whose products or services use AI. It assesses the vendor's own
security posture, the components its AI product is assembled from, and the customer systems and
data the product can reach. Most AI capability is bought rather than built: In Menlo Ventures' 2025
survey, 76% of organizational AI use cases were purchased from vendors.
How do you assess the security of an AI vendor?
An AI vendor assessment combines an external view of the vendor's security posture with
questions only the vendor can answer. From the outside, a program can measure unpatched
software, vulnerabilities on the CISA KEV catalog and missing email authentication. Black Kite
identified critical vulnerabilities at 34.2% of AI companies. From the vendor, the program needs to
learn which components the product depends on and which customer systems it connects to.
Do infostealer findings mean an AI supplier has been breached?
Not necessarily. Infostealer findings indicate that corporate login information associated with a
company has appeared in records collected by information-stealing malware.
Corporate login information associated with 6.8% of AI companies appeared in infostealer records,
including credentials related to company services and third-party business applications.
2026 AI SUPPLY CHAIN REPORT 49

The findings do not automatically establish that the supplier's own infrastructure was
compromised. However, exposed credentials can create opportunities for unauthorized access and
should be investigated, particularly when they relate to systems supporting customer services.
What questions should you ask an AI vendor?
Black Kite's findings point to five questions. Which open source tools and models does the product
depend on, and how does the vendor learn when one is compromised? Which of our systems does
the product connect to, with what permissions, and how fast can that access be revoked? Does the
product run Model Context Protocol (MCP) servers, and how are they authenticated? How quickly
are known exploited vulnerabilities patched? Where can a security researcher report a flaw?
Can a company face AI risk without using AI?
It can, through its suppliers. Vendors build AI into the products and services an organization buys,
so exposure arrives through them whether or not the organization runs AI programs of its own. In
the UK financial sector, the Bank of England and the Financial Conduct Authority found that a third
of AI use cases at 118 firms were third-party implementations, up from 17% in 2022.
What are the security risks of MCP servers?
Model Context Protocol (MCP) servers allow AI applications to interact with external tools, data
sources, and business systems. Depending on their configuration and permissions, these
connections may provide access to sensitive information or allow actions to be performed in
connected environments.
Black Kite's separate MCP analysis covered 1,732 findings across 305 MCP server entries
attributed to 179 AI companies; 48.8% of those findings were rated High or Critical. Among
Critical findings, 87.0% involved code or command injection, while 13.0% involved data exfiltration.
These percentages describe findings in MCP-related components, not the proportion of AI
companies affected.
These weaknesses demonstrate why organizations should evaluate the security of AI integrations,
the permissions they receive, and the systems they can access.
Has CVE-2025-68613 in n8n been exploited in real-world attacks?
Yes. CISA added CVE-2025-68613, a remote code execution vulnerability affecting the n8n
workflow automation platform, to its Known Exploited Vulnerabilities catalog on March 11, 2026.
The vulnerability affects n8n's workflow expression evaluation system and can allow an
authenticated attacker to execute unauthorized code under certain conditions.
Black Kite identified this vulnerability at 93 AI companies.
2026 AI SUPPLY CHAIN REPORT 50

Because n8n is widely used to automate workflows and connect business applications,
organizations should ensure affected versions are updated and review the security of integrations
and credentials managed through the platform.
What happened in the LiteLLM supply chain attack?
In March 2026, attackers published compromised versions of LiteLLM, an open-source tool used to
connect applications with language models. The malicious packages were designed to harvest
credentials from environments that installed them.
Mercor, an AI training-data company, disclosed a security incident connected to the attack. In its
completed investigation published on June 25, 2026, Mercor reported that sensitive information
relating to a very limited subset of its experts was affected, that the impact on customer
information was very limited, and that no employee data was affected.
LiteLLM-related FocusTags appeared at seven AI companies. These findings indicate potential
exposure associated with the technology, not confirmed involvement in the Mercor incident.
The case illustrates how a compromised software dependency can introduce risk into an AI
supplier's environment and potentially affect the organizations relying on its services.
What was the Salesloft Drift breach?
Between August 8 and 18, 2025, attackers used stolen OAuth tokens for Drift, an AI chat tool sold
by Salesloft, to export data from the Salesforce environments of companies that had integrated it.
Google estimated that more than 700 companies may have been targeted. For third-party cyber risk
programs, the incident showed that an AI tool's integration can hold standing access to customer
data that no external scan of the vendor reveals.
How does China's AI ecosystem differ from the United States?
China’s AI companies show a greater concentration in models, computing infrastructure, and data
services: 22.5%, compared with 11.3% in the United States. Industrial and physical-world
applications also represent a larger share, at 22.7% versus 5.3%.
The US group has a stronger concentration in everyday business applications, at 32.5%, compared
with 13.1% in China.
Security findings also differ. Critical vulnerabilities appeared at 54.5% of China’s AI companies and
28.7% of US AI companies. The shares reaching Black Kite’s critical ransomware susceptibility
threshold were 48.5% and 24.3%, respectively.
Known exploited vulnerabilities were similar in both: 8.6% of China's AI companies and 8.2% of US
AI companies, or 5.3% and 4.4% excluding HTTP/2 Rapid Reset.
2026 AI SUPPLY CHAIN REPORT 51

Is CVE-2023-44487 (HTTP/2 Rapid Reset) still a risk?
Yes. HTTP/2 Rapid Reset (CVE-2023-44487) is a denial-of-service vulnerability that attackers can
exploit to overwhelm affected services with large volumes of requests.
Black Kite counted this vulnerability only where a direct check confirmed HTTP/2 was enabled: 963
companies (5.3%), which account for 54% of the companies with a known exploited vulnerability.
The vulnerability is listed in CISA's Known Exploited Vulnerabilities catalog. Its primary concern is
service availability, making it particularly relevant when customers depend on an AI supplier for
business-critical operations.
Are AI companies affected by PHP2Shell?
Yes. PHP2Shell (CVE-2026-109618 and CVE-2026-109619) is a pair of critical flaws in the PHP
runtime disclosed on October 21, 2026, allowing unauthenticated remote code execution on
affected web servers. In the week after the fixes were released, Black Kite's scans flagged affected
PHP versions at 939 of the AI companies in this study, 5.2%, with the highest shares in Taiwan
(9.9%) and China (8.6%). The finding is based on software versions and describes potential
exposure. Organizations should confirm that their AI suppliers have applied the October 21 fixes.
How can you monitor AI companies continuously?
Continuous monitoring helps organizations detect changes in an AI supplier's cybersecurity
posture between scheduled assessments.
Black Kite enables organizations to monitor suppliers for critical vulnerabilities, known-
exploited vulnerabilities, ransomware susceptibility, suspicious network activity, and exposed
corporate credentials.
FocusTags help identify suppliers potentially affected by important emerging threats, while the
Ransomware Susceptibility Index provides additional context for prioritizing ransomware exposure.
When significant findings appear, organizations can engage suppliers through The Bridge to
request clarification and track remediation.
Combined with direct supplier assessments and appropriate controls over AI integrations,
continuous monitoring helps organizations respond to changing risks throughout the
supplier relationship.
11 APPENDIX: SECURITY FINDINGS BY COMPANY SIZE, AGE, AND FUNDING
NEXT
Find more details and data about the AI ecosystem.
2026 AI SUPPLY CHAIN REPORT 52

11
APPENDIX: SECURITY FINDINGS BY
COMPANY SIZE, AGE, AND FUNDING
The AI ecosystem is young and small. Among companies with a recorded headcount, 87% have
fewer than 50 employees and nearly half have ten or fewer. Among companies with a recorded
founding year, more than half were founded in 2022 or later. That profile explains the limited
footprint seen above, and it also hides where the exposure sits.
Every finding in this study rises with company size. Critical unpatched vulnerabilities appear at 26%
of AI companies with ten or fewer employees, 42% of those with 11 to 50, 54% of those with 51 to
100, and roughly two in three of those with more than 250. Employee credentials in infostealer logs
follow the same curve more steeply: 1.7% at the smallest companies, 22% at 51 to 100 employees,
and about half of companies with more than 250. The share at or above the critical ransomware
threshold climbs from 23% to over 50%. The pattern holds when companies with a limited footprint
are excluded. Part of the vulnerability difference is simply more infrastructure to scan; stolen
employee credentials are not, and they rise fastest of all.
The same curve appears by age and by capital. Companies founded before 2014 show double the
critical-vulnerability rate of those founded in 2023 or later (52% against 26%), and 24 times the
infostealer rate (24% against 1%). Where funding is disclosed, companies that have raised more
than $250 million show a critical-vulnerability rate of 69% and an infostealer rate of 34%, against
31% and 5% for those that have raised less than $1 million.
2026 AI SUPPLY CHAIN REPORT 53

For a third-party cyber risk program, the implication is direct. The companies an organization is
most likely to contract with, established vendors with real teams and real customers, are also the
ones most likely to carry a critical vulnerability, exposed credentials, and an elevated
ransomware profile. Among AI companies with more than 50 employees, 58% had a critical
unpatched vulnerability, 29% had credentials in infostealer logs, and 49% were at or above the
ransomware threshold.
2026 AI SUPPLY CHAIN REPORT 54

<!-- CONVERSION_METADATA: {"source": "https://github.com/jacobdjwilson/awesome-annual-security-reports", "date": "2027-01-01", "model": "gemini-4-hydrogen"} -->
