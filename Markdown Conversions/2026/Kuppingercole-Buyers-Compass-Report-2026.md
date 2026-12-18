# Buyer’s Compass: FRIP Finance

**Organization:** KuppingerCole Analysts AG  
**Report Title:** Buyer’s Compass: FRIP Finance  
**Author:** John Tolbert  
**Year:** 2026  

## Table of Contents

- [Chapter 1: The Challenge](#chapter-1-the-challenge)
  - [Account Takeover (ATO) Fraud](#account-takeover-ato-fraud)
  - [Credit Card Fraud](#credit-card-fraud)
  - [New Account Fraud (NAF)](#new-account-fraud-naf)
  - [Phishing/Vishing/Smishing](#phishingvishingsmishing)
  - [Insider Threats](#insider-threats)
  - [Authorized Push Payment (APP) Fraud](#authorized-push-payment-app-fraud)
- [Chapter 2: The Solution](#chapter-2-the-solution)
  - [How the Solution Works](#how-the-solution-works)
  - [How FRIPs Work](#how-frips-work)
- [Chapter 3: Top Use Cases](#chapter-3-top-use-cases)
  - [ATO Prevention](#ato-prevention)
  - [NAF Prevention](#naf-prevention)
  - [Credit Card Fraud Prevention](#credit-card-fraud-prevention)
  - [Financial Crime Prevention](#financial-crime-prevention)
  - [Scam Prevention](#scam-prevention)
- [Chapter 4: Top Functional Selection Criteria](#chapter-4-top-functional-selection-criteria)
  - [Identity Verification](#identity-verification)
  - [Device Intelligence](#device-intelligence)
  - [Compromised Credential Intelligence](#compromised-credential-intelligence)
  - [User Behavioral Analysis](#user-behavioral-analysis)
  - [Behavioral Biometrics](#behavioral-biometrics)
  - [Bot Detection](#bot-detection)
  - [Name/Watchlist Screening](#namewatchlist-screening)
  - [Analyst UIs, Dashboards and Reports](#analyst-uis-dashboards-and-reports)
  - [Use Case / Capabilities Mapping for Brand Protection](#use-case--capabilities-mapping-for-brand-protection)
- [Chapter 5: Considerations](#chapter-5-considerations)
  - [Architectural Considerations](#architectural-considerations)
  - [Pre-deployment Considerations](#pre-deployment-considerations)
  - [Questions to Ask Vendors during RFPs](#questions-to-ask-vendors-during-rfps)
  - [Recommendations](#recommendations)
- [Chapter 6: Vendor Spotlight](#chapter-6-vendor-spotlight)
  - [Group-IB – Fraud Protection and BioConfirm](#group-ib--fraud-protection-and-bioconfirm)
- [Related Research](#related-research)
- [About KuppingerCole](#about-kuppingercole)
- [Copyright](#copyright)

---

## Chapter 1: The Challenge

Fraud is a major cost to businesses and individuals worldwide. Banking, finance, payment services, and retail are some of the most frequent targets of fraudsters. However, insurance, gaming, telecommunications, healthcare, cryptocurrency exchanges, government assistance agencies, travel and hospitality, and real estate are increasingly targeted because cybercriminals have realized that most online services involve financial value.

The most common types of fraud that financial organizations have to contend with are:

### Account Takeover (ATO) Fraud

ATOs occur when fraudsters gain access to user accounts to execute unauthorized transactions. Tactics used to achieve ATO include using breached passwords and credential stuffing attacks, coercion via social media, distributing malware such as info-stealers and Trojans, executing Adversary-in-The-Middle (AiTM) or browser session hijacking and session token theft, and the abuse of legitimate remote access tools by malicious actors.

### Credit Card Fraud

Credit card fraud is the improper or unauthorized use of credit cards. Common scenarios associated with credit card fraud are when Card-Not-Present (CNP) transactions are processed, or when cards are stolen, counterfeited, or skimmed.

### New Account Fraud (NAF)

NAF, also called Account Opening (AO) fraud, often happens as a result of fraudsters using stolen identities or collections of personal information to create fake accounts that resemble real users. Such fraudulently created accounts can be more difficult to detect, which is an advantage for the attackers. This type involves gathering complete sets of or bits of PII (Personally Identifiable Information) on legitimate persons to construct illegitimate accounts. Educational, financial, government, employment, medical records, and social media can be sources of PII for assembling fake accounts, which are then often used to defraud individuals. Synthetic identity fraud is a subset of NAF in which the malicious actors use artificially generated information, including deepfake documents, photos, voices, and/or video, sometimes coupled with elements of real people’s identities. Fake accounts are also used to abuse promotions, obtain loans, or used as mule accounts to move illegally acquired money around. Financial institutions must comply with Anti-Money Laundering (AML) regulations, Know Your Customer (KYC) requirements, and screen users and accounts against multiple sanctions and Politically Exposed Persons (PEP) lists. These controls help prevent NAF.

### Phishing/Vishing/Smishing

These are attacks on users via email, voice calls and voicemails, and Short Message Service (SMS) texts. These are attempts to get users to give over credentials or personal information or to authorize financial transactions. Examples include shopping scams, fake investment opportunities, appeals for financial help, fake delivery notices, fake invoices, fake utility or other service cutoff notices, fake tax refunds, fake student loan notices, and so forth. Fraudsters are constantly varying their techniques and targets. Many are leveraging Artificial Intelligence (AI), specifically forms of AI based on Large Language Models (LLMs), to write more convincing messages to increase their chances of success. This makes it harder for individuals to discern whether these messages are real or malicious.

### Insider Threats

These are fraudulent activities conducted by employees or contractors who have backend or elevated access privileges in a financial institution. Malicious insiders may transfer money and cover their tracks over a period of time, set up fake user accounts through which to move money, or conspire with fraud rings to bypass identity verification. In some recent cases, individuals have secured employment at financial institutions and then effectively rented out their employee digital identities to multiple competitors and even state intelligence agencies.

### Authorized Push Payment (APP) Fraud

APP fraud occurs when victims are manipulated into approving digital transactions that they believe to be legitimate but are in fact fraudulent. The fraudster tricks the victim into authorizing payments that require step-up authentication, such as One-Time Passwords (OTPs) delivered via SMS or email, mobile authenticator codes, or push notifications.

Scams, in the context of this research, are defined as large-scale fraud operations in which victims lose money or assets. The techniques used to pull off scams can include many of those mentioned above, including phishing in all forms, ATOs, NAF, APP, and social engineering. Some of the most financially damaging scam types include cryptocurrency, dating/romance, investment, travel, and real estate scams. The most notorious scam, called pig butchering, often starts with phishing or squishing, and progresses over the course of months, as the fraudster builds confidence in the intended victim, to defraud the victim of all their savings. These advanced scammers go to great lengths to appear legitimate, using very modern websites with multifactor authentication (MFA) and fronting small investment gains to the victim to convince their mark to go “all-in”, and then the fraudster takes all they have.

---

## Chapter 2: The Solution

### How the Solution Works

### How FRIPs Work

Fraud Reduction Intelligence Platforms (FRIPs) are complex technical systems designed to ingest user behavior and device data, transaction telemetry, and threat intelligence, and evaluate this information against rules and policies to assess the likelihood of fraudulent activity. They generate risk scores and make determinations in real time and return verdicts and/or risk scores to client applications. FRIPs integrate with customer transaction processing and ecommerce systems and increasingly with their Customer Identity and Access Management (CIAM) solutions.

JavaScript and SDKs (Android, iOS, and others) are used to collect user, device, and transactional context information, which is then passed to FRIP services via an Application Programming Interface (API). FRIP solutions process six major types of information related to identity assurance: device intelligence, user behavioral analysis, compromised credential intelligence, behavioral biometrics, and bot detection.

Identity assurance can be provided by Identity Verification (IDV) services. These services can operate at account registration time to verify that the person requesting an account and access is who they purport to be. This is often achieved with mobile app-based technologies that rely on taking selfies and matching the selfie against officially issued identity documents. Given the rise of deepfakes, IDV services must use sophisticated liveness detection techniques, especially those that attempt to evaluate whether the official document is being presented live, to thwart enrollment fraud. Other processes involved in identity assurance include validating address, phone numbers, and other records, searching against sanctions and PEP lists as described above, and comparing known user behavioral baselines to IDV session behaviors.

The crux of a FRIP is the risk engine. The risk engine receives the user, device, and transaction contexts and evaluates this information against policies to yield and return decisions and/or scores and reason codes. Risk engines use complex rules and ML-based detection models to find anomalies and classify malicious behaviors. Some, but not all, FRIP solutions allow knowledgeable customers to tailor detection rules and models.

FRIP solutions must provide analyst interfaces, case management, and reporting for fraud managers and executives.

Device intelligence is the harvesting of user device details via Software Development Kits (SDKs) or JavaScript and analyzing this data to find anomalies and indicators of compromise. Device attributes examined include device type, device fingerprints, device reputation, International Mobile Equipment Identity (IMEI) / Subscriber Identity Module (SIM) identifiers, IP addresses, geo-locations, Wi-Fi or Mobile Network Operator (MNO) site information, browser user agents, operating system versions, applications installed, presence of device security software, presence or evidence of malware, and so on.

User behavioral analysis is the ongoing process of examining events and contexts such as login attempts, login locations, login times, browser history, site interaction history, transaction history, and current transaction details, including transaction amounts, types, payees, items purchased, and more.

Compromised credential intelligence helps answer questions such as “has this credential known to have been recently compromised?” or “has this credential been used for fraud at other sites?”. Some FRIP vendors aggregate credential intelligence from across their customer bases. Others receive and process such information from third-party services such as Have I Been Pwned or industry consortia, although this is still uncommon. The Shared Signals Framework of the OpenID Foundation should help promote the safe interchange of compromised credential intelligence in the future.

Behavioral biometrics provide the ability to analyze metrics of users’ physical interactions with devices for comparison against registered samples. For desktop/laptop computers, this usually involves downloading JavaScript from the customer site into the browser to capture information on keystroke and mouse usage; for mobile devices, this may involve building a mobile app using a special vendor-provided SDK that allows for collection of information on things like screen pressure, swipe analysis, and gyroscopic orientation. Innovative vendors go beyond the basic attributes described above and can make predictions about fraudulent intent based on extrapolations and aggregations of this type of data.

Bot detection is the evaluation of pertinent cyber threat intelligence on botnet activities, request context behavior, and behavioral biometrics to determine on a per-session basis whether a real user or a bot is requesting the action. Some FRIP solutions allow for granular bot management, as not all bots are bad. Bot management capabilities include issuing challenges, redirection suspicious traffic, and throttling requests. Innovation in this area involves extensive use of ML detection methods, unobtrusive techniques for challenging suspected bots, and highly configurable response options.

---

## Chapter 3: Top Use Cases

The financial industry has long been a top target for fraudsters for obvious reasons. All other industries are afflicted by many forms of fraud as well. Thus, there are some similar use cases between the financial industry and others, but the finance industry typically has some of the most stringent requirements. Other industries are adopting fraud prevention features that were pioneered for the finance industry.

### ATO Prevention

ATO attacks target business users and consumers both. Most often the motivation is stealing money or any assets that can be converted into money, such as points in customer loyalty programs. All organizations must strive to prevent ATO fraud that occurs as a result of compromising the end user, both B2B customers and consumers. Examples of mechanisms that can lead to customer compromise are compromised credentials on the dark web, credential stuffing attacks, SIM swaps, AiTM/cookie theft/session hijacking, malicious links inserted on websites, and malicious banking overlay apps/info-stealer/trojan malware, and even legitimate remote access tool usage. The FRIP functions that serve to deter ATOs include compromised credential intelligence, device intelligence, User Behavioral Analysis (UBA), behavioral biometrics, and bot detection.

### NAF Prevention

Banks, fintechs, and credit card issuers must not only protect their customers from new account fraud that may lead to customer loss, but also to ensure that they comply with the aforementioned AML regulations and requirements to perform KYC and name/watchlist screening. Strong IDV techniques that incorporate liveness detection mechanisms are needed to prevent the use of deepfakes to create fake accounts and synthetic IDs by fraudsters.

### Credit Card Fraud Prevention

Credit card CNP fraud can happen remotely when fraudsters use cardholders’ information to purchase goods and services online. Credit card fraud can also happen in the physical realm with stolen and counterfeit cards, and through the use of card skimmers on point-of-sale systems or Automated Teller Machines (ATMs). FRIP solutions alert their customers about suspected fraudulent credit card purchases with the right implementation of device intelligence and UBA for detailed transaction risk analysis. Credit card issuers and payment processors seek out the best solutions in this area. Banks that do not issue credit cards will not prioritize this use case during their RFPs.

### Financial Crime Prevention

Financial crimes include money laundering, transacting with sanctioned entities, unauthorized funds transfers, and prohibited employee actions. Financial institutions are subject to different laws in different jurisdictions. The full gamut of FRIP components is needed to address the many types of financial crimes that must be guarded against.

### Scam Prevention

Scams are increasing in frequency and severity. Some countries are mandating banks and other financial institutions by law to help prevent their customers from getting scammed. Detecting scams can be complex and difficult, and is not foolproof, since fraudsters are constantly changing their tactics. Leading-edge FRIP solutions apply exhaustive device intelligence, UBA, and behavioral biometrics to detect if users are being coerced by fraudsters. Innovative products can detect when users are engaged in phone or app-based calls (such as social media, Microsoft Teams, Signal, Telegram, or Zoom), infer user hesitation based on input and screen interactions, and alert financial customers to these risks in real time. The most proactive FRIP solutions can interrupt the flow of the scam by asking users questions such as “What is the purpose of the transaction?”, “How did you meet the person?”, “How long have you known them?”, “Did they communicate by WhatsApp or Telegram?”, “Did they ask you to visit a website or download an app?”, or “Were you given a wallet ID to which to send money?”. These measures help shut down cryptocurrency investment and romance scams.

---

## Chapter 4: Top Functional Selection Criteria

The following section lists and briefly describes the top eight features that FRIP solutions have. In this case, six of the eight links directly to the core components of FRIP services.

### Identity Verification

The solution should include a mobile app and/or SDK that facilitates remote identity verification. The app/SDK should be able to capture selfies and compare them to the digitally stored high-quality photo in the officially issued ID credential, and, using Optical Character Recognition (OCR) or Near Field Communication (NFC) reads, gather other available information from the physical credential. In order to prevent the acceptance of deepfakes, liveness detection should be performed on both the act of taking the selfie and the presentation of the official physical ID. Pre-defined connectors for third-party IDV service providers and other authoritative attribute providers should be available. Many IDV service providers are highly localized and operate within a single country. Therefore, it is necessary to have interoperability with the relevant IDV services wherever the financial institution is doing business.

### Device Intelligence

JavaScript and SDKs are needed for telemetry and intelligence collection from user devices, including laptop and desktop computers, mobile phones and tablets, and consumer IoT devices, such as smart speakers and Set-Top Boxes (STBs). Device attributes examined include device type, device fingerprints, device reputation, IMEI/SIM identifiers, IP addresses, geo-locations, Wi-Fi or MNO site information, browser user agents, operating system versions, applications installed, presence of de-vice security software, presence or evidence of malware, and so forth.

### Compromised Credential Intelligence

Knowing if a compromised or suspicious credential has recently been used for fraud, or if the account has had multiple login failures, or has been exposed on the dark web is a useful factor in determining risk levels at subsequent login and transaction times. Most FRIP vendors currently implement in-network compromised credential intelligence, looking at information across their ecosystem of customers. Forward-thinking vendors actively survey the dark web for near real-time breached credentials. A few vendors actively participate in compromised credential intelligence signals sharing across industry consortia, or partner with national and international law enforcement organizations.

### User Behavioral Analysis

UBA relies on both real-time data collection and examination of past user behavior. Transaction time context should include (where permissible by law) login information, environmental attributes, and past transaction details. Unsupervised ML algorithms are often used for outlier detection, and supervised ML can speed up classification. Alternatively, some solutions use Deep Learning (DL) for these operations. There should be sufficient information to develop per-user normalized baselines of activities such that the FRIP system can adequately identify anomalies that might indicate fraud in action, including situations ranging from ATO attempts, CNP-type credit card fraud, and scams.

### Behavioral Biometrics

JavaScript and SDKs are also the deployment method that enable behavioral biometrics: the analysis of individual user’s patterns of interacting with their devices to build profiles, or “digital fingerprints”, that are sufficiently unique to be able to distinguish them from other users on a single device, and even to be able to identify a known user on a new device. Behavioral biometric modalities include keyboard/mouse usage analysis for computers, and touchscreen, gyroscope, and accelerometer analysis on mobile devices. Inventive FRIP vendors and behavioral biometrics specialists are finding new modalities by leveraging additional sensors on devices, such as ambient sound and lighting analysis and power consumption analysis. Such techniques are not available in all situations because privacy regulations may preclude implementation and users may choose not to enable this type of data tracking.

### Bot Detection

FRIP solutions need to be able to discern when bots are attempting to login and transact as opposed to real human activity. Behavioral biometrics, as described immediately above, form one of the main lines of defense against bots. Because bots are programmed, their digital interactions can have tell-tale signs of automation. However, bot operators are continually trying to one-up bot detectors by introducing a growing number of human-like elements into their bots. Using embedded pixels on customer sites is an older and less effective bot detection method. Some FRIP vendors have active threat research teams that develop and update bot activity signatures, which their solutions then use to look for bots interacting with their customers’ digital estates. A combination of behavioral biometrics and internal threat research makes the most effective bot detection solution.

### Name/Watchlist Screening

Although name/watchlist screening may be considered a subset of functionality under IDV, it is significant enough to give it a rating category itself. This is because not all IDV services actually offer name and watchlist screening, even as part of their AML/KYC solutions. Some vendors allow customers to build name/watchlist screening into their workflows via orchestration, but the customer may be responsible for gathering and validating the data to be evaluated, or the customer would have to procure a separate name/watchlist screening service and integrate it into the broader FRIP workflow. For banks and fintechs that need name/watchlist screening, or would like to upgrade their own homegrown solutions, this is an important metric to consider.

### Analyst UIs, Dashboards and Reports

Many FRIP solutions offer integrated dashboards that provide upfront visual information about their current environment, reports about historical performance and cases, and can serve as the jumping off point for investigations. Information should be laid out logically and yet be configurable by customers to meet their own needs. Analyst user interfaces should include case management, a query interface, map/timeline, and identity/transaction graph views. Not all vendor solutions have these features, especially the identity/transaction graph view, but these features can expedite investigations. Cutting-edge products in this space include the use of LLMs for automatic case description and report generation and may support Natural Language (NL) queries.

### Use Case / Capabilities Mapping for Brand Protection

![Use Case and Capabilities Mapping Matrix for Brand Protection charting Relative Importance along the vertical axis across five use cases (ATO Prevention, AO Fraud Prevention, Credit Card Fraud Prevention, FinCrime Prevention, Scam Prevention) and eight capabilities (IDV, UBA, Credential Intel, Device Intel, Behavioral Biometrics, Bot Detection, Name/Watchlist Screening, Analyst UI, Policy Builder & Dashboard).]

---

## Chapter 5: Considerations

Banks, fintechs, payment processors, and card issuers need to be mindful of architectural and deployment considerations throughout the procurement process. What follows is a short list of things to think about as RFI and RFP processes start.

### Architectural Considerations

#### Deployment

The backend parts of FRIP solutions are generally delivered as SaaS. Most vendors utilize one or more public IaaS providers across multiple data centers for scalability and performance. Some offer on-premises or private cloud deployments. If your organization requires or prefers the latter deployment model, check which vendors still offer those options to quickly eliminate those that are SaaS-only. Inquire as to where vendors have datacenters, and if data residency is guaranteed if the locales in which your business operates require this.

#### Integrations and Interoperability

APIs and message queues are the primary means by which customer Line of Business (LoB) applications, customer security infrastructure, CIAM, and third-party product or service integrations are achieved. REST APIs and message queues are nearly ubiquitous. Other communications standards supported may include Webhooks, WebAuthn, and GraphQL for contemporary applications. Nearly all vendors output risk evaluation results as scores, and most offer reason codes or detailed explanations to customers. Some solutions can provide risk decisions, allowing the customer to more completely outsource the logic if desired. Some vendors can package risk decisions or scores as JWT claims, OAuth2 grants, OIDC flows, or SAML assertions. Some solutions support syslog and Common Event Format (CEF) for Security Information and Event Management (SIEM) interoperability.

### Pre-deployment Considerations

#### Do you have a modern, API-driven Customer IAM system in place?

Many CIAM services have integrations with FRIP services. Check to see if the default integrations meet your organization‘s requirements. If not, inquire as to how to connect your CIAM to the FRIP service in question (generally via dedicated connectors or REST APIs). A small subset of CIAM systems have basic to intermediate level FRIP services. Integrations between CIAM and FRIP systems are increasing due to customer demand.

#### Can your payment processing or other transaction processing applications interoperate with the FRIP service?

Almost all FRIP solutions are SaaS, and the primary means for interacting with them is via APIs, similar to CIAM solutions. In order to use a FRIP service, your development team will have to do some coding. Check for the completeness and quality of API documentation during the RFP process. The best solutions will offer approved code snippets for easy integration.

### Questions to Ask Vendors during RFPs

The following are some beginning questions that you can ask prospective vendors during Request for Information (RFI) and/or Request for Proposal (RFP) processes. RFPs should go into detail about your organization’s specific technical requirements and use cases.

#### Which sections of the finance industry does your company focus on?

Some vendors focus on banking, while others specialize on payments processing, credit card fraud, and fintech use cases. Although this report is broadly aimed at the finance industry, the use cases and technical requirements for solving them can vary substantially. Vendors that are primarily targeting credit card or payment fraud may not have well built out IDV or name/watchlist screening capabilities, for example. If your organization issues cards and has AML/KYC obligations, carefully evaluate solutions that have strong features in all six FRIP areas. Otherwise, consider building a multi-vendor best-of-breed composite solution.

#### Does your solution help customers with regulatory or standards compliance? If so, which ones?

Depending on geography, payments service providers are often subject to PCI-DSS, EMVCo 3DS2, US FFIEC, NY DFS 500, and/or EU PSD2. Organizations that hold consumer or citizen personal information may be subject to various privacy regulations such as the EU’s GDPR, Canada‘s Personal Information Protection and Electronic Documents Act (PIPEDA), California‘s (CCPA), and so on. Financial institutions need to comply with AML and KYC. FRIP solutions can aid their customers in complying with different regulatory frameworks, but not all are equipped for the breadth of regulations that individual customer organizations may encounter.

#### Will the FRIP services under consideration meet your expectations and/or the Service Level Agreements (SLAs) you have with your customers?

Inquire about how much latency adding callouts to the FRIP services will add. Understand each component of your own transaction or payments processing systems and how that will affect the customer experience. Find out what each FRIP solution provider’s SLA is, as well as their uptime and service records for the last few years. In the course of our research, we have found that many of the surveyed companies offer less attractive SLAs and uptime guarantees than we expected.

#### How are your SaaS elements protected from attacks such DDoS, insider threats, and API-specific threats?

Most FRIP solutions delivered as SaaS use IaaS-hosted, Content Delivery Network (CDN), or network provider tools to protect against low layer attacks. This is satisfactory. But FRIP services also need application layer security, best implemented by a Web Application Firewall (WAF) and/or API security gateway. Drill down on the answers you receive because this could affect their uptime. Insider threats are harder to defend against, but you should ask all prospective vendors details about their internal product security, including what authentication mechanisms are required for their system administrators and developers, do they have attribute-based or policy-based access controls in place, have they deployed privileged access management and/or enterprise secrets management, and more. For a thorough list of questions to ask regarding product security, feel free to contact the author of this report.

#### What are the emerging fraud trends that you are seeing?

Fraudsters are constantly innovating, and FRIP solution providers should be aware of their changing tactics. If the FRIP vendor has special expertise in finding and deterring the kinds of fraud your organization is experiencing, then this topic merits further discussion. ATOs are always a top concern, but scams have surpassed ATOs in the last year or so. Dig deep in initial discussions to find out exactly what FRIP companies are seeing, specifically as it pertains to organizations that are similar to yours in terms of business type, primary customer targets, and geographies served.

#### Is Generative AI (GenAI) incorporated into your solutions or is it on the roadmap?

Some FRIP vendors have built LLM functionality into their products for the reasons mentioned above. Others are cautiously testing it before introducing it into their products to assess accuracy and to determine if it in fact improves reporting and investigations. If this is of interest to you, be sure to ask about it.

#### What (else) is on your roadmap?

There are few vendors who have top-notch functionality across all six FRIP component areas. Some are adding IDV capabilities, some are trying to improve device intelligence, and some need to overhaul their dashboards and analyst user interfaces. If any component seems in need of work, inquire if those are roadmap items for that vendor. Bear in mind that, after researching this field for many years, KuppingerCole has noticed that some vendors have the same items on their roadmaps year after year with little improvement.

### Recommendations

Any organization that interacts with consumers, customers, or citizens, whether commercial, non-profit, or government, faces rising risks from many kinds of fraud. Organizations in the finance industry have stronger requirements for IDV and in some cases, AML and KYC, than other sectors. KuppingerCole recommends the use of FRIPs integrated with customer-facing LoB applications.

---

## Chapter 6: Vendor Spotlight

### Group-IB – Fraud Protection and BioConfirm

Privately held Group-IB was founded in 2003 and has its global headquarters in Singapore. Beyond FRIP services, Group-IB offers threat intelligence, Attack Surface Management (ASM), business email protection, and anti-piracy products. Group-IB Fraud Protection has functionality in compromised credential and device intelligence, UBA, behavioral biometrics, and bot detection. Group-IB also ships BioConfirm, a cryptographic per-action confirmation primitive: a biometric-gated hardware-backed elliptic curve keypair in the customer‘s device (Secure Enclave / Android Keystore), integrated with a trusted-display dialog that renders the transaction amount and payee before the biometric signature is obtained. This supports both the European Union Revised Payment Services Directive (PSD2) Strong Customer Authentication (SCA) + dynamic linking (Article 97, Regulatory Technical Standards Article 5) requirements and APP-fraud-resistant consent gating, with audit artifact for non-repudiation. Services are hosted in Group-IB’s own facilities and a public Infrastructure as a Service (IaaS) provider in the Asia-Pacific (APAC), European Union (EU), and North America (NA) regions. The client-side components are instantiated as JavaScript and Android and iOS SDKs. Options for deploying at customer sites or on customer private clouds are available. Subscription costs depend on the number of active users per contract period, with per-transaction fees for the EU PSD2 and EMVCo 3-D Secure version 2 (3DS2) use cases.

Group-IB’s solution can evaluate identity assurance information from third-party IDV sources including GBG, Jumio, and Sumsub. Group-IB itself does not perform name/watchlist screening, and this was a conscious design decision. Group-IB Fraud Protection can orchestrate IDV sources to indirectly aid in AML and KYC compliance. It can provide input to EMVCo 3DS2 ACS (Access Control Server) and perform Transaction Risk Analysis (TRA) for PSD2 use cases.

For credit card fraud protection, the platform can identify and prevent CNP and counterfeit/cloned credit card fraud and card-testing tactics. It addresses chargeback and refund abuse through monitoring and behavioral analysis. Group-IB’s Risk Hub can detect if transaction limits are being approached or exceeded during defined time periods. The solution identifies mule accounts as well as prevents APP and Buy Now-Pay Later (BNPL) fraud. The Risk Hub module can check to see if recipients’ accounts are on denylists in real-time. Group-IB Fraud Protection can detect a wide array of fraud types and scams, including romance and crypto investment scams. The solution can also detect the presence of malicious banking overlay apps.

Group-IB’s threat intelligence product powers the compromised credential intelligence functions. This information is shared with Europol and Interpol. Group-IB’s implementation of device intelligence looks at the full range of available attributes, including IP address and associated reputation, impossible journey checks, Wi-Fi and mobile network information, device ID/type/fingerprint, and it can detect known users on new devices, jailbroken devices, and SIM swap attacks. For UBA, Group-IB’s solution analyzes login attempts, payees, payment frequencies, user profile changes, account creation clusters, and relations to known high-risk accounts. Machine Learning (ML) detection methods power their device intel, credential intel, and UBA functions. The SDKs and JavaScript provide device posture check capabilities plus behavioral biometrics, including the basic keystroke/mouse/touchscreen usage analysis and a few advanced modalities such as ambient light detection and accelerometer patterns. The behavioral biometrics features, in conjunction with signatures and embedded pixels, comprise their bot detection capabilities. Customers can allow- or deny-list bots.

Group-IB Risk Hub automatically flags transactions as high-risk if other related indicators (such as the originating mobile device) are identified as high-risk. It can discover unrelated identities that are associated with suspicious IP addresses and raise the risk level accordingly. Moreover, Group-IB Risk Hub offers a pre-transaction decision API that allows customers to test transactions before actually submitting them. Customers can input rules that enable pre-execution evaluations of complex logic such as testing transaction amounts to see if they are atypical or near monetary limits. Group-IB has the ability to detect if the user is on a call, get the caller ID, and determine if remote access tools are involved. It can share this information with customers’ call center software if configured properly. They have expended considerable research effort to be able to detect anti-detect browsers, which are increasingly used by fraud rings, and virtual camera software, which is used for deepfakes. The risk engine is customer configurable; risk factors can be weighted as needed, and it outputs scores and/or decisions and explanations. It does not output decision results as JSON Web Token (JWT), Open Authorization 2.0 (OAuth2), OpenID Connect (OIDC), or Security Assertion Markup Language (SAML) tokens. Representational State Transfer (REST) is the API type supported, and strong authentication via JWT or OAuth2 is required for API access. The dashboards and fraud analyst interface are well-designed with multiple views, including user, device, and account graphs, to make investigations easier. A connector for Atlassian JIRA is available.

Group-IB have both ISO 27001 and SOC 2 Type 2 certifications. Customers can be required to use MFA methods such as Duo Security/Google/Microsoft/Okta authenticator apps, and Group-IB has an authenticator app as well. They use standard IaaS auto-scaling techniques to meet fluctuating customer demands. Documentation and support are available in English, Spanish, Russian, and Arabic. Initial setup support is provided, and fraud analyst support can be provided by Group-IB’s professional services team. For data privacy, pseudonymization techniques are used.

Group-IB‘s Cyber Fraud Intelligence Platform (CFIP) is a technology platform that allows organizations across banking, payments, e-commerce, gaming, and telecoms to exchange real-time signals on suspicious activity across organizational and geographic borders. Using patented Distributed Tokenization, validated by Bureau Veritas for GDPR compliance, participating organizations share data in tokenized form without exposing underlying personal data, which enables fraud to be detected as early as the account warm-up phase, weeks before traditional methods would identify it. Group-IB‘s CFIP first-in-production deployment is a 50-institution consortium in Central Asia (central banks, regional banks, payment service providers, mobile network operators). Further consortia are in onboarding phases. They have a significant presence in iGaming and other industries. They have customers across Europe, Middle East, Africa (EMEA), APAC, and the Americas. The investigative interface is top-notch, with intuitive map and graph views. Banks, payment processors, fintechs, and merchants in those regions that are looking for advanced financial fraud investigation tools should check out Group-IB’s features in more detail.

![Overview diagram of Group-IB Fraud Protection capabilities across eight categories: IDV, UBA, Credential Intel, Device Intel, Behavioral Biometrics, Bot Detection, Name/Watchlist Screening, and Analyst UI, Policy Builder & Dashboards. IDV and Name/Watchlist Screening are greyed out as capabilities outside Group-IB's Fraud Protection focus.]

**Figure 2:** Overview of Group-IB Fraud Protection capabilities. Greyed-out categories represent capabilities outside Group-IB‘s Fraud Protection focus; Group-IB partners or integrates with specialist providers in these areas where required.

---

## Related Research

- Leadership Compass Fraud Reduction Intelligence Platforms - Finance (2025)
- Leadership Compass Fraud Reduction Intelligence Platforms - eCommerce (2025)
- Scam Detection in Fraud Reduction Intelligence Platforms

---

## About KuppingerCole

Founded in 2004, KuppingerCole is a global, independent analyst organization headquartered in Europe. We specialize in providing vendor-neutral advice, expertise, thought leadership, and practical relevance in Cybersecurity, Digital Identity & IAM (Identity and Access Management), Cloud Risk and Security, and Artificial Intelligence, as well as technologies enabling Digital Transformation. We assist companies, corporate users, integrators, and software manufacturers to address both tactical and strategic challenges by making better decisions for their business success. Balancing immediate implementation with long-term viability is central to our philosophy.

For further information, please contact [clients@kuppingercole.com](mailto:clients@kuppingercole.com).

KuppingerCole Analysts supports IT professionals with exceptional expertise to define IT strategies and make relevant decisions. As a leading analyst firm, KuppingerCole offers firsthand, vendor-neutral information. Our services enable you to make decisions crucial to your business with confidence and security.

---

## Copyright

© 2026 KuppingerCole Analysts AG. All rights reserved. Reproducing or distributing this publication in any form is prohibited without prior written permission. The conclusions, recommendations, and predictions in this document reflect KuppingerCole‘s initial views. As we gather more information and conduct deeper analysis, the positions presented here may undergo refinements or significant changes. KuppingerCole disclaims all warranties regarding the completeness, accuracy, and adequacy of this information. Although KuppingerCole research documents may discuss legal issues related to information security and technology, we do not provide legal services or advice, and our publications should not be used as such. KuppingerCole assumes no liability for errors or inadequacies in the information contained in this document. Any expressed opinion may change without notice. All product and company names are trademarks™ or registered® trademarks of their respective holders. Their use does not imply any affiliation with or endorsement by them.

**KUPPINGERCOLE ANALYSTS AG**  
Wilhelmstraße 20 – 22  
65185 Wiesbaden | GERMANY  

**P:** +49 | 211 - 23 70 77 - 0  
**F:** +49 | 211 - 23 70 77 - 11  
**E:** [clients@kuppingercole.com](mailto:clients@kuppingercole.com)  

[KUPPINGERCOLE.COM](https://www.kuppingercole.com)

<!-- CONVERSION_METADATA: {"source": "https://github.com/jacobdjwilson/awesome-annual-security-reports", "date": "2026-12-12", "model": "gemini-4-hydrogen"} -->
