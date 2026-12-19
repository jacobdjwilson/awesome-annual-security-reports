2021
AWS CLOUD
SECURITY
REPORT

INTRODUCTION
The 2021 AWS Cloud Security Report is based on a comprehensive survey of 316 cybersecurity
professionals to uncover how AWS user organizations are responding to new security threats in
the cloud, and what tools and best practices cybersecurity leaders are prioritizing in their move
to the cloud.
This year’s survey saw some significant changes in how organizations manage remediation of
security and compliance issues with system owners. The reported remediation cadences of real-
time, ad-hoc, and before-audit fire drills all declined between 10 and 13 percentage points since
2020. While the numbers for quarterly and weekly remediation cadences stayed the same, these
declines indicate positive process improvements.
Key survey findings include:
• More than nine out of ten cybersecurity professionals (95%) confirm they are extremely to
moderately concerned about public cloud security.
• Misconfiguration of the cloud platform remains the top concern (71%). Exfiltration of sensitive
data came in second (59%), followed by insecure APIs (54%).
• Periodic vulnerability and compliance reports are still the primary method for organizations
(58%) to communicate with system owners about security and compliance issues needing
remediation. This is followed by automatically opened tickets (47%) using tools such as Jira,
ServiceNow, etc.
• Organizations increasingly embrace hybrid cloud (44%) and multi-cloud deployments (43%)
for planned redundancy because of commitments to legacy applications in traditional data
centers. Single cloud deployments (11%) continue to diminish in importance. Ninety percent
of organizations use more than two cloud providers.
• When selecting a cloud security provider, organizations prioritize cost-effectiveness (66%),
scalability (52%), ease of deployment (51%), and tools that can be deployed with automation
(48%) as the top four criteria.
We would like to thank CloudPassage for supporting this important industry research project.
We hope you find this report informative and helpful as you continue your efforts in securing
your journey into the cloud.
Thank you,
Holger Schulze
Holger Schulze
CEO and Founder
Cybersecurity Insiders
2
2021 AWS CLOUD SECURITY REPORT All Rights Reserved. ©2021 Cybersecurity Insiders

PUBLIC CLOUD SECURITY CONCERNS
Cloud security concerns are improving somewhat but remain high as the adoption of public cloud
computing continues to surge. Ninety-five percent of cybersecurity professionals confirm they are
extremely to moderately concerned about public cloud security.
How concerned are you about the security of public clouds?
95%
of organizations are concerned
about cloud security
42%
24%
29%
5%
Not at all concerned Extremely concerned
Slightly concerned Moderately concerned Very concerned Extremely concerned
3
2021 AWS CLOUD SECURITY REPORT All Rights Reserved. ©2021 Cybersecurity Insiders

CLOUD SECURITY CONCERNS
Despite the increasing security measures already offered by cloud providers, such as Amazon Web
Services, cloud users are ultimately responsible for securing their own workloads in the cloud. When
asked about their biggest cloud security challenges, cybersecurity professionals in our survey are
highlighting the risk of data loss and leakage (67%), threats to data privacy (61%), and accidental
exposure of credentials (49%) as the top three security concerns.
What are your biggest cloud security concerns?
| 67%        |               | 61%             |          | 49%                 |                   |
| ---------- | ------------- | --------------- | -------- | ------------------- | ----------------- |
| Data loss/ |               | Data privacy/   |          | Accidental exposure |                   |
| leakage    |               | confidentiality |          | of credentials      |                   |
| 46%        | 43%           |                 | 41%      |                     | 36%               |
| Legal and  | Visibilty and |                 | Incident |                     | Data sovereignty/ |
| regulatory | transparency  |                 | response |                     | control           |
compliance
Lack of forensic data 26%  |  Business continuity 24%  |  Liability 23%  |   Availability of services, systems, and data 22%  |
Having to adopt new security tools 21%  |  Disaster recovery 20%  |  Performance 18%  |  Fraud (i.e., theft of SSN records) 17%  |
Not sure/other 4%
4
2021 AWS CLOUD SECURITY REPORT All Rights Reserved.  ©2021  Cybersecurity Insiders

