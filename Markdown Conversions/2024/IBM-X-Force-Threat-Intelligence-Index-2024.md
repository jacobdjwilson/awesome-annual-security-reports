# X-Force Threat Intelligence Index 2024

**Organization:** IBM  
**Year:** 2024

## Table of Contents

- [01 Executive summary](#01-executive-summary)
- [02 Report highlights](#02-report-highlights)
- [03 Top initial access vectors](#03-top-initial-access-vectors)
  - [Security misconfigurations top web application risk](#security-misconfigurations-top-web-application-risk)
  - [Zero-day decline](#zero-day-decline)
  - [The vulnerability problem](#the-vulnerability-problem)
  - [Linux vulnerabilities](#linux-vulnerabilities)
- [04 Top actions on objectives](#04-top-actions-on-objectives)
  - [Ransomware](#ransomware)
  - [Ransomware attack timelines](#ransomware-attack-timelines)
- [05 Top impacts](#05-top-impacts)
  - [The malware landscape](#the-malware-landscape)
  - [Evolution of malware delivery mechanisms](#evolution-of-malware-delivery-mechanisms)
  - [Infostealers on the rise](#infostealers-on-the-rise)
  - [Abuse of cloud services](#abuse-of-cloud-services)
  - [Adoption of penetration testing techniques](#adoption-of-penetration-testing-techniques)
- [06 Cyberwarfare](#06-cyberwarfare)
  - [Russia-Ukraine conflict](#russia-ukraine-conflict)
  - [Israel-Hamas conflict](#israel-hamas-conflict)
- [07 Generative AI: A new cyberthreat frontier](#07-generative-ai-a-new-cyberthreat-frontier)
  - [Indicators of AI attack surface maturity](#indicators-of-ai-attack-surface-maturity)
  - [The market path to ransomware](#the-market-path-to-ransomware)

---

### Contents

| 01 → | 05 → | 09 → |
| --- | --- | --- |
| Executive summary | Top impacts | Industry trends |
| **02 →** | **06 →** | **10 →** |
| Report highlights | Cyberwarfare | Recommendations |
| **03 →** | **07 →** | **11 →** |
| Top initial access vectors | Generative AI: The new cyberthreat frontier | About us |
| **04 →** | **08 →** | |
| Top actions on objectives | Geographic trends | |

---

## 01 Executive summary

The biggest shift the IBM® X-Force® team observed in 2023 was a pronounced surge in cyberthreats targeting identities. Attackers have a historical inclination to choose the path of least resistance in pursuit of their objectives. In this era, the focus has shifted towards logging in rather than hacking in, highlighting the relative ease of acquiring credentials compared to exploiting vulnerabilities or executing phishing campaigns. Lack of identity protections was corroborated by IBM X-Force penetration testing data for 2023, which ranked identification and authentication failures as the second most common finding.

Additionally, X-Force observed a 100% “Kerberoasting" during incident response engagements. Kerberoasting is a technique focused on compromising Microsoft Windows Active Directory credentials through Kerberos tickets. This indicates a technique shift in how attackers are acquiring identities to carry out their operations.

The prominence of valid accounts as a preferred initial access technique among cybercriminals—tying with phishing for the first time—was another notable development. This access technique is accompanied by an upsurge in malware designed to steal information, known as infostealer malware, activities that bolster the dark web’s stolen credentials marketplace. This multifaceted shift underscores the symbiotic relationship among various elements in the cybercrime ecosystem.

It’s clear that attackers have recognized the difficulty defenders have in distinguishing between legitimate identity use and unauthorized misuse. This escalation in targeting of identities in cyberattacks underscores the critical importance for organizations to proactively identify, eliminate and audit potential attack vectors within their dynamic networks. These measures are pivotal in reducing attackers’ goals and objectives from the attack surface, unveiling latent risks and autonomously remediating incidents that are independent of impending threats.

Last year will also go down in history as a generative artificial intelligence (gen AI) breakout year. Policy makers, business executives and cybersecurity professionals are all feeling the pressure to adopt AI within their operations. And the rush to adopt gen AI is currently outpacing the industry’s ability to understand the security risks these new capabilities will introduce. However, a universal AI attack surface will materialize once adoption of AI reaches a critical mass, forcing organizations to prioritize security defenses that can adapt to AI threats at scale.

In an attempt to identify key milestones that will indicate when a common AI threat landscape will mature, X-Force assessed previous technology disrupters and their threat maturity milestones. Based on the analysis, X-Force predicts threat actors will begin to target AI broadly once the market coalesces around common deployment models and a small number of vendors. This analysis suggests that AI market dominance is the milestone that will trigger attacker investment in attack toolkits targeting AI.

Despite looming gen AI-enabled threats, X-Force hasn’t observed any concrete evidence of generative AI-engineered cyberattacks to date or a rapid shift in previous years. Although X-Force observed a notable drop in ransomware attacks on enterprises in 2023, extortion-based attacks continue to be a driving force of cybercrime this past year. These extortion-based attacks were only surpassed by data theft and leak as the most common impact observed in X-Force incident response engagements globally.

The IBM X-Force Threat Intelligence Index offers these insights as a resource to IBM clients, researchers in the security industry, policy makers, the media and the broader community of security professionals and business leaders. It’s our intent to keep all parties informed of the current threat landscape so they can make the best decisions for reducing risk.

---

## 02 Report highlights

- **71% — Increase year over year in volume of attacks using valid credentials**  
  For the first time ever, abusing valid accounts became cybercriminals’ most common entry point into victim environments. It represented 30% of all incidents X-Force responded to in 2023.

- **11.5% — Drop in enterprise ransomware incidents**  
  Despite remaining the most common action on objective (20%), X-Force observed a drop in enterprise ransomware incidents. This drop is likely to impact adversaries’ revenue expectations from encryption-based extortion as larger organizations are stopping attacks before ransomware is deployed and opting against paying and decrypting in favor of rebuilding if ransomware takes hold.

- **32% — Percentage of data theft and leak incidents**  
  Data theft and leak rose to the most common impact for organizations, indicating more groups are favoring this method to obtain financial gains.

- **266% — Upsurge in use of infostealers**  
  X-Force has observed threat groups who have previously specialized in ransomware showing increasing interest in infostealers. And a number of prominent new infostealers recently debuted and demonstrated increased activity in 2023, such as Rhadamanthys, LummaC2 and StrelaStealer.

- **30% — Share of security misconfigurations among web application vulnerabilities identified**  
  X-Force penetration testing engagements revealed that the most observed web application risk across client environments globally was security misconfigurations. Of these misconfigurations, the top offenses included allowing concurrent user sessions in the application, which could weaken multifactor authentication (MFA) through session hijacking.

- **32% — Percentage of incidents that involved malicious use of legitimate tools**  
  Nearly one-third of incidents that X-Force responded to were cases where legitimate tools were used for malicious purposes, such as credential theft, reconnaissance, remote access or data exfiltration.

- **50% — Market share threshold likely to trigger attacks against AI platforms**  
  X-Force analysis indicates that the establishment of AI market dominance will signal AI attack surface maturity. This analysis suggests that once a single AI technology approaches 50% market share, or when the market consolidates to three or less technologies, the cybercriminal ecosystem will be incentivized to invest in developing tools and attack paths targeting AI technologies.

- **84% — Percentage of critical infrastructure incidents where initial access vector could have been mitigated**  
  For a majority of incidents on critical infrastructure that X-Force responded to, the initial access vector could have been mitigated with best practices and security fundamentals, such as asset and patch management, credential hardening and the principle of least privilege.

- **25.7% — Share of manufacturing attack incidents within the top 10 attacked industries**  
  Manufacturing was once again the top attacked industry in 2023 for the third year in a row, representing 25.7% of incidents within the top 10 attacked industries. Malware was the top action on objective observed at 45%. Ransomware accounted for 17% of incidents.

- **31% — Increase in attacks year over year in Europe**  
  Europe also experienced the highest percentage of incidents (32%) out of the five geographic regions. Malware was the most observed action on objective accounting for 44% of incidents.

---

## 03 Top initial access vectors

One of the top initial access vectors in 2023—jumping from third to first place—was the abuse of valid accounts identified in 30% of the observed incidents X-Force responded to. As defenders increase their detection and prevention capabilities, attackers are finding that obtaining valid credentials is an easier route to achieving their goals, considering the alarming volume of compromised yet valid credentials available—and easily accessible—on the dark web. X-Force found that cloud account credentials alone make up 90% of for sale cloud assets on the dark web, making it easy for threat actors to take over legitimate user identities to establish access into victim environments. Attacker use of valid accounts as an initial access vector appears to have a significant impact on the required response efforts, as well.

**Top initial access vectors in 2023 versus 2022**

![Bar chart comparing top initial access vectors observed by X-Force in 2022 and 2023 across seven MITRE ATT&CK techniques: Valid accounts (T1078), Phishing (T1566), Exploit public-facing application (T1190), External remote services (T1133), Replication through removable media (T1091), Drive-by compromise (T1189), and Trusted relationship (T1199), with values 41%, 30%, 30%, 29%, 26%, 16%, 12%, 9%, 4%, 3%, 3%, 1%, 1%, and 1%.]

- **Categories plotted (2023 vs. 2022):**
  - Valid accounts (T1078)
  - Phishing (T1566)
  - Exploit public-facing application (T1190)
  - External remote services (T1133)
  - Replication through removable media (T1091)
  - Drive-by compromise (T1189)
  - Trusted relationship (T1199)
- **Displayed percentage labels:** 41%, 30%, 30%, 29%, 26%, 16%, 12%, 9%, 4%, 3%, 3%, 1%, 1%, 1%

_Figure 1: Top initial access vectors X-Force observed in 2022 and 2023. Sources: X-Force and MITRE ATT&CK Matrix[^1] for Enterprise framework_

In 2023, major incidents where the attacker leveraged a valid account for initial access were associated with more complex response measures by defenders—190% greater than the average incident.

As we will analyze further in the report, we identified a concerning trend in the rise of infostealers and ransomware groups pivoting to infostealing malware. These shifts suggest that threat actors have revalued credentials as a reliable and preferred initial access vector. As threat actors invest in infostealers to grow their credential repository, enterprises are pushed into a new defense landscape where identity can no longer be guaranteed.

Phishing, whether through an attachment, link or as a service, also comprised 30% of all incidents remediated by X-Force in 2023. Although tied for first place in 2023, the volume of phishing is down by 44% from 2022.

The significant drop in observed compromises through phishing is likely a reflection of both continued adoption and revaluation of phishing mitigation techniques and strategies, as well as attackers shifting to the use of valid credentials to gain initial access. Using compromised valid credentials is a quick, direct route into the environment. Whereas IBM X-Force Red data indicates that human-crafted phishing emails are time-intensive, requiring on average 16 hours to craft one. However, it’s worth noting that X-Force assesses that phishing is expected to be one of the first malicious use cases of AI that cybercriminals will invest in, theorizing that it’s far from done scaling.

In fact, X-Force data shows that AI can generate a deceptive phish in 5 minutes, a potential time savings of nearly 2 days for attackers.

Furthermore, X-Force responded to multiple cases involving email compromises that circumvented MFA measures using adversary-in-the-middle (AitM) attacks. These attacks started with an initial phishing message that directed users to a reverse-proxy phishing page, which allowed attackers to relay traffic between the user and the legitimate site and thus collect user credentials, MFA input and session cookies. In multiple cases, X-Force observed the threat actor leverage their initial access to carry out both internal and external phishing attempts, as well as further abuse of credentials, to access additional applications.

In third place, exploitation of public-facing applications—defined as adversaries taking advantage of a weakness in an internet-facing computer or program—was identified in 29% of incidents, which is slightly higher than what we observed in 2022.

In 2023, numerous organizations experienced cyberattacks as a result of widespread exploitation of managed file transfer (MFT) tools, such as MOVEit and GoAnywhere. MFT exploitation poses a high risk, as these internet-connected file transfer services facilitate the immediate access of sensitive enterprise data by attackers. Until 2023, many defenders overlooked the high-risk nature of MFT tools, leading to inadequately protected deployments without proper detection and response strategies. This lack of consideration provided threat actors with a significant time advantage, allowing them to scale their attacks undetected. Last year’s mass exploitation of MFTs, and the ongoing efforts of ransomware groups focusing on data extortion, underscore the need for organizations to fully understand their enterprise architecture. To facilitate this understanding, organizations should develop threat models that map out their systems and the associated attack paths to their sensitive data stored on premises, in the cloud, or through third parties.

### Security misconfigurations top web application risk

New to the 2024 IBM X-Force Threat Intelligence Index, X-Force reviewed hundreds of findings from our penetration testing data to reveal the top Open Worldwide Application Security Project (OWASP) web application security risks. The most observed risk across client environments globally was security misconfigurations, accounting for 30% of total findings. Of this category, penetration testers found more than 140 findings of ways that attackers can exploit misconfigurations. Of these misconfigurations, the top offenses included allowing concurrent user sessions in the application at 15%, which could weaken MFA through session hijacking, verbose error messages at 12% and excessive session timeouts at 8%.

In second place, identification and authentication failures made up 21% of the most observed web application security risks. Of these findings, the top offenses were weak password policies that included Active Directory password policies (19%), usernames verifiable through errors (17%), Server Message Block (SMB) signing not required and URLs containing sensitive information at 8% each.

**Top OWASP web application security risks**

![Chart illustrating the top OWASP web application security risks based on X-Force penetration testing data.]

_Figure 2. Top OWASP web application security risks based on penetration testing data. Source: X-Force_

### Zero-day decline

Every year there are a few vulnerabilities that catch enterprises by surprise and cause widespread damage. In 2023, the CL0P ransomware group exploited a vulnerability in the file transfer application MOVEit, common vulnerabilities and exposures (CVE)-2023-34362, to expose information on millions of individuals.

### The vulnerability problem

While zero-day vulnerabilities garner notoriety, the reality is that zero-day vulnerabilities make up a very small percentage of the vulnerability attack surface—currently at 3% of total vulnerabilities tracked by X-Force. In 2023, there was a 72% drop in the number of zero days compared to 2022 with only 172 new zero-day vulnerabilities. Furthermore, from 2021 to 2022, there was a 44% decrease of new zero-day vulnerabilities, from 1,105 CVEs added in 2021 to 614 CVEs added in 2022. This decrease is likely indicative of attackers finding other less resource-intensive methods to gain entry, such as exploitation of older vulnerabilities or use of valid credentials, compromised or purchased.

**Cumlative vulnerabilities, exploits and zero days since 1988**

| Category | Number | % |
| --- | --- | --- |
| Total vulnerabilities | 260,473 | N/A |
| Total vulnerabilities with weaponized exploits | 84,245 | 32% |
| Total zero days | 7,506 | 3% |
| Critical | 2,872 | 1% |
| High | 100,609 | 39% |
| Medium | 130,553 | 50% |
| Low | 25,781 | 10% |

![Chart and timeline showing the growth of cumulative vulnerabilities, weaponized exploits, and zero days since 1988 alongside major vulnerability events from 1993 to 2023, with series for Vulnerabilities, Weaponized exploits, and Zero day.]

**Timeline milestones:**

- **1993:** XFDB precursor
- **1997:** XFDB (ISS) founded
- **1999:** CVE founded
- **2003:** Metasploit created
- **2004:** Exploit-DB created
- **2008:** Conficker
- **2011:** Beast
- **2012:** Crime
- **2013:** Breach
- **2014:** Heartbleed, Shellshock, Zombie poodle
- **2016:** Sweet32
- **2017:** EternalBlue
- **2018:** Spectre, Meltdown
- **2019:** BlueKeep
- **2020:** Zerologon
- **2021:** Log4j, PrintNightmare, ProxyLogon
- **2022:** Follina, Spring4Shell
- **2023:** MOVEit

_Figure 3: The growth of vulnerabilities, exploits and zero days since 1993. Also included is a timeline of major events involving vulnerabilities since 1993. The X-Force Vulnerability Database is one of the oldest and largest vulnerability databases in the world and reached its 30-year anniversary in 2023._

### Linux vulnerabilities

The importance of securing Linux® systems has risen in prominence as increasing amounts of malicious activity targeting Linux have appeared. Malware developers are increasingly developing Linux malware and creating Linux variants of existing malware families. These changes to the Linux threat landscape highlight the criticality of systems hardening and monitoring for malicious activity.

Methodical vulnerability management is a key aspect of proactive defense. According to Red Hat® Insights vulnerability data from 2023, 92% of customers were found to have at least one CVE with known exploits in their environment at the time of scanning. Furthermore, 81% had three or more CVEs with known exploits in their environment. More than half (67%) had at least one CVE rated as Critical, while 25% had five or more Critical CVEs in their environment. Additionally, the majority (80%) of the top ten vulnerabilities with the highest number of hits detected across systems in 2023 were given a High or Critical Common Vulnerability Scoring System (CVSS) base severity score.

Most threat activity targeting Red Hat Enterprise Linux systems in 2023 was associated with widely distributed threats. According to statistics from the Red Hat Insights malware detection service, the top threats detected were Linux rootkits, malware associated with the recently dismantled IPStorm botnet, which enabled proxying of malicious traffic through compromised devices, and the PGMiner cryptocurrency mining botnet.

**Percentage of client environments with critical CVEs or CVEs with known exploits**

![Chart displaying the percentage of Red Hat Insights client environments with Critical CVEs or CVEs with known exploits.]

_Figure 4: Percentage of client environments with Critical CVEs or CVEs with known exploits. Source: Red Hat Insights_

---

## 04 Top actions on objectives

According to IBM X-Force Incident Response data, deployment of malware was the most common action threat actors took on victim networks, occurring in 43% of all reported incidents. Of the total incidents, 20% were ransomware cases. Backdoors and crypto miners were discovered in 6% and 5% of cases, respectively. The remaining malware incidents included infostealers, loaders, bots, worms, web shells and downloaders.

**Top actions on objectives 2023**

![Chart showing top actions on objectives observed by X-Force in 2023, broken down by Malware (43%), Tools (32%), Server access (18%), BEC (7%), and Spam campaign (6%), along with detailed subcategories.]

- **Malware:** 43%
  - Ransomware: 20%
  - Backdoor: 6%
  - Cryptominer: 5%
  - Infostealer: 4%
  - Loader: 4%
  - Bot: 4%
  - Other: 3%
  - Downloader: 2%
  - Webshell: 2%
  - Worm: 2%
- **Tools:** 32%
  - Credential theft (credential acquisition): 13%
  - Data exfiltration: 11%
  - Remote access: 10%
  - Recon and scanning: 6%
- **Server access:** 18%
- **BEC:** 7%
- **Spam campaign:** 6%

_Figure 5: Top actions on objectives observed by X-Force in 2023. Incidents can have more than one top action on objective observed. Source: X-Force_

This year, X-Force also reviewed cases to identify where legitimate tools were used for malicious purposes, which was observed in 32% of cases. For example, X-Force has observed vulnerability scanners used to conduct reconnaissance or adversary simulation tools to exfiltrate data. These tools were used to perform credential theft in 13% of total cases, followed by data exfiltration (11%), remote access (10%) and reconnaissance (6%).

### Ransomware

In 2022, ransomware was topped slightly by backdoors as the top attack X-Force responded to after dominating the IBM X-Force Incident Response activity since 2018. In 2023, although ransomware moved back to the top action on objective, X-Force observed a continued reduction in ransomware incident response activity.

Although X-Force responded to less ransomware cases in 2023, down 11.5% year over year, ransomware and ransomware-affiliated groups continued to target organizations globally, with multiple variants receiving upgrades to expand their targeting and functionality. The top ransomware variants observed by X-Force were BlackCat, CL0P, LockBit, BlackBasta and Royal.

However, analysis of ransomware extortion sites indicate ransomware activity globally has increased in 2023. The contradictory data points appear to be attributed to similar data presented in last year’s IBM X-Force Threat Intelligence Index. X-Force clients have continued to improve their capabilities to detect and respond to the precursors of a ransomware event, backdoors, lateral movement and identity abuse.

For instance, X-Force responded to several cases involving Qakbot and other types of infections that were caught before ransomware would have likely been deployed. In addition, as we’ll indicate in the next section, data theft and leaks remain the top impacts observed across IBM X-Force Incident Response engagements.

These observations suggest that threat actors are no longer limiting themselves to ransomware attacks to commit extortion. They’re looking at other attack types to deliver on their objectives. For example, X-Force responded to multiple incidents associated with the CL0P ransomware group’s widespread data extortion attacks through MOVEit exploitation.

Although the names of the most prominent ransomware operations continued to shift, X-Force uncovered new evidence linking many current families to past operations. While the Conti ransomware group—tracked by X-Force as ITG23—famously shut down in 2022, X-Force found evidence indicating connections to new ransomware projects. These new projects included Quantum, Royal, Zeon and BlackBasta ransomware, as well as the Karakurt data extortion group.

These operations also appear to share many of the same connections to initial access malware distribution groups, such as IcedID, Emotet, Bumblebee, Qakbot and Gozi. X-Force also discovered a campaign likely undertaken by former members of the Conti ransomware group that leveraged a false claim of successful data theft as lure material. As such, the criminal core behind ITG23 is still prominent on the cybercriminal threat landscape.

Ransomware operations that maintained their branding upgraded their operations, demonstrating resiliency. BlackCat developers, for instance, debuted a new variant of the malware dubbed Sphynx in early 2023, which introduced a number of new capabilities to make the ransomware more difficult to detect. Affiliates also have been observed evolving their tactics, techniques and procedures (TTPs) across the attack chain, including using a QR code for victims to access the ransom note. Additionally, ransomware operators continue to develop Linux versions of their ransomware. In 2023, new Linux variants of ransomware families were introduced, including CL0P and Royal.

### Ransomware attack timelines

X-Force performed an analysis of ransomware attacks between 2022 and 2023 to determine if there were any changes in the time it takes for an attacker to carry out a ransomware attack. The average duration of an enterprise ransomware attack—the time between initial access and ransomware deployment—reduced slightly to 92.21 hours (3.84 days) in 2023 from 92.48 hours (3.85 days) in 2022. This minimal reduction in the ransomware attack lifecycle appears to be directly related to a 38.44% reduction in time spent between obtaining domain administrator privileges and ransomware deployment. Analyzing the incident data from the attacks, with the largest reductions of time between obtaining domain administrator privileges and ransomware deployment, indicates that the attackers spent less time exfiltrating data than in previous years.

It appears attackers are requiring more time to obtain administrative privileges to Active Directory compared to 2021. However, this additional time may be an indication that 2021 was a statistical outlier and mainly due to attackers leveraging exploits like Zerologon and PrintNightmare.

X-Force analysis didn’t reveal any substantial changes in the tools, techniques and procedures used by threat actors leveraged in ransomware attacks in 2023 compared to 2021. It’s worth noting that this year’s analysis includes data from all mass deployment ransomware attacks, as opposed to our 2022 original analysis, which examined a subset based on initial access.

**Initial access to ransomware deployment**

![Chart comparing the time between initial access and ransomware deployment across incident response engagements.]

_Figure 6: Time between initial access and ransomware deployment. Source: X-Force_

---

## 05 Top impacts

The top impact to organizations was data theft and leak, making up 32% of the incidents X-Force responded to—accounting for 19% of the incidents in 2022. This increase aligns with the rise in observed infostealer activity and use of legitimate tools to exfiltrate data. Furthermore, extortion incidents more than doubled in 2023, and the share of all incidents that were extortion increased from 21% in 2022 to 24% in 2023.

As mentioned, extortion-based attacks remained one of the driving forces of cybercrime in 2023 with threat actors leveraging various attack types to deliver on their extortion objectives.

**Top impacts 2023**

![Horizontal bar chart comparing top impacts X-Force observed in incident response engagements in 2023 versus 2022: Data theft and leak (32% vs. 19%), Extortion (24% vs. 21%), Credential harvesting (23% vs. 11%), Brand reputation (9% vs. 9%), and Data destruction (9% vs. 7%).]

| Impact | 2023 | 2022 |
| --- | --- | --- |
| Data theft and leak | 32% | 19% |
| Extortion | 24% | 21% |
| Credential harvesting | 23% | 11% |
| Brand reputation | 9% | 9% |
| Data destruction | 9% | 7% |

_Figure 7: Top impacts X-Force observed in incident response engagements in 2023. Incidents can have more than one impact observed. Source: X-Force_

### The malware landscape

The proliferation of ransomware attacks over the past few years, coupled with the massive efforts taken to combat and prevent them, has potentially pushed threat actors into simplifying their process. For example, threat actors are increasingly experimenting with extortion-based campaigns that do not rely on ransomware to encrypt data. Instead, the threat can be related to theft of and exposure to sensitive internal victim data. Not only is this method a less resource-intensive attack path, it may also be an indicator that data extortion tactics create the most pressure to elicit payment.

### Evolution of malware delivery mechanisms

Threat actors have reacted to changes in the security environment by introducing increasingly complex infection chains and attempting new methods of malware delivery. In 2023, X-Force observed[^2] actors using popular methods, such as email campaigns, leveraging:

- OneNote files with embedded scripts
- PDF files containing malicious links
- Microsoft Software Installer (MSI) and Nullsoft Scriptable Install System (NSIS) executables disguised as document files

Another tactic that X-Force observed, one which gained popularity in 2023 but appears to have since declined, is HTML smuggling. This method leverages HTML5 and JavaScript functionality to download or construct a malicious payload when the HTML page is opened in a web browser. X-Force also frequently observes `.url` (internet shortcut) files in attack chains leading to the final payload. Malware distribution through malicious disk image files (ISO, IMG and VHD) and LNK files, which was noted in the 2023 X-Force Threat Intelligence Index, has also continued to be observed with decreased frequency.

There has also been an observed uptick in email campaigns using Microsoft Office documents to deliver malware through exploits rather than malicious macros. Documents weaponized with CVE-2017-11882, an arbitrary code execution vulnerability within the Microsoft Office equation editor, increased in popularity in the past year. Remote template injection, a technique to bypass email gateway controls by sending phishing emails that retrieve malicious office templates after delivery, was also observed in 2023.

In addition, threat actors have increasingly turned to malware delivery vectors beyond email, the most noteworthy of which is the use of fraudulent Google and Bing Ads, also known as malvertising, to distribute malware through fake software downloads. Their payloads have included infostealers and backdoors, some of which have led to ransomware attacks.

X-Force has also observed additional threat actors using fake browser updates to distribute malware, including infostealers and the NetSupport remote administration tool. The Gootloader group continues to use SEO poisoning effectively to infect organizations, which can lead to ransomware attacks. X-Force also continued to observe SEO poisoning leveraged by SolarMarker, which has both infostealer and backdoor capabilities.

Over the past year, it has also become increasingly common for threat actors to use complex execution chains. The use of several stages where the malicious behavior is spread across multiple components, along with invoking living off the land tools, increases detection difficulty by analysts and security technologies such as endpoint detection and response (EDR).

Complex execution chains also hinder the analysis capabilities of sandbox technologies by requiring several stages of execution until the final payload. Malware developers can implement anti-sandbox checks at multiple stages, increasing the likelihood that the sandbox analysis fails. With a reduction in sandbox detections, there’s a reduction in the likelihood of security researchers gaining access to valuable resources, such as command and control panels and more advanced tools.

One example of a complex execution chain discovered and analyzed by X-Force in 2023 is the infection chain for WailingCrab malware. Although this infection chain is initialized through an email campaign with a PDF attachment, the final payload isn’t executed until 7 additional steps take place.

### Infostealers on the rise

The past year has seen a significant rise in the number of and threat actor interest in infostealers. Infostealers can be leveraged to facilitate fraud or theft by compromising financial or personal information. However, infostealers have also been frequently linked to more impactful attacks against enterprises by facilitating initial access through stolen credentials.

X-Force noted a 266% increase in infostealer-related activity in 2023 compared to 2022. That upward trend likely contributed to the rise of abuse of valid accounts, the top initial access vector X-Force observed. Infostealers have long been a staple of the criminal underground marketplace, and many operate as a malware-as-a-service (MaaS) model.

In addition to the well-established stealers, such as RedLine, Vidar and Raccoon, several prominent new infostealers, which debuted in the latter half of 2022, demonstrated increased activity throughout 2023, such as Rhadamanthys, LummaC2 and StrelaStealer. Different infostealer families target different types of information, from platform-specific credentials to password managers to browser history.

Also, observations of established stealers, such as Agent Tesla, FormBook, Snake Keylogger, Vidar, AZORult and Lokibot, X-Force observed activity by the following recently introduced stealer families:

| Infostealer name | Target Information | Description |
| --- | --- | --- |
| **Ducktail** | Targets Facebook credentials, Facebook-related cookies, anti-cross-site request forgery (CSRF) tokens, MFA codes and data associated with Facebook Ads Manager | Ducktail targets information required to hijack Facebook business accounts, which is then used to carry out malicious advertisement campaigns. It uses the Telegram messaging application for its command and control infrastructure (C2). |
| **Sys01 Stealer** | Steals cookies, login information and other sensitive information, including Facebook business account information | Sys01 Stealer is written in Hypertext Preprocessor (PHP) and, like Ducktail, also focuses on stealing Facebook information, such cookies and login data. |
| **StrelaStealer** | Steals Outlook and Thunderbird email credentials | StrelaStealer focuses on stealing email credentials and has been observed by X-Force as being distributed in phishing campaigns targeting Spain and Italy, and to a lesser extent Germany. |
| **Rhadamanthys** | Collects information from multiple applications, including browsers, mail clients, virtual private network (VPN) services, two-factor authentication (2FA), password managers, file transfer protocol (FTP) clients, notes, chat and messenger apps, cryptocurrency wallets, remote desktop apps and gaming clients | Rhadamanthys is a jack-of-all-trades infostealer that can also find and exfiltrate files from the file system and gather detailed system information. |
| **DarkCloud** | Targets information primarily related to credentials, credit card data and cryptocurrency | DarkCloud is a general-purpose stealer that can also log keystrokes and take screenshots. |
| **Nemesis** | Stores credentials, cookies, credit cards, bookmarks, autofill data, browser history, crypto wallet data and clipboard data | Nemesis is a .NET infostealer observed by X-Force as being deployed by the FIN7-linked Minodo backdoor during campaigns operated by former members of the TrickBot/Conti syndicate. |
| **StealC** | Collects system information, files, cryptocurrency wallets, browser data and data from email and messaging applications, including Outlook, Discord, Telegram and Steam Chat | StealC steals targeted information based on instructions from its C2 server and can download and execute payloads in addition to stealing data commonly targeted by infostealers. |
| **LummaC2** | Collects sensitive data, including login credentials; bank details; cryptocurrency wallet information, such as Binance and Ethereum; browser extension details, for example, MetaMask for 2FA; and data from applications such as AnyDesk and KeePass; and targets Windows operating systems (Windows 7 to 11) and at least 10 browsers, including Google Chrome, Microsoft Edge and Mozilla Firefox | LummaC2, also known as Lumma, is written in C and distributed through a MaaS model. It first emerged in 2022 and includes a loader capable of delivering additional payloads. |

The success of infostealers has not gone unnoticed by other players in the cybercrime marketplace. Threat groups who have largely specialized in ransomware, such as ITG23, also known as TrickBot and Conti, and LockBit have both been linked to infostealers. Campaigns linked to ITG23 have been observed distributing the Vidar infostealer in late 2022. In 2023, ITG23’s interest in infostealers grew to include campaigns involving the LummaC2 and Nemesis stealers during the first half of the year followed by the Rhadamanthys stealer in November. Meanwhile, LockBit announced its desire to purchase the Raccoon Stealer source code.

Research contributions by Intezer further highlight the increasing value of infostealers to the criminal ecosystem. By performing an analysis on how much a malware family’s source code is changing based on uniqueness of code versus code recycling, Intezer found that infostealers topped the list in 2023 for most unique malware samples targeting Microsoft Windows. It made up 17.8% of samples, indicating continued investment in infostealer innovation.

As threat actors invest in infostealers and X-Force observes a developing trend around identity abuse—through credential harvesting or abuse of valid accounts—we expect it to impact defenders’ detection timelines.

### Abuse of cloud services

Threat actors continue to abuse a wide range of public and private cloud services for malware distribution and operation, allowing them to evade network detection mechanisms by masquerading as legitimate traffic.

Discord and Telegram in particular have attracted significant threat actor attention, as multiple aspects of the platforms' functionality can be abused in service of malicious activity. Threat actors have misused Discord for C2, abused the functionality of the platform’s content delivery network (CDN) to host and distribute malware, and used its webhook functionality to exfiltrate data from infected systems. Additionally, X-Force observed a novel technique in 2023 whereby a Discord C2 channel used the native Discord bot capabilities.

WailingCrab, a malware discovered by X-Force in 2023, is a multistage malware that uses the Discord CDN to host further WailingCrab stages and other additional payloads. In addition to Discord, the malware was also notable for abusing the MQ Telemetry Transport (MQTT) protocol, which is a lightweight protocol designed for communication between Internet of Things (IoT) devices. WailingCrab uses the public MQTT broker EMQX for its C2 communications, which lets it hide the true address of its C2, as well as allowing the C2 communications to masquerade as legitimate MQTT traffic.

GraphicalNeutrino malware is another notable example, which uses the cloud-based collaboration platform Notion for its C2 communications. This malware uses the platform’s API to send requests to a Notion database where it stores victim information and receives commands and additional payloads. Notably, this malware is used by a group that has been assessed to overlap with Russian espionage group APT29, which IBM tracks as ITG11.

We expect that a variety of threat actors and groups may explore the functionality of cloud services for malicious use.

### Adoption of penetration testing techniques

Threat actors have remained interested in leveraging identity abuse to carry out their attacks and, in 2023, X-Force observed threat actors targeting identity services for privilege escalation rather than endpoint credential harvesting techniques. The shift in behaviors appears to be in response to improvements in endpoint detection and response capabilities in preventing traditional credential harvesting techniques such as OS Credential Dumping: LSASS Memory (T1003.001).

Between 2022 and 2023, X-Force noted a 100% increase in Kerberoasting attacks, targeting the Kerberos authentication protocol commonly used in Microsoft Windows Active Directory environments. This method involves extracting password hashes by manipulating service principal names (SPNs) to request Kerberos tickets on behalf of other accounts, enabling attackers to crack passwords and gain unauthorized access.

X-Force observed attackers focusing on SPNs associated with service accounts, as these accounts often hold higher permissions, facilitating broader access to data and systems. Financially motivated attackers in 2023 also targeted Active Directory Certificate Services (AD CS) for privilege escalation, exploiting CVE-2022–26923 to potentially elevate their privileges to domain administrator. Although Microsoft patched this vulnerability in update KB5014754, successful attacks can still occur depending on key distribution center (KDC) configurations, underscoring the importance of vigilant patch management and secure service settings.

**Active Directory Certificate Services attack diagram**

![Active Directory Certificate Services attack diagram illustrating how threat actors target AD CS for privilege escalation.]

_Figure 8: Active Directory Certificate Services attack diagram. Source: X-Force_

---

## 06 Cyberwarfare

### Russia-Ukraine conflict

Throughout the course of 2023, X-Force has actively monitored countless Russian state-sponsored attacks, leveraging evolving tools and TTPs to carry out offensive operations against Ukraine and its allies. Of note, Hive0051, which shared overlap with Gamaredon, has accelerated its development efforts to support expanding operations since the onset of the ongoing conflict. X-Force analysis identified three key changes to capabilities: an improved multichannel approach to Domain Name System (DNS) fluxing, obfuscated multistage scripts and the use of fileless PowerShell variants of the Gamma malware.

As of October 2023, X-Force observed a significant increase in Hive0051 activity. This activity features a new multichannel approach of rapidly rotating C2 infrastructure. The approach facilitated at least 1,027 active infections with more than 327 unique malicious domains observed in a single 24-hour period.

While Hive0051 has used DNS fluxing to avoid detection as early as December 2022, the automated synchronized fluxing of dynamic DNS records across Telegram channels and Telegraph sites at scale suggests an elevation in actor resources and capability.

In addition, by deploying multiple consecutive stages of the Hive0051 exclusive Gamma variant malware, the actor is able to remap victims to separate sets of actor-controlled C2 fluxing clusters.

Looking forward, it’s highly likely that Hive0051 will continue to foster evolving methodologies to facilitate operations potentially indicating increasingly elevated levels of capability.

In 2023, X-Force observed criminal threat actors leveraging the ongoing conflict in Ukraine to craft well-manufactured phishing campaigns. Since Russia’s invasion of its neighbor, the theme of the conflict has been used as lure material.

In late May, X-Force identified Hive0117 using this approach. The group capitalized on changes to Russian laws associated with the delivery of digital military conscription notices. It mimicked those email notices to deliver its signature DarkWatchman malware. The scale of the campaign extended across Russia, as well as multiple states that were once part of the Soviet Union. As the conflict continues, we assess that it’s highly likely that threat actors will continue to attempt to use the conflict for lure material, especially targeting entities associated with connections to the ongoing war.

Threat actors also performed distributed denial-of-service (DDoS) attacks with varying levels of success. A Microsoft outage that took place in the summer of 2023 was linked by a spokesperson to Anonymous Sudan, a DDoS group that does not claim pro-Russian sentiment but is linked to Russia-sympathetic group Killnet. DDoS group NoName057(16), which explicitly distanced itself from Killnet, claimed attacks against Italian targets in the summer of 2023 and justified the attacks with anti-Ukrainian rhetoric.

Although more impactful attacks were threatened, such as Killnet’s threat against the European banking system, we have yet to observe the magnitude of activity implied by these threats and the statements of related group.

### Israel-Hamas conflict

In response to the war between Hamas and Israel, X-Force has observed various claimed hacktivism operations related to the crisis in the region. Most targets were in the financial sector, government, travel and transportation industries, and the preponderance of observed activity originated from pro-Palestinian groups targeting Israel. Telegram was the social media outlet of choice for most threat actors and where claims of their activities were posted. As the situation developed, X-Force did observe some pro-Israel hacktivist groups calling for action, in addition to recent posts from Gonjeshke Darande, also known as Predatory Sparrow.

In addition, X-Force uncovered multiple lure documents that predominately feature the ongoing Israel-Hamas war to facilitate the delivery of the ITG05 exclusive Headlace backdoor. X-Force tracks ITG05 as a likely Russian state-sponsored group consisting of multiple activity clusters, sharing overlaps with industry-identified threat actor groups APT28, UAC-028, Fancy Bear and Forest Blizzard. The newly discovered campaign is directed against targets based in at least 13 nations worldwide and leverages authentic documents created by academic, finance and diplomatic centers.

For organizations located in the region, X-Force recommended that clients review their network security posture for readiness against malicious hacktivist activity, including DDoS, website defacement or enumeration of networked devices vulnerable to data disclosure. Contacting a DDoS mitigation provider, having and practicing a DDoS incident response plan, and ensuring that incident responders have up-to-date contact information for DDoS mitigation and internet service providers help organizations that are targets mitigate attacks.

---

## 07 Generative AI: A new cyberthreat frontier

X-Force hasn’t been able to confirm the use of gen AI in current malicious campaigns. However, there are some threat actors paying attention to the marketing value of AI and showing it in the services they allegedly offer. Two tools available to attackers that were built to be unrestricted or semi-restricted large language models (LLMs) for cybercriminals that stood out are FraudGPT and WormGPT. These tools are advertised on various forums and Telegram channels—each supporting the capability to craft phishing emails, among other malicious activities.

In August 2023, WormGPT developers released a statement that they would be shutting down the project, claiming that it gained unforeseen popularity, and that news reporting mischaracterized it.

FraudGPT is a euphemism for the services offered by CanadianKingpin12 (CK12), a cybercriminal service broker and associate of a likely self-organized group called the Cashflow Cartel (CFC), based on an assessment made by X-Force. On the CFC’s bot-driven Telegram channel, a user may choose to purchase illegal services that include credit cards, hacked accounts and AI capabilities, with prices ranging from USD 90 to USD 700 based on the service.

As X-Force didn’t pay to experiment with any of these services, it wasn’t possible to confirm the extent to which this tool could or could not support cybercriminals in their offensive cyber operations.

### Indicators of AI attack surface maturity

While X-Force hasn’t observed confirmed AI-engineered campaigns to date, it’s expected that cybercriminals will seek to leverage AI in their operations and, as previously illustrated, they’re already exploring how. In fact, X-Force has observed AI and GPT mentioned in over 800,000 posts in illicit markets and dark web forums in 2023, as evidence of cybercriminals’ interest in the technology. While it’s not unlikely to see AI-enabled attacks reported in the near term, X-Force assesses that proliferated activity won’t be established until the pace of enterprise AI adoption matures.

With that likelihood in mind, X-Force took a deep dive into the cybercrime industry to reflect on technological enablers and milestones that fostered cybercriminal activities in the past. Doing so helps us identify future industry trends that are likely to create opportunities for criminals—amid the rate of enterprise AI adoption that’s anticipated over the next decade.

In review of the past three years of the X-Force Threat Intelligence Index and IBM X-Force Cloud Threat Landscape Report, cybercriminals have largely focused their operations on the following attack types:

- Ransomware
- Business email compromise (BEC)
- Cryptojacking

X-Force performed a deep analysis of the incident data surrounding these three attack types. The research revealed common themes in terms of tools, software or platforms—correlating rate of tech adoption with rate of exploitation—helping us establish an indicator of AI attack surface maturity.

As we’ll illustrate here, the findings suggest that attackers will begin to build at-scale attacks targeting specific technologies once the technologies establish market dominance. Based on the data analyzed, market dominance can be interpreted as when a single technology approaches 50% market share or when the market consolidates to three or less technologies. Our analysis indicates.

- Windows Server market dominance triggered the development of point-of-sale (POS) malware and human-operated ransomware attacks, which relied upon Active Directory. In 2006, Windows Server became the most widely used server OS and subsequently Active Directory established further dominance in the directory service market. Three years later, nation-state actors began leveraging Active Directory to carry out their operations. By 2014, cybercriminals created attack paths upon Windows and Active Directory setting the stage for human-operated ransomware attacks in the years following.
- Losses from BEC scams saw a sharp upward climb once Microsoft 365 neared 50% market share adoption. In 2019, Office 365 (now Microsoft 365) represented 48% of the market share when losses from BEC scams exceeded USD 1.7 billion and 25% of phishing attacks bypassed Microsoft’s security mechanisms. Within a year, the FBI issued a warning that attackers were abusing Office 365 in BEC attacks using phishing kits designed to mimic cloud-based email services.
- The infrastructure-as-a-service (IaaS) market consolidation supercharged the crypto mining malware expansion. Between 2017 and 2018 the cloud IaaS market consolidated from 14 players down to six with the top three vendors controlling roughly 60% of the market. During the same time, an 8,500% increase in crypto mining was reported.

### The market path to ransomware

In 2000, Active Directory was released to the market as part of Windows Server 2000. By the following year, Microsoft’s share in the server operating system market had jumped to 49%.[^3] And by 2006, Windows surpassed UNIX in the server OS market making Active Directory the dominate player in the directory services market—after which we began to observe attackers exploiting the technology.

Just as Figure 9 illustrates, exploitation gradually increases as tech adoption scales. Nation-state actors were the first to set their sights on Active Directory, leveraging it in famous attacks between 2009 and 2011, such as NightDragon[^4] operations and the attack against RSA.[^5]

**The ransomware era**

![Timeline of Active Directory adoption and exploitation from 2000 to 2023, illustrating key milestones in the growth of ransomware attacks.]

- **2000:** Active Directory was first released to market as part of Windows Server 2000.
- **2001:** Microsoft’s share in the server operating system market jumped to 49%.
- **2009:** Nation-state actors target at least 12 multinational oil, gas, and petrochemical companies in Kazakhstan, Taiwan, Greece, and the United States, by exploiting Active Directory domain administrator accounts.
- **2011:** Windows 7 overtook Windows XP as the most popular desktop OS in the world. Mimikatz tool is released, expanding the attack surface of Active Directory.
- **2013:** Nation-state espionage activity reports tag Mimikatz as an observed credential harvesting tool used.
- **2014:** Alarming growth of ransomware is reported.
- **2017:** 98% of the Windows market share included PowerShell by default.
- **2018:** Reports detailing a partnership between the banking Trojans Emotet and TrickBot and Ryuk ransomware, establishing backdoor access into a corporate network using PowerShell Empire and obtaining privileged access to Active Directory with Mimikatz.
- **2021:** Ransomware has become the most common attack observed globally for four years.
- **2023:** Active Directory used at over 95% of Fortune 1000 companies. Reports indicate 80% of attacks use Active Directory to perform lateral movement and privilege escalation.

_Figure 9: Timeline of Active Directory adoption and exploitation. Source: X-Force_

In 2011, French security researcher Benjamin Delpy released the credential harvesting tool Mimikatz,[^6] significantly reducing the technical capability requirements to steal domain credentials.

ransomware attacks in the future as evidenced by the POS threat actor groups migrating their operations from POS to ransomware.[^10]

rapidly adopted by threat actors to carry out their attacks. Together, the market dominance of Active Directory and ubiquity of PowerShell enabled a years-long ransomware s

---

[^1]: Reference 1 (endnote not present in provided source extract).
[^2]: Reference 2 (endnote not present in provided source extract).
[^3]: Reference 3 (endnote not present in provided source extract).
[^4]: Reference 4 (endnote not present in provided source extract).
[^5]: Reference 5 (endnote not present in provided source extract).
[^6]: Reference 6 (endnote not present in provided source extract).
[^10]: Reference 10 (endnote not present in provided source extract).

---

pree. Ransomware went on
Nation-state and financially motivated Today, Active Directory is used at over to become the most common attack type
attackers quickly adopted the tool to carry 75,000 companies globally,11 while a 2021 observed for three years in a row according
out their operations. industry report12 states that 80% of attacks to our threat intelligence.
use Active Directory to perform lateral
2014, dubbed the “year of POS malware” movement and privilege escalations. The It’s worth noting that Active Directory and
by Trend Micro,7 saw financially motivated pattern is similar with PowerShell, which PowerShell in and of themselves don’t
actors adopting advanced persistent threat was included by default in 98% of Windows make an organization any more or less
(APT)-style attacks, leveraging Mimikatz installs by 2017.13 secure. However, the default deployment
and Active Directory to move throughout configuration, which was the most common
the network to gain access to the POS As it became commonplace within deployment15 of Active Directory, does
systems.8, 9 The attack chains established the enterprise network, tools such as provide a known technical landscape in
during the 2014 POS attacks set the stage PowerShell Empire were created to simplify which attackers can plan an attack upon.
for the emergence of human-operated PowerShell-based attacks,14 and were
Previous chapter Next chapter 34

07 Generative AI: A new cyberthreat frontier
Following the users: BEC takes to Office 365
FBI issues warning on BEC leveraging  A report revealed that 25% of  Fake Office 365 used for phishing
The BEC success story
hacked employee email accounts to  phishing attacks successfully  attacks on C-suite targets
The FBI started tracking BEC scams in  send fake invoice payment requests   circumvented Office 365 security.
to vendors.
2013 as “emerging financial cyberthreats”
targeting businesses.16 The rapid adoption
|     |     |     | A sustained attack  | 60% of Microsoft Office  |     | Office 365 Attack  | Microsoft 365 is  | TodayZoo a Microsoft 365   |     |
| --- | --- | --- | ------------------- | ------------------------ | --- | ------------------ | ----------------- | -------------------------- | --- |
of email in the 2000s was the defining
|     |     |     | against Microsoft 365  | 365 tenants were  |     | Toolkit and O365  | officially the most  | phishing kit reported |     |
| --- | --- | --- | ---------------------- | ----------------- | --- | ----------------- | -------------------- | --------------------- | --- |
factor in the decades-long success of BEC
|     |     |     | customers involving   | targeted with MFA  |     | Creeper tools released  | targeted platform  |     |     |
| --- | --- | --- | --------------------- | ------------------ | --- | ----------------------- | ------------------ | --- | --- |
and overall phishing attacks.  at least 30,000 Office  bypass IMAP-based  to make penetration   for hackers.
|     |     |     | 365 phishing emails  | attack. |     | testing easier. |     |     |     |
| --- | --- | --- | -------------------- | ------- | --- | --------------- | --- | --- | --- |
was reported.
To meet the demand for BEC campaigns,
the criminal market narrowed its focus
and created phishing tools specifically for
| 2011 | 2016 | 2017 | 2018 |     | 2019 | 2020 | 2021 | 2022 |     |
| ---- | ---- | ---- | ---- | --- | ---- | ---- | ---- | ---- | --- |
compromising corporate email services.
The historical evidence suggests that as  Exchange Exchange Exchange Exchange Exchange Exchange
On Prem: 75% On Prem: 61% On Prem: 52% On Prem: 43% On Prem: 33% On Prem: 24%
the technology market coalesces around
Cloud: 25% Cloud: 39% Cloud: 48% Cloud: 57% Cloud: 67% Cloud: 76%
different technologies, such as Microsoft
365 for email, the criminal developers
| Microsoft Exchange added   |     |     |     |     |     | Microsoft 365 accounts   |     |     |     |
| -------------------------- | --- | --- | --- | --- | --- | ------------------------ | --- | --- | --- |
creating tools for BEC attacks tailored their  to Office 365 Suite compromised through ATO
attacks used in BEC scams
tools to match ubiquitous technologies.
|     |     |     |     |     | Microsoft 365 AiTM phishing process was  |     | Fraudsters steal USD 15 million  |     |     |
| --- | --- | --- | --- | --- | ---------------------------------------- | --- | -------------------------------- | --- | --- |
automated using open-source phishing
from American businesses through a
|     |     |     |     |     | toolkits, such as the widely used Evilginx2,  |     | coordinated Microsoft 365 BEC scam. |     |     |
| --- | --- | --- | --- | --- | --------------------------------------------- | --- | ----------------------------------- | --- | --- |
Modlishka, and Muraena.
Figure 10: Timeline of email technology adoption and the rise of BEC attacks. Source: X-Force
|     |     |     |     |     | Previous chapter | Next chapter |     |     | 35  |
| --- | --- | --- | --- | --- | ---------------- | ------------ | --- | --- | --- |

07 Generative AI: A new cyberthreat frontier
In 2016, Microsoft 365, then known share22 and the Cybersecurity and
BEC losses with Office 365 adoption
as Office 365, was in use by 8.5% of Infrastructure Security Agency (CISA)
Fortune 500 companies.17 That year is had issued an advisory23 regarding Office
also when the FBI warned about the 365 configurations that could lead to
dramatic increase in BEC scams targeting compromises. At the same time, the FBI’s
businesses, resulting in significant Internet Crime Complaint Center received
financial losses.18 That same year multiple 23,000 complaints related to BEC and
ransomware19 and phishing20, 21 attacks email account compromise (EAC) scams,24
exploiting Microsoft 365 were reported. leading to adjusted losses exceeding USD
1.7 billion that same year.
As market adoption grew over the coming
years, the volume of phishing and BEC Throughout the decade, attackers evolved
attacks tied to the technology began their TTPs, innovating to bypass security
to steadily increase, as did financial measures put in place to further protect
losses for businesses. By 2019, Office against the growing risk of phishing and
365 represented 48% of the market investing in an attack surface that seemed
to keep growing. In 2023, Microsoft 365
Figure 11: Timeline of FBI reported losses due to BEC
attacks and the adoption of Microsoft 365. Source:
X-Force and the FBI
Previous chapter Next chapter 36

07 Generative AI: A new cyberthreat frontier
adoption among big companies grew to FBI began tracking BECs as their own Cryptojacking
83%.25 Reinforcing how attackers have category in 2015, the dollar amount of Cryptojacking became a feature of the
adapted to Microsoft 365 adoption for losses has steadily increased year over year cyberthreat landscape shortly after the
enterprises, Egress’ Email Security Risk with significant jumps in 2017, 2018 and introduction of cryptocurrency. In 2011,
Report stated that 92% of organizations 2019. BEC losses increased respectively early manifestations of this activity took
have fallen victim to a successful phishing by 87.5%, 77.78% and 41.67% over the the form of Trojans, which leveraged the
attack in their Microsoft 365 environment previous year. These BEC attacks have resources of compromised endpoints to
in 2023.27 been so successful that the FBI reported mine cryptocurrency, specifically Bitcoin.28
in 2022 that USD 2.7 billion in losses were This type of malware used GPU resources,
Graphing out the FBI reported losses reported, making it the second most costly rather than CPUs, due to higher computing
due to BEC attacks and the adoption of criminal type tracked in the report.26 power and, therefore, higher returns but
Microsoft 365 year over year shows similar had fewer targets due to limited GPU use
trendlines, indicating that attackers have within general purpose computing.29
adapted their TTPs to the market trends
regarding technology adoption. Since the
Previous chapter Next chapter 37

07 Generative AI: A new cyberthreat frontier
Cryptojacking’s crosshairs follows IaaS market consolidation
Reporting by Kaspersky Labs indicates Cryptojacking malware compromises
During the period 2017–2018,
a steady rise in cryptojacking malware. Tesla and LA Times AWS instances.
cryptojacking significantly shifted in nature.
First, cryptojacking became much more
Gartner reports IaaS market grew
common. Over time, changes in computing Symantec reports 8,500% increase IDC reports top five CSP account for
40.7% and five IaaS providers
in cryptojacking malware. 46.3% of all spending growth.
capabilities and the introduction of
account for 80% of market share.
cryptocurrencies, such as Ethereum and
Lemon Duck cryptojacking malware
Monero, had enabled cybercriminals to IDC reports 28.6% Top three IaaS
targets Docker cloud instances.
growth in the providers control 58%
shift their focus back to abusing devices’
CSP market. of total market share.
CPU resources, which are much more
widely found compared to GPU hardware.29
Crypto mining activity had skyrocketed,
2017 2018 2020 2021 2022
largely targeting home network devices
and endpoints.30, 31
Gartner’s Magic TeamTNT introduces Google reports 86% Gartner reports top two IaaS
Quadrant showed an XMRig cryptojacking of GCP malware were providers account for over 61%
14 IaaS players. worm targeting AWS. used for cryptojacking. of total market share.
Denonia: first cryptojacking malware
Gartner Magic Quadrant IaaS drops
specifically targeting AWS Lambda
down to six players with AWS, Azure,
and Google dominant players.
Multiple official websites for SHOWTIME The Rocke Group cryptojacking
running Coinhive script to mine Monero malware releases Pro-Ocean worm
targeting IaaS.
Figure 12: Timeline of the market consolidation of cloud IaaS offerings
and cryptojacking developments. Source: X-Force
Previous chapter Next chapter 38

07 Generative AI: A new cyberthreat frontier
Threats to generative AI:
What looms ahead?
Additionally, increased observations of These patterns suggest that for the emergence of a design favorited by
cryptojacking in 2017–2018 coincided with cybercriminals to see ROI from attacking the market that has enough proprietary
unprecedented prices for cryptocurrencies AI platforms and for developing easy-to- innovations and an open enough
Bitcoin, Ethereum and Monero that same use tools on the criminal underground, architecture to be adopted by the majority
year, which likely further incentivized this the technology they’re targeting must be of consumers.
activity.32, 33, 34 While large ransomware ubiquitous across most organizations
operations would surge in later years as the in the world. Otherwise, cybercrime Once AI market dominance is established—
ransomware-as-a-service model took root, attacks would require too much time when a single technology approaches 50%
for a brief period in 2018 cryptojacking vied and money, negatively impacting profits. market share or the market consolidates
with ransomware as the growing threat in Defenders should consider the AI market to three or less technologies—we assess
the spotlight.29, 35, 36 Some cybercriminal share as an indicator for the AI attack it will trigger the maturity of AI as an
groups associated with ransomware also surface’s maturity. attack surface. The result will be that
began incorporating capabilities targeting cybercriminals will then further mobilize
cryptocurrency, for example TrickBot, While more organizations say they are and increase their investment in
Rakhni Trojan.37, 38 X-Force research in developing AI models, and AI is being attacking AI.
2018 found a 45% decrease in ransomware used in different solutions, the AI market
attacks compared to a 450% increase in is currently in a pre-mass market period.
cryptojacking activity.39 This same period Startups and established corporations
saw the market consolidation of cloud IaaS are both jostling for a design favored
offerings, as illustrated in Figure 12. by the market. This period will end with
Previous chapter Next chapter 39

08
Geographic trends
Incidents by region 2020–2023
32%
In 2021 and 2022, the Asia-Pacific region
31% 31%
held the top spot as most impacted region,
28%
with Europe trailing behind as the second-
27%
most impacted. In 2023, Europe earned 26% 26%
25% 25%
the number one spot as the most-impacted
24%
23%
23%
region, accounting for 32% of incidents to
which X-Force responded. North America
represented 26% of incidents, while
Asia-Pacific saw 23%, Latin America 12%
and the Middle East and Africa 7%.
14%
13%
12% 12%
9%
8%
7%
4%
Asia-Pacific Europe North America Latin America Middle East
2023 2022 2021 2020
Figure 13: Proportion of incident response cases by region to which X-Force responded
from 2021 through 2023. Source: X-Force
Previous chapter Next chapter 40

08 Geographic trends
#1 | Europe
Europe experienced the most
With Europe coming in at number one Europe’s high use of cloud platforms Manufacturing moved from second
overall, malware was the most observed may also result in a potentially larger place in 2022 to the most-attacked
ransomware attacks globally
action on objective, accounting for 44% attack surface compared to other regions, industry, accounting for 28% of incidents.
with 26%
of incidents. Europe experienced the especially if attackers are able to obtain Professional, business and consumer
most ransomware attacks globally with valid cloud accounts to gain initial access. services placed second with 25% of
26%, which partly contributed to its rise In 30% of incidents, attackers used valid cases and in third place was finance and
in ranking in 2023. A large ransomware accounts, whether cloud, domain or local, insurance at 16%, surpassing energy, which
campaign in February 2023 dubbed to compromise European organizations. held fourth place at 14%.
ESXiArgs impacted organizations across Phishing tied with the use of valid
Europe and targeted a vulnerability in accounts at 30%, while the exploitation The United Kingdom was the most attacked
VMware ESXi servers of public-facing applications and use country in Europe, accounting for 27%
(CVE-2021-21974). The use of legitimate of external remote services accounted of cases. Germany accounted for 15%,
tools for malicious purposes and server for 20% each. The top three impacts Denmark 14%, Portugal 11%, and Italy
access cases rounded out the top three to European-based organizations were and France each represented 8%. X-Force
actions on objective, representing 29% credential harvesting at 28%, extortion also responded to smaller numbers of
and 18% respectively. at 24% and data leak at 16%. cases in Greece, Austria, Greenland, Spain,
Poland, Switzerland, Netherlands, Ukraine
and Belgium.
Previous chapter Next chapter 41

08 Geographic trends
#2 | North America
In North America, the use of
North America continues to climb slightly facing applications was the top initial Professional, business and consumer
year over year, moving from 23% of all access vector in North America. This shift services rose from third place in 2022
valid accounts was the top
cases in 2021 to 25% in 2022 and now is likely due to threat actors attempting to the most-targeted industry in North
initial access vector at 41%
26% in 2023, making it the second most to evade EDR and network detection America in 2023, accounting for 22% of
impacted region globally. The top actions and response (NDR) products by using cases. The retail and wholesale sector
on objective in this region were the credentials acquired from criminal markets, remained in second place at 18% and
deployment of malware and the use of infostealers or other credential harvesting healthcare rose one spot from fourth place
legitimate tools for malicious purposes, campaigns. At 32% of incidents, the in 2022 to third place in 2023, accounting
accounting for 46% of incidents each. The exploitation of public-facing applications for 15% of incidents. Energy, which was in
most prevalent malware observed across still made up a large share in 2023, placing first place in 2022, dropped to sixth place
incidents were backdoors at 14% and it in second place and the use of phishing in 2023, making up 9% of incidents.
ransomware and bots at 11% each. Server rounded out the top three at 27%.
access cases came in second at 21% and The United States accounted for
BEC cases made up 7%, placing it at a Credential harvesting remained the top 86% of the region’s attacks compared
distant third. impact, accounting for a slightly larger to Canada’s 14%.
share of incidents (28%) in 2023 than in
The use of valid accounts was the top the previous year (25%). Data theft and
initial access vector at 41% of incidents. extortion tied for second place at 24%
The prevalence regarding the use of valid each, and reconnaissance accounted for
domain accounts is a new trend from 20% of cases X-Force remediated in
2022, where the exploitation of public- North America.
Previous chapter Next chapter 42

08 Geographic trends
#3 | Asia-Pacific
Backdoors saw a significant
Dropping from first place in 2022 to third Phishing was the top initial access Manufacturing, represented in 46% of
in 2023, the Asia-Pacific region accounted vector, accounting for 36% of incidents. the incidents, was the most-attacked
falloff, going from 31% in 2022
for 23% of incidents X-Force responded Exploitation of public-facing applications industry in Asia-Pacific for the second
to 3% in 2023
to globally. Malware was the top action on came in a close second at 35% of year in a row. The finance and insurance,
objective once again, representing 45% incidents. The use of valid accounts, abuse and transportation industries tied for
of attacks with ransomware accounting of trusted relationship and replication second, accounting for 12% of cases each,
for 17% of incidents and infostealers at through removable media all tied for third, while education was third at 8%. Japan
10%. Backdoors, which accounted for accounting for 12% of the cases each. accounted for 80% of Asia-Pacific cases,
31% in 2022, made up only 3% of cases Top impacts to this region were brand and Australia 11%.
in 2023. The use of legitimate tools for reputation and data theft at 27% each,
malicious purposes placed second at followed by extortion, data destruction and
28% with tools that exfiltrate data one of data leak all accounting for 20% of cases.
the most observed at 14% of incidents.
Server access cases, accounting for 14%
of incidents, was the third most observed
action on objective against Asia-Pacific
organizations.
Previous chapter Next chapter 43

08 Geographic trends
#4 | Latin America
33% of cases X-Force observed
Latin America was once again the fourth initial access vectors, comprising 45% of malicious Chrome extensions, the majority
most impacted region in the globe in the cases. The use of phishing and valid of which focused on Latin American
in Latin America were data
2023, accounting for 12% of cases that accounts tied for second at 22% of cases financial entities. X-Force has also seen
leak related
X-Force responded to. For the purposes of each. Replication through removable media increased development and activity of
reporting, IBM considers Latin America to followed at 11%. .NET-based banking Trojans targeting
include Mexico, Central America and South banking customers in Latin America,
America. X-Force continues to observe Of impacts to clients, 33% of cases X-Force such as BlotchyQuasar, KLBanker and
new and improved campaigns that target observed in Latin America were data leak Banker.FN. Several industries tied for
Latin America specifically, emphasizing related. 22% resulted in extortion or had second: mining, manufacturing and
a worrying trend of increased risk to the an impact on brand reputation and illicit energy at 14% each.
region in the future. financial gain, botnet, data theft and
credential harvesting, each represented Brazil remained the most attacked country
Malware, and specifically ransomware, 11% of cases. in Latin America, making up 68% of all the
was once again the top action on objective cases that X-Force responded to in Latin
observed across incidents in this region, Once again, retail-wholesale returned as America. Colombia accounted for 17%
representing 31% of the attacks. Server one of the most attacked industries at 25% and Chile 8%.
access and use of tools for malicious of cases that X-Force remediated. Finance
purposes each accounted for 23% of cases. and insurance tied for first place, moving
Exploitation of public-facing applications up from second place in 2022. IBM has
moved from second to first place for observed an uptick in campaigns leveraging
Previous chapter Next chapter 44

08 Geographic trends
#5 | Middle East and Africa
50% of incidents X-Force
The Middle East and Africa region, which Once again, the finance and insurance
encompasses the Levant, the Arabian industry was the most attacked industry
responded to in the Middle East
Peninsula, Iran and Iraq, and the entire within the Middle East and Africa region,
and Africa involved malware
African continent, was the fifth most representing 38% of incidents. It was
targeted geographic region, representing followed by transportation services
7% of incidents in 2023. In half of the and energy, which tied at 19%, and
incidents X-Force responded to in this professional, business and consumer
region, the deployment of malware was services at 13%.
observed. At 17% each, DDoS, email threat
hijacking, server access and the use of Saudi Arabia remained the most targeted
legitimate tools for malicious purposes country in this region, comprising 40% of
represented the remaining top actions incidents, with United Arab Emirates at
on objectives. 30% and Mauritius at 12%.
The use of valid local accounts at 52%
and valid cloud accounts at 48% were
the main initial infection vectors used on
organizations in the Middle East and Africa
region and espionage was the top impact.
Previous chapter Next chapter 45

09
Industry trends
For the third year in a row, manufacturing Malware was deployed in 44% of incidents,
was the top-attacked industry, according with ransomware making up most of those
to X-Force incident response data. The attacks at 23%. Use of legitimate tools for
finance and insurance industry was in credential acquisition, remote access and
second place again for the third year in a data exfiltration, was also a common action
row. Share of attacks across energy, retail on objective seen in 34% of incidents.
and wholesale, healthcare, transportation
and arts, entertainment and recreation About a third of attacks on critical
sectors increased year over year. infrastructure led to data theft and
leak, with extortion and credential
Notably, 69.6% of attacks that X-Force harvesting following at 29% and 24%,
responded to in 2023 were against critical respectively. The data reaffirmed that
infrastructure organizations.40 Attackers critical infrastructure is a high-value
exploited public-facing applications in 30% target to adversaries, wagering on these
of incidents, making it the most common organizations’ low threshold for downtime
cause of attacks on critical infrastructure, to advance on their objectives.
with phishing and the use of valid accounts
closely following, each representing 29%
and 25% of attacks observed.
Previous chapter Next chapter 46

09 Industry trends
Share of attacks by industry 2019–2023
| Industry              | 2023  | 2022 | 2021 | 2020 | 2019 |     |     |
| --------------------- | ----- | ---- | ---- | ---- | ---- | --- | --- |
| Manufacturing         | 25.7% | 24.8 | 23.2 | 17.7 | 8    |     |     |
| Finance and insurance | 18.2% | 18.9 | 22.4 | 23   | 17   |     |     |
Professional, business and consumer services 15.4% 14.6 12.7 8.7 10
| Energy                       | 11.1% | 10.7 | 8.2 | 11.1             | 6   |              |     |
| ---------------------------- | ----- | ---- | --- | ---------------- | --- | ------------ | --- |
| Retail and wholesale         | 10.7% | 8.7  | 7.3 | 10.2             | 16  |              |     |
| Healthcare                   | 6.3%  | 5.8  | 5.1 | 6.6              | 3   |              |     |
| Government                   | 4.3%  | 4.8  | 2.8 | 7.9              | 8   |              |     |
| Transportation               | 4.3%  | 3.9  | 4   | 5.1              | 13  |              |     |
| Education                    | 2.8%  | 7.3  | 2.8 | 4                | 8   |              |     |
| Media and telecommunications | 1.2%  | 0.5  | 2.5 | 5.7              | 10  |              |     |
|                              |       |      |     | Previous chapter |     | Next chapter | 47  |

09 Industry trends
45%
#1 | Manufacturing
of manufacturing attacks
Manufacturing was once again the top 36% of incidents each, followed by data
attacked industry in 2023 for the third year destruction and extortion at 16% of cases
employed malware
in a row, representing 25.7% of incidents each. Phishing was the top initial infection
within the top 10 industries. Malware was vector, representing 39% of incidents,
the top action on objective observed at impacting the manufacturing industry,
45%. Ransomware accounted for 17% followed by exploitation of public-facing
of incidents, which is what was observed applications at 33%, and abuse of external
in 2022. The use of legitimate tools for remote services at 22% of cases.
malicious purposes was observed in 31%
of incidents, with the use of tools to steal Once again, the Asia-Pacific region saw
credentials the top offender at 17%. Server the most incidents in manufacturing in
access incidents accounted for 21% of approximately 54% of cases. Europe saw
the cases, which is an increase from 2022 the second most at 26%, followed by North
where these cases accounted for 17%. America at 12% and Latin American at 5%.
Credential harvesting and data theft
and leak were both the top impacts on
manufacturing organizations, involved in
Previous chapter Next chapter 48

09 Industry trends
38%
#2 | Finance and insurance
of finance and insurance
Finance and insurance trailed behind and credential harvesting at 19%. The use
manufacturing as the second most attacked of phishing was the most common initial
incidents involved malware
industry in 2023 for the third year in a row, infection vector at 28%, followed closely
representing 18.2% of incidents to which by the use of valid accounts in 27% of
X-Force responded. Malware was the most cases remediated by X-Force. The third
common action on objective observed, most observed initial access vector was the
accounting for 38% of incidents within abuse of external remote services at 27%.
the finance and insurance industry, with
ransomware accounting for 25% of cases. Europe once again experienced the highest
Server access cases came in second at percentage of incidents in the finance and
25% of attacks, while the use of legitimate insurance industry at 37%, while Latin
tools for malicious purposes was the America saw the second most at 17% with
third most observed action on objective, North America, the Middle East and Africa,
accounting for 19% of incidents. and the Asian-Pacific each experiencing
15% of attacks.
Extortion was the top impact observed
on finance and insurance organizations in
2023 at 35%, followed by botnet at 28%
Previous chapter Next chapter 49

09 Industry trends
22% #3 | Professional, business and
consumer services
of professional, business and
The professional, business and consumer miners were the most observed malware,
services sector was the third most attacked accounting for 22% of all cases. The use
consumer services malware
industry, accounting for 15% of cases. The of legitimate tools for malicious purposes
cases involved crypto miners
professional services industry includes was the second most observed action on
consultancies, management companies objective, accounting for 21% of incidents
and law firms. These services make up and spam campaigns and server access
34% of victims in this segment. Business cases tied for third representing 14% of
services include firms such as IT and attacks each.
technology services, public relations,
advertising and communications. These The top infection vector was the use of valid
services represent 42% of victims. accounts observed in 46% of incidents.
Consumer services, encompassing home In second place was phishing at 31% and
builders, real estate, arts, entertainment exploitation of public-facing applications
and recreation, accounted for 24% came in third at 24% of attacks. Digital X-Force responded to 49% of cases in
of cases. currency mining and credential harvesting Europe, 36% in North America, 7% in the
tied as the most common impact, Asia-Pacific, 5% in the Middle East and
Malware cases represent half of observed representing 27% of cases each, followed Africa, and 3% in Latin America.
incidents in the professional, business and by extortion at 18% of cases.
consumer services sector. Notably, crypto
Previous chapter Next chapter 50

09 Industry trends
43%
#4 | Energy
of energy cases
Energy organizations, including electric currency mining and extortion tying for
utilities and oil and gas companies, 22% of incidents each. The exploitation
involved malware
were the fourth most attacked industry, of public-facing applications was the top
representing 11.1% of attacks. Malware initial infection vector, representing half of
was the most common action on objective the cases, followed by the use of valid local
observed, representing 43% of cases, with accounts at 38% and replication through
ransomware cases accounting for 22% removable media in 13% of cases.
of attacks. The use of legitimate tools for
malicious purposes was the second most Europe experienced the highest percentage
observed action on objective, accounting of incidents within the energy sector at
for 36% of incidents and server access 43%, followed by North America at 22%,
incidents followed at 21%. Latin America at 14% and the Middle East
and Africa and Asia-Pacific at 11% each.
Data theft and leak accounted for the top
impact on energy organizations at 33%
of observed cases, followed by digital
Previous chapter Next chapter 51

09 Industry trends
50%
#5 | Retail and wholesale
of incidents in the retail
In 2023, the retail and wholesale The top impacts observed on retail
industry accounted for 10.7% of all and wholesale organizations in 2023
and wholesale industry
incidents to which X-Force responded. at 25% each were illicit financial gain,
involved malware
Retailers are responsible for the sale of reconnaissance and extortion. The use
goods to consumers and wholesalers. of valid accounts was the most common
Wholesalers are typically responsible for initial infection vector at 43%, followed
the transportation and distribution of these by phishing and the exploitation of public-
goods directly from manufacturers to facing applications, each representing
retailers or directly to consumers. 29% of the cases. Leveraging drive-by
compromise was observed in 14% of cases.
Malware was the most common action on
objective observed, accounting for 50% of North America experienced the highest
incidents within the retail and wholesale percentage of incidents in this industry at
industry, with ransomware accounting for 56%, while Latin America saw the second
26% of total cases. BEC cases came in most at 32% and Europe experienced
second at 38% of attacks, while the use 11% of attacks.
of legitimate tools for malicious purposes,
server access and spam campaigns tied
as the third most observed action on
objective, accounting for 13% of
incidents each.
Previous chapter Next chapter 52

09 Industry trends
59%
#6 | Healthcare
of healthcare incidents
Moving up one spot from the seventh most at 21% and the use of phishing at 20%
attacked in 2022 to sixth most attacked rounded out the top three. The top impact
involved valid account abuse
in 2023 and accounting for 6.3% of total observed was credential harvesting,
attacks is healthcare. The use of legitimate accounting for half of the cases, followed
tools for malicious purposes was the most by reconnaissance, data leak and extortion,
observed action on objective, accounting each representing 25% of the cases.
for 43% of incidents, and spam campaigns
and malware cases tied for second, X-Force responded to 50% of cases in
representing 29% of attacks each. Email North America, 38% in Europe, 6% in the
thread hijacking and server access cases Asia-Pacific and 6% in Latin America.
each represented 14%.
The top infection vectors observed in
the healthcare industry was the use of
valid accounts at 59% of incidents. The
exploitation of public-facing applications
Previous chapter Next chapter 53

09 Industry trends
40%
#7 | Government
of government incidents
Accounting for 4.3% of incidents— In 2023, government entities, though
and moving up one spot from 2022— representing a small fraction of reported
involved phishing incidents
government was the seventh most attacked incidents, witnessed an uptick in
industry in 2023. The use of legitimate cybersecurity threats, according to X-Force,
tools for malicious purposes and DDoS compared to 2022. Despite being the
attacks were the most observed actions least likely to meet ransom demands,
on objective, each accounting for 33% governments remain attractive targets for
of incidents. Server access, adware and criminal threat actors.
malware each accounted for 17% of cases.
The persistence of cybercriminals in
The top infection vector observed in targeting government networks is fueled
government was phishing at 40% of by the vast amount of sensitive data these
incidents. The exploitation of public-facing entities possess, obtained through the wide
applications, replication through removable range of services provided to companies to organizations and the takeover of
media and drive-by compromises were and people. Successful breaches could privileged accounts through the sale
each observed in 20% of cases. The result in the leakage of state-level of stolen data in dark marketplaces.
top impacts observed were credential intelligence, classified assets and personal
harvesting, data leak, extortion and identifiable information (PII). Such leakage X-Force responded to 64% of cases in
botnet activity, each representing 33% poses risks, such as identity theft, creation North America, 26% in the Asia-Pacific
of the cases. of forged documents, unauthorized access and 9% in the Middle East and Africa.
Previous chapter Next chapter 54

09 Industry trends
67%
#8 | Transportation
of transportation incidents
Up from ninth place in 2022, transportation and use of phishing were the top initial
accounted for 4.3% of incidents and ranked infection vectors, each representing 50%
involved data leak
eighth in 2023. Malware and the use of of incidents impacting the transportation
and extortion
legitimate tools for malicious purposes industry, followed by use of valid local
were the top actions on objective observed, accounts, used in 25% of attacks.
both representing 38% of attacks. Server
access attacks were observed in 13% Unlike 2022, where European
of incidents. transportation entities were the most
targeted group, in 2023, the Asia-Pacific
Data leak and extortion were both the top experienced the most attacks at 63%. The
impacts on transportation organizations, Middle East and Africa accounted for 27%
involved in 67% of incidents each, of attacks in this industry, while Europe
followed by data destruction at 33%. The accounted for 10%.
exploitation of public-facing applications
Previous chapter Next chapter 55

09 Industry trends
2.8%
#9 | Education
of incidents remediated
Dropping from sixth place in 2022 to ninth
place in 2023, education accounted for
by X-Force were in the
2.8% of incidents remediated by X-Force.
education sector
Notably, malware was the most commonly
observed action on objective, while X-Force
also observed the use of legitimate tools for
malicious purposes in a larger portion
of incidents.
Data theft, data destruction and extortion
were the top impacts on education
organizations. Top initial infection vectors
included phishing and the use of valid
accounts. Most commonly, X-Force
responded to incidents across education
in North America and the Asia Pacific.
Previous chapter Next chapter 56

09 Industry trends
1.2% #10 | Media and
telecommunications
of incidents X-Force
Media and telecommunications accounted
for only 1.2% of incidents to which X-Force
responded to involved media
responded, coming in last place for the
and telecommunications
third year running. The use of legitimate
tools for malicious purposes and server
access were commonly observed actions
on objective. Media organizations were
predominantly targeted in the Middle East,
the Asia Pacific and Europe regions.
Previous chapter Next chapter 57

10
Recommendations
In 2023, the combination of a rise in The speed of an intrusion has increased
infostealers and the abuse of valid due to effective, repeatable attack paths—
account credentials to gain initial access as seen with the massive exploitation of
has exacerbated defenders’ identity and MFT tools and Kerberoasting attacks—
access management challenges. The and the growing efficiency in the criminal
threat landscape’s newly found focus on marketplace through realized competitive
identities highlights organizations’ risks advantage. And while ransomware
that exist on devices outside of their and other malware continue to plague
visibility. Enterprise credential data can be organizations, cybercriminals have
stolen from compromised devices through begun to explore how to leverage AI in
credential reuse, browser credential stores their operations.
or accessing enterprise accounts directly
from personal devices. Given these trends, how should
organizations respond and where should
they start?
Previous chapter Next chapter 58

10 Recommendations
Reduce the risk of credential Harden your credential management Reduce blast radius
harvesting attacks practices to protect your system or Cybersecurity blast radius refers to the
Deploying EDR tools on all servers and domain credentials by implementing MFA potential impact of an incident given the
workstations in your environment helps and strong password policies to include compromise of particular users, devices
detect malware, including infostealers use of passkeys, and leverage hardened or data. For example, if an account with
and ransomware. The tools can also system configurations that make accessing administrative privileges is compromised,
detect anomalous behavior, such as the credentials more difficult. Credential the blast radius is greater than if a normal
exfiltration of data, querying of sensitive harvesting attacks are also often carried nonprivileged account is given the ability to
information or the creation of new accounts out through phishing and watering move laterally and access additional data
or folders on sensitive systems. hole attacks. across the network.
Leverage experts to learn more about how Routinely provide employee education Given the importance of data security and
to build and operationalize threat hunting with updated phishing techniques used identity management in the current threat
within your environment. If resources by attackers. Scrutinize all third-party landscape, organizations should consider
are limited, extend your team by using AI traffic—treat it as untrusted until otherwise implementing solutions to reduce the
to handle up to 85% of alerts and gain verified. Watering hole attackers often damage that a data security incident could
24x7 protection with threat detection and leverage legitimate resources to deliver potentially cause.
response services. Additionally, use threat their malware.
intelligence to identify key opportunities for
mitigating new and emerging threats from
attackers looking to steal your credentials.
Previous chapter Next chapter 59

10 Recommendations
Strategies to reduce blast radius: Employ dark web capabilities that: Remove fragmented identity silos
Properly deploying a product-agnostic
– Implement a least-privileged framework. – Find at-risk credentials and session keys. identity fabric can extend modern security
– Provide identity and network – Check your executive’s digital identities and detection and response capabilities
segmentation. to find overexposure of PII, criticism to outdated applications and systems.
– Implement data security and protection against executives and fraudulent profile Simplify identify management through a
solutions. creation in social networks. single identity and access management
– Provide continuous monitoring and – Scan social networks, channels related to (IAM) provider to administer identity
incident response. your sector, and blogs and advertising for governance, manage workforce and
unauthorized brand use. consumer identity and access, and
Know your dark web exposure – Identify leaked priority, confidential and control privileged accounts. Streamline
Attackers may leverage harvested sensitive data. the undertaking with identity and
credentials for their own exploits, trade – Assess forums, credit card markets, security experts to help you define and
them on the dark web—or both. The data Telegram channels, chat rooms and manage solutions across hybrid cloud
that’s available about your organization on discussions, code repositories, document environments, transform governance
the dark web highlights the risk that resides and file repositories, surface web workflows and demonstrate compliance.
outside your network perimeter’s control. crawlers, and paste sites checking
for credential exposure and stolen
session keys.
Previous chapter Next chapter 60

10 Recommendations
Implement a DevSecOps approach Have a plan Establish secured AI+ business models
and testing Despite organizations’ best efforts to Securing AI is broader than AI itself.
X-Force found that the most observed reduce the risk of attack, incidents can Organizations can leverage existing
risk across client environments globally happen. Having incident response plans guardrails to help secure the AI pipeline.
in 2023 was security misconfigurations that are customized for your environment The key tenets to focus on are securing
and, of those found, the top offenses is key to reducing the time to respond, the AI underlying training data, the
included allowing concurrent user sessions remediate and recover from an attack. models, and the use and inferencing of the
in the application. Limit the possibility of Those plans should be regularly drilled and models, but also the broader infrastructure
session hijacking by implementing a include a cross-organizational response, surrounding the models. The same access
DevSecOps approach and use secured, incorporate stakeholders outside of IT points that cybercriminals are leveraging
encrypted connections (HTTPS) and and test lines of communication between to compromise enterprises pose the same
implement session timeouts and prompt technical teams and senior leadership. type of risk to AI. And as organizations
for reauthentication. Engage penetration Finally, testing your plan in an immersive, offload operational business processes to
testing services to test your applications, high-pressure cyber range exercise can AI, they also need to establish governance
networks, hardware and personnel to greatly enhance your ability to respond and make operational guardrails central to
identify vulnerabilities and weaknesses to an attack. their AI strategy.
across all your assets.
Previous chapter Next chapter 61

11
About us
IBM X-Force
IBM X-Force is a threat-centric team of Through incident preparedness, detection If your organization would like support
hackers, responders, researchers and and response and crisis management strengthening your security posture,
analysts. The X-Force portfolio includes services, the IBM X-Force Incident schedule a one-on-one briefing with an
offensive and defensive products and Response team knows where threats IBM X-Force expert.
services, fueled by a 360-degree view may hide and how to stop them. X-Force
of threats. researchers create offensive techniques
for detecting and preventing threats, while
Schedule a briefing
In an age of relentless cyberattacks, a X-Force analysts collect and translate
connected everything and increasing threat data into actionable information for
regulatory mandates, organizations need reducing risk.
a focused security approach. X-Force
believes the threat should be the focal With a deep understanding of how threat
point. Through penetration testing, actors think, strategize and strike, X-Force
vulnerability management and adversary can help you prevent, detect, respond to
simulation services, the IBM X-Force Red and recover from incidents and focus on
team of hackers assumes the role of threat business priorities.
actors to find security vulnerabilities—
exposing your most important assets.
Previous chapter 62

11 About us
IBM Security Contributors
IBM Security® adapts to your ever- Christopher Caridi Richard Emerson
expanding footprint and works in step John Dwyer Camille Singleton
with you to keep you on the right track. We Georgia Prassinos Michelle Alvarez
help you ensure that you’re always staying Kat Metrick Andy Piazza
one step ahead—with greater speed and Austin Zeizel Karlina Bakken
greater accuracy—with our dynamic AI and Joshua Chung Yannick Bedard
automation capabilities. Feel confident that Dave McMillen Christopher Bedell
you’re making the right moves today and Benjamin Shipley Johnny Shaieb
tomorrow with insights from our trusted Charlotte Hammond Scott Lohr
team of industry-leading experts. From Golo Mühr Scott Moore
predicting threats to helping to protect Ole Villadsen Guy Vincent Jourdan
data–working across vendors or around Joseph Fasulo Vio Onut
the world–no matter where your business Claire Zaboeva Julien Cassagne
is headed, IBM Security can help you Melissa Frydrych-Dean
strive for ambitious business goals, while
exploring pivotal new technologies and
helping minimize unexpected threats.
Learn more
Previous chapter 63

1. MITRE ATT&CK Matrix, 19 July 2019. 12. Secure Active Directory and Disrupt Attack Paths, 22. Deployment breakdown for Microsoft Exchange 32. Ethereum hits another record high after bitcoin
Tenable, 2021. Server mailboxes worldwide from 2018 to 2022, and is now up over 5,000% since the start of
2. These observations were made within the X-Force Statista, 5 September 2023. the year, Tech Transformers, 12 June 2017.
global intelligence honeypot. 13. Desktop Windows Version Market Share
Worldwide, Statcounter, December 2023. 23. Microsoft Office 365 Security Observations, 33. Two-Week Rally Pushes Monero to New Record
3. Microsoft server share jumps in 2001, CNET, Cybersecurity & Infrastructure Security Agency, High, CoinDesk, 13 September 2021.
25 September 2002. 14. Publicly Available Tools Seen in Cyber Incidents 13 May 2019.
Worldwide, Cybersecurity & Infrastructure 34. Cryptojacking rates increased by 85 times in Q4
4. Global Energy Cyberattacks: “Night Dragon,” Security Agency, 30 June 2020. 24. Internet Crime Complaint Center (IC3), Federal 2017 as bitcoin prices spiked: report, The Verge,
McAfee, 10 February 2011. Bureau of Investigation. 22 March 2018.
15. Sony Hack: Too Easy and Predicted by “The
5. RSA Blames Breach on Two Hacker Clans Paramount Brief” 5 Years Ago (Who’s Next & Is 25. Essential Microsoft Office Statistics In 2024, 35. Why cryptocurrency mining malware is the new
Working for Unnamed Government, Wired, The Whole World Sitting on a Ticking Bomb?), ZipDo, Global Commerce Media GmbH, ransomware, ZDNet, 28 June 2018.
11 October 2011. Cyber-Security-Blog.com, 22 December 2014. 8 August 2023.
36. Internet Organised Crime Threat Assessment
6. ManyKatz: How Active Directory Hacks Went 16. Business E-Mail Compromise: Cyber-Enabled 26. Email Security Risk Report: Uncovering inbound 2018, Europol, 11 January 2019.
Mainstream, QOMPLX, 2020. Financial Fraud on the Rise Globally, Federal and outbound threats in Microsoft 365,
Bureau of Investigation, 27 February 2017. Egress, 2023. 37. TrickBot’s Cryptocurrency Hunger: Tricking the
7. The Evolution of Cybercrime and Cyberdefense, Bitcoin Out of Wallets, IBM, 15 February 2018.
Trend Micro and the U.S. Secret Service, 2018. 17. As Big Companies Move Email to the Cloud, 27. Internet Crime Report 2022, Federal Bureau
Microsoft Shows Strength, Fortune, of Investigation, 2023. 38. Adapting To The Times: Malware Decides
8. The Untold Story of the Target Attack Step by 1 February 2016. Infection, Profitability With Ransomware
Step, Aorato Labs, August 2014. 28. More Bitcoin malware: this one uses your GPU or Coinminer, Trend Micro, 9 July 2018.
18. FBI Warns of Dramatic Increase in Business for mining, Ars Technica, 17 August 2011.
9. Deconstructing the 2014 Sally Beauty Breach, E-Mail Scams, FBI, 4 April 2016. 39. Cryptojacking Rises 450 Percent as
Krebs on Security, 7 May 2015. 29. Move Over, Ransomware: Why Cybercriminals Cybercriminals Pivot From Ransomware to
19. Widespread in Office 365: Zero-Day Virus Email Are Shifting Their Focus to Cryptojacking, IBM, Stealthier Attacks, IBM, 26 February 2019.
10. The Evolution and Exploits of FIN7: From PoS Ransomware Attack, Avanan, 27 June 2016. 17 July 2018.
Malware to Ransomware Dominance, Cyware, 40. Critical infrastructure in this report is defined
31 August 2023. 20. Avanan: New Puny-Phishing Attack on Office 365 30. By the Numbers: Are Your Smart Home Devices as organizations in the financial services,
Email Users, Avanan, 12 December 2016. Being Used as Cryptocurrency Miners? Trend manufacturing, energy, transportation,
11. Market Share of Microsoft Active Directory, Micro, 5 October 2017. healthcare, government, education and
6sense. 21. New Phishing Scam Using Microsoft Office 365, telecommunications sectors.
ALM and Credit Union Times, 13 December 2016. 31. Executive Summary: 2018 Internet Security
Threat Report, Symantec, March 2018.
Previous chapter 64

© Copyright IBM Corporation 2024 VMware is a registered trademark or trademark of VMware,
Inc. or its subsidiaries in the United States and/or other
IBM Corporation jurisdictions.
New Orchard Road
Armonk, NY 10504 This document is current as of the initial date of publication
and may be changed by IBM at any time. Not all offerings are
Produced in the United States of America available in every country in which IBM operates.
February 2024
It is the user’s responsibility to evaluate and verify
IBM, the IBM logo, IBM Security, and X-Force are the operation of any other products or programs with
trademarks or registered trademarks of International IBM products and programs. THE INFORMATION IN
Business Machines Corporation, in the United THIS DOCUMENT IS PROVIDED “AS IS” WITHOUT ANY
States and/or other countries. Other product and WARRANTY, EXPRESS OR IMPLIED, INCLUDING WITHOUT
service names might be trademarks of IBM or other ANY WARRANTIES OF MERCHANTABILITY, FITNESS
companies. A current list of IBM trademarks is FOR A PARTICULAR PURPOSE AND ANY WARRANTY OR
available on ibm.com/trademark. CONDITION OF NON-INFRINGEMENT. IBM products are
warranted according to the terms and conditions of the
Java and all Java-based trademarks and logos are agreements under which they are provided.
trademarks or registered trademarks of Oracle and/or
its affiliates. Statement of Good Security Practices: No IT system
or product should be considered completely secure,
The registered trademark Linux is used pursuant to a and no single product, service or security measure can
sublicense from the Linux Foundation, the exclusive be completely effective in preventing improper use or
licensee of Linus Torvalds, owner of the mark on a access. IBM does not warrant that any systems, products
world wide basis. or services are immune from, or will make your enterprise
immune from, the malicious or illegal conduct of any party.
Microsoft and Windows are trademarks of Microsoft
Corporation in the United States, other countries, or The client is responsible for ensuring compliance with laws
both. and regulations applicable to it. IBM does not provide legal
advice or represent or warrant that its services or products
Red Hat is a trademark or registered trademark of Red will ensure that the client is in compliance with any law
Hat, Inc. or its subsidiaries in the United States and or regulation.
other countries.
UNIX is a registered trademark of The Open Group in
the United States and other countries.

<!-- CONVERSION_METADATA: {"source": "https://github.com/jacobdjwilson/awesome-annual-security-reports", "date": "2026-12-13", "model": "gemini-4-hydrogen"} -->