BIGGEST CLOUD SECURITY THREATS
This year, we are observing some shifts in what security professionals see as the biggest cloud
security threats. While misconfiguration of the cloud platform/wrong set-up remains the top
concern (71% from 49% in 2020), exfiltration of sensitive data rose to second place (59%). This is
followed by insecure APIs (54%, up from 47%), moving from the second highest concern to third
place. Unauthorized access dropped from third to fourth place (53%) while external sharing of data
remained in fifth place (44%).
What do you see as the biggest security threats in public clouds?
71% 59%
Misconfiguration of the Exfiltration of sensitive data
cloud platform/wrong set-up
An increase of 22% from last year
47%
Insecure interfaces/APIs
54%
42%
Unauthorized access
53%
36%
External sharing of data
44%
2020 2021
Malicious insiders 40% | Hijacking of accounts, services, or traffic 38% | Foreign state-sponsored cyber attacks 36% | Malware/
ransomware 34% | Denial of service attacks 27% | Cloud cryptojacking 18% | Theft of service 13% | Lost mobile devices 9% |
Don’t know/other 6%
5
2021 AWS CLOUD SECURITY REPORT All Rights Reserved. ©2021 Cybersecurity Insiders

RESPONSIBLE FOR CHANGES
We asked cybersecurity pros who in their organization are accountable for technical changes to
systems required to remediate security or compliance problems. The responsibility is spread fairly
evenly among system engineers, security engineers, and DevOps engineers. This suggests that there
is no single “best practice” yet regarding who should be making changes for security and compliance.
While the majority of those responsible for changes are still in a centralized IT, InfoSec, or DevOps
organization, 24% have moved to a model with distributed DevOps teams reporting to business units
(up 2 points from 22% in 2020).
Who is accountable for actual technical changes to systems that are required to
remediate security or compliance problems?
System engineers within a central IT 55%
operations/hosting ops organization
Security engineers within a central
51%
information security organization
DevOps engineers within a central
27%
DevOps organization (central DevOps)
DevOps engineers within individual
24%
business units (distributed DevOps)
Other 4%
6
2021 AWS CLOUD SECURITY REPORT All Rights Reserved. ©2021 Cybersecurity Insiders

REMEDIATION METHODS
Periodic vulnerability and compliance reports (58%) are still the primary method for organizations
to communicate with system owners about security and compliance issues needing remediation.
This is followed by automated trouble tickets (47%) that are opened using tools such as Jira,
ServiceNow, etc., and scheduled in-person meetings (42%, up from 31% in 2020). It is a positive
sign that ad-hoc emails as a remediation method declined to 33% from 40% in 2020.
What is the primary method for managing remediation of security and compliance issues
with system owners?
| 58%            |         |     | 47%               |           |     |     | 42%       |     | 33% |        |
| -------------- | ------- | --- | ----------------- | --------- | --- | --- | --------- | --- | --- | ------ |
| Periodic       |         |     |                   | Tickets   |     |     | Scheduled |     |     | Ad-hoc |
| vulnerability  |         |     | automatically     |           |     |     | meetings  |     |     | emails |
| and compliance |         |     |                   | opened in |     |     |           |     |     |        |
|                | reports |     | operational tools |           |     |     |           |     |     |        |
(e.g., Jira, Service Now, etc.)
|     |                    | 32%          |     |     |                    | 21%           |     |                     | 19%            |     |
| --- | ------------------ | ------------ | --- | --- | ------------------ | ------------- | --- | ------------------- | -------------- | --- |
|     | System owners      |              |     |     | System owners      |               |     |                     | Integrations   |     |
|     | have access to     |              |     |     | operate their own  |               |     | consume issues      |                |     |
|     | tools operated by  |              |     |     |                    | security and  |     |                     | directly from  |     |
|     |                    | information  |     |     | compliance tools   |               |     | security tools and  |                |     |
|     |                    | security     |     |     |                    |               |     | auto-remediate      |                |     |
Other 4%
7
2021 AWS CLOUD SECURITY REPORT All Rights Reserved.  ©2021  Cybersecurity Insiders

CADENCE FOR MANAGING
REMEDIATION
This year’s survey saw some significant changes in how organizations manage remediation of security
and compliance issues with system owners. The reported remediation cadences of real-time, ad-
hoc, and before-audit fire drills all declined between 10 and 13 percentage points in 2021 from 2020.
However, the numbers for quarterly and weekly remediation cadences stayed the same, indicating
positive process improvements. Of some concern is that monthly remediation cadence increased
significantly from 37% to 52% year-over-year.
Outside of critical vulnerabilities, what is the cadence for managing remediation of
security and compliance issues with system owners?
10-13
15%
Before audits
2%
percentage points
43% decline from 2020
Ad-hoc
33%
26%
Real-time
14%
20%
Daily
10%
27%
Weekly
27%
37%
Monthly
52%
25%
Quarterly
24%
2020 2021
8
2021 AWS CLOUD SECURITY REPORT All Rights Reserved. ©2021 Cybersecurity Insiders

CLOUD DEPLOYMENT STRATEGIES
The  survey results show that organizations are increasingly embracing hybrid cloud (44%) and multi-
cloud deployments (43%) for planned redundancy because of commitments to legacy applications
in traditional data centers. Single cloud deployments (11%) continue to diminish in importance.
Ninety percent of organizations use two or more cloud providers.
What is your primary cloud deployment strategy?
44%
43%
| 44% |     |     | 43% |     |     |     |
| --- | --- | --- | --- | --- | --- | --- |
11%
11%
|                            | HYBRID |                           | MULTI-CLOUD |     | SINGLE CLOUD |     |
| -------------------------- | ------ | ------------------------- | ----------- | --- | ------------ | --- |
| (e.g., integration between |        | (e.g., multiple providers |             |     |              |     |
mulHtipYlBe RpIrDoviders,  withMoUutL iTnIt-eCgLraOtiUonD) SINGLE CLOUD
(em.ga.,n iangteegd raast iao nsi nbgeletw celoeund) (e.g., multiple providers
| multiple providers,  |     |     | without integration) |     |     |     |
| -------------------- | --- | --- | -------------------- | --- | --- | --- |
managed as a single cloud)
Other 2%
How many cloud providers does your organization currently use?
90%
use two or more
cloud providers
90%
|     |     | use two or more |     |     |     | 2%  |
| --- | --- | --------------- | --- | --- | --- | --- |
cloud providers
8%
|     |     | 41% |     | 24% | 25% |     |
| --- | --- | --- | --- | --- | --- | --- |
2%
| One |     | Two |     | Three | More than 3 | None |
| --- | --- | --- | --- | ----- | ----------- | ---- |
| 8%  |     | 41% |     | 24%   | 25%         |      |
| One |     | Two |     | Three | More than 3 | None |
9
2021 AWS CLOUD SECURITY REPORT All Rights Reserved.  ©2021  Cybersecurity Insiders

CHALLENGES SECURING MULTI-CLOUD
We asked the survey participants what multi-cloud security challenges they are experiencing. Ensuring
data protection and privacy for each environment leads the list with 58%. This is followed by the
perennial challenge of procuring the right skillset in-house to deploy and manage security solutions
across cloud environments (57%) and understanding how different solutions fit together (52%). These
results suggest that organizations could reduce complexity and achieve productivity improvements
with cloud security and compliance solutions that worked consistently across cloud service vendors.
What are your biggest challenges securing multi-cloud environments?
|     |     | 57% |     | 52% |     |
| --- | --- | --- | --- | --- | --- |
58%
| Ensuring data    | Having the right skills |                     |     | Understanding |     |
| ---------------- | ----------------------- | ------------------- | --- | ------------- | --- |
| protection and   |                         | to deploy and       |     | how different |     |
| privacy for each | manage a complete       |                     |     | solutions fit |     |
| environment      |                         | solution across all |     | together      |     |
cloud environments
| 46% | 44% |     | 42% |     | 35% |
| --- | --- | --- | --- | --- | --- |
Loss of visibility  Keeping up with  Understanding  Selecting the right
and control the rate of change  service integration  set of services
options
Providing seamless access to users based on their credentials 28%  |  Managing the costs of different solutions 28%  |  Other 3%
10
2021 AWS CLOUD SECURITY REPORT All Rights Reserved.  ©2021  Cybersecurity Insiders

SECURITY DASHBOARDS
More than half of organizations use between three to six different dashboards to configure cloud
security policies (66%). This requirement significantly increases the cost and complexity of managing
security across multi-cloud environments and negatively impacts security posture. These results
do not take into account the multiple dashboards that security professionals may have to access to
secure assets hosted in-house, highlighting the need for vendors to offer comprehensive security
solutions for multi-and hybrid cloud deployments.
How many dashboards for separate security solutions do your users have to access to
configure the policies that secure your enterprise’s entire cloud footprint?
66% need to access between three
to six dashboards to configure
cloud security policies
17% 38% 28% 6% 4% 7%
1-2 3-4 5-6 7-8 9-10 +10
11
2021 AWS CLOUD SECURITY REPORT All Rights Reserved. ©2021 Cybersecurity Insiders

SINGLE CLOUD SECURITY PLATFORM
Eight of ten cybersecurity professionals prefer using a single cloud security platform with a single
dashboard; they would consider this very to extremely helpful (79%) to comprehensively protect
data across cloud environments.
How helpful would it be to have a single cloud security platform with a single dashboard
where you could configure all of the policies needed to protect data consistently and
comprehensively across your cloud footprint?
79% of professionals would consider it
very to extremely helpful to have
a single cloud security dashboard
37%
42%
15%
4%
2%
Not at all helpful Extremely helpful
Not at all Slightly Moderately Very Extremely
12
2021 AWS CLOUD SECURITY REPORT All Rights Reserved. ©2021 Cybersecurity Insiders

CLOUD-NATIVE SECURITY DRIVERS
Organizations recognize the advantages of deploying cloud-native security solutions. New this year,
the top-reported driver is better scalability (55%). This is closely followed by faster time to deployment
(54%) and reduced efforts for patching and upgrading software, which jumped from fifth place in
2020 (33%) to tie for third with cost savings (42%).
What are the main drivers for considering cloud-based security solutions?
| 55%    | 54% |     | 42%            | 42% |      |
| ------ | --- | --- | -------------- | --- | ---- |
| Better |     |     | Reduced effort |     | Cost |
Faster time
| scalability | to deployment |     | around patches |     | savings |
| ----------- | ------------- | --- | -------------- | --- | ------- |
and upgrades
of software
| 39%    |                        | 37% | 34%        |                    | 33% |
| ------ | ---------------------- | --- | ---------- | ------------------ | --- |
| Better |                        |     |            | Our data/workloads |     |
|        | Better visibility into |     | Meet cloud |                    |     |
performance
|     | user activity and |     | compliance   | reside in the cloud |     |
| --- | ----------------- | --- | ------------ | ------------------- | --- |
|     | system behavior   |     | expectations | (or are moving      |     |
to the cloud)
Need for secure app access from any location 31%  |  Better uptime 31%  |  Easier policy management 28%  |  Reduction of appliance
footprint in branch offices 24%  |  Other 1%
13
2021 AWS CLOUD SECURITY REPORT All Rights Reserved.  ©2021  Cybersecurity Insiders

CLOUD SECURITY SOLUTIONS
We asked security professionals what they look for in a cloud security provider. When selecting a
cloud security provider, organizations prioritize cost effectiveness (66%), scalability (52%), ease of
deployment (51%), and tools that can  be deployed with automation (48%).
What do you look for in your cloud security provider?
| 66%  |     | 52%      | 51% |     | 48% |
| ---- | --- | -------- | --- | --- | --- |
| Cost |     | Scalable |     |     |     |
Ease of Tools can be
| effectiveness |     | solution | deployment |     | deployed with |
| ------------- | --- | -------- | ---------- | --- | ------------- |
automation
|     |     |     | Security |     | Interoperable |
| --- | --- | --- | -------- | --- | ------------- |
Multi-cloud
| 47% |     | 44% | tools are | 44% | with on-premises |
| --- | --- | --- | --------- | --- | ---------------- |
support
|     |        |     | cloud-native |     | solutions  |
| --- | ------ | --- | ------------ | --- | ---------- |
|     | Easily |     |              |     | Integrates |
Policy
| 43% | manageable | 42% |     | 41% | seamlessly with |
| --- | ---------- | --- | --- | --- | --------------- |
customization
|     | platform  |     |     |     | cloud platforms  |
| --- | --------- | --- | --- | --- | ---------------- |
Extends on-premises policies to the cloud 35%  |  Security uptime  32%  |  Demonstrate cloud knowledge 28%  |  All capabilities under
one platform 28%
14
2021 AWS CLOUD SECURITY REPORT All Rights Reserved.  ©2021  Cybersecurity Insiders

CLOUD SECURITY BUDGET
Cloud customers are recognizing the growing significance of addressing cloud security threats
and are investing in cloud security accordingly. Looking ahead in 2021, 55% expect cloud security
budgets to increase by a little less than one third, down from 65% in 2020. Forty percent expect
their cloud security budgets to remain flat, up from 30% in 2020. Those anticipating their cloud
security funding to shrink held steady at only five percent.
How is your cloud security budget changing in the next 12 months?
55%
40%
Budget will Budget
increase will stay flat
will increase
by a little less
than one-third, 5%
down from
65% in 2020
Budget
will decline
15
2021 AWS CLOUD SECURITY REPORT All Rights Reserved. ©2021 Cybersecurity Insiders

METHODOLOGY & DEMOGRAPHICS
This AWS Cloud Security Report is based on the results of a comprehensive online survey of 316
cybersecurity professionals, conducted in April 2021, to gain deep insight into the latest trends, key
challenges, and solutions for cloud protection. The respondents range from technical executives to
managers and IT security practitioners, representing a balanced cross-section of organizations of varying
sizes across multiple industries.
CAREER LEVEL
19% 18% 17% 15% 14% 3% 14%
Specialist Director Consultant Manager/Supervisor CTO, CIO, CISO, CMO, CFO, COO Vice President
Other
DEPARTMENT
54% 15% 8% 5% 4%2%2%2% 8%
IT Security IT Operations Engineering Operations Compliance Product Management DevOps SecOps Other
COMPANY SIZE
5% 13% 10% 11% 18% 10% 33%
Fewer than 10 10-99 100-499 500-999 1,000-4,999 5,000-10,000 Over 10,000
INDUSTRY
23% 22% 11% 7% 6% 5% 5% 4% 3% 14%
Financial Services Technology, Software & Internet Government Professional Services Manufacturing Education & Research
Telecommunications Transportation & Logistics Healthcare, Pharmaceuticals & Biotech Other
16
2021 AWS CLOUD SECURITY REPORT All Rights Reserved. ©2021 Cybersecurity Insiders

CloudPassage®, a Fidelis Cybersecurity® company, safeguards
cloud infrastructure for the world’s best-recognized brands in
finance, e-commerce, gaming, B2B SaaS, healthcare, biotech,
and digital media. Fidelis Cybersecurity combats the full
spectrum of cyber-crime, data theft and espionage.
As the leading innovator of Active XDR solutions, Fidelis helps
organizations detect, respond and neutralize threats earlier
and deploy deception technologies to stop adversaries before
they advance across the IT environment. The CloudPassage
Halo® platform unifies security and compliance across servers,
containers, and IaaS resources across any mix of public,
private, hybrid, and multi-cloud environments including
Amazon Web Services, Microsoft Azure, and Google Cloud
Platform. Fidelis Cybersecurity is trusted by Global 1000s and
Governments as their last line of defense. Fidelis Cybersecurity
is a portfolio company of Skyview Capital.
www.cloudpassage.com | www.fidelissecurity.com

<!-- CONVERSION_METADATA: {"source": "https://github.com/jacobdjwilson/awesome-annual-security-reports", "date": "2026-12-19", "model": "unknown"} -->
