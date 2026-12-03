FOURTH ANNUAL
2026 App Security
Threat Report
How AI Reset the Economics
of Attacking Apps

Table of Contents
| Section 1: The Two Curves | Section 4: Globalization  |     |
| ------------------------- | ------------------------- | --- |
What This Means for How the Industry Has Been Investing   4 AI Diffusion as the Central Hypothesis   16
| The Three Forces        | 5 North America’s Decline            | 16  |
| ----------------------- | ------------------------------------ | --- |
| Section 2: Convergence  | LATAM’s Outsized Move                | 17  |
|                         | What This Means for AppSec Programs  | 17  |
| What the Data Shows     | 6                                    |     |
Section 5: From Source Code Vulnerabilities to
| Why the Gap Closed    | 7   |     |
| --------------------- | --- | --- |
Runtime Threats
| Instrumentation: the Leading Edge of the Convergence   | 7                                                 |     |
| ------------------------------------------------------ | ------------------------------------------------- | --- |
|                                                        | From Convergence: Rebalance Platform Investment   | 19  |
Unsafe Environment: a Counter-Trend Dip with a
|                          | From Expansion: Recalibrate Vertical Assumptions   | 19  |
| ------------------------ | -------------------------------------------------- | --- |
| Structural Explanation   | 8                                                  |     |
Integrity: The Exception That Proves the Rule   9 From Globalization: Stop Assuming Geographic Insulation   19
|                                       | The Asymmetry the Data Describes   | 20  |
| ------------------------------------- | ---------------------------------- | --- |
| What This Means for AppSec Programs   | 10                                 |     |
Section 6: Methodology
Section 3: Expansion
|                                                 | What is Measured            | 21  |
| ----------------------------------------------- | --------------------------- | --- |
| Automotive: Convergence at the Category Level   | 11                          |     |
|                                                 | Customer Base Composition   | 21  |
Medical Device Connected Apps: The Largest Single-Year Jump  12
|                                                              | What This Dataset Can and Cannot Say   | 22  |
| ------------------------------------------------------------ | -------------------------------------- | --- |
| Financial Services: Acceleration from the Highest Baseline   | 13                                     |     |
|                                                              | Important Notices                      | 22  |
| Telecom: the Force Multiplier                                | 13                                     |     |
| What This Means for AppSec Programs                          | 14                                     |     |
| Digital.ai • 2026 App Security Threat Report                 |                                        | 11  |

Bottom Line
Up Front
AI has reset the economics of attacking applications, and the AppSec investment
posture inherited from the previous decade no longer matches the data it was
built to address.
This report is the evidence for that claim. Three forces — Convergence,
Expansion, and Globalization — describe how the reset is showing up in the
data. The implication for enterprise security strategy follows from the three
forces taken together: the assumptions that calibrated AppSec investment to
platform, vertical, and geography were calibrated to a threat economy that
no longer exists.
Digital.ai • 2026 App Security Threat Report 2

SECTION 1
The Two Curves
In October 2025, a Digital.ai customer Share of Monitored Applications Facing Active Attacks
published an application to the 2022–2026, with frontier AI model releases
app store. One hour and fifty-six 100%
minutes later, our telemetry recorded
the first platform integrity attack
90% 87%
against it. Emulator detection events
83%
followed within four and a half hours.
Tampering attempts within thirty-six. 80%
The window between app store
publication and first hostile contact 70%
65%
is now measured in hours. That
GPT-5
compression is not the story of one
60% 57%
customer or one application. It is 55%
the visible surface of a deeper shift:
GPT-4
AI has created two simultaneous GPT-3.5
acceleration curves in enterprise
2022 2023 2024 2025 2026
software. One is for building it. The
Attack rate (% of monitored applications) AI-enabled attacker capability (stylized index)
other is for attacking it.
The first curve is widely understood
and heavily invested in. Engineering Figure 1: Trajectory of application attack rates, 2022–2026, with AI model
organizations across every vertical release timeline overlay
we monitor are deploying AI-assisted
development tooling, shipping
In 2022, 55% of the applications we The correlation is not the whole
features faster than at any point in the
monitored faced active attacks. In argument, but it is the shape
history of the industry, and treating
2023, that number rose to 57%. In of the argument. Activities that
AI-augmented productivity as a
2024, 65%. In 2025, 83%. In 2026, once required specialized reverse
baseline expectation rather than a
87%. The trajectory is not gradual. It engineers, custom tooling, and
competitive advantage.
bends sharply upward beginning in weeks of manual effort can now be
The second curve has received far 2024 and continues to climb through accelerated through AI-assisted code
less attention. It should receive more 2026, mapping closely to the public inspection, exploit generation, and
because AI has reset the economics release cadence of frontier AI models dynamic analysis scripting. The skill
of attacking applications, and the — ChatGPT-3.5 in November 2022, floor for sophisticated application
AppSec investment posture inherited ChatGPT-4 in March 2023, ChatGPT-5 attacks has dropped. The cost has
from the previous decade no longer in August 2025, and the broader dropped. The time-to-execution has
matches the data it was built to proliferation of capable open-source dropped. The 87% number is what
address. The 2026 Threat Report is and commercial models in the that drop looks like in aggregate.
the evidence for that claim. intervening period.
Digital.ai • 2026 App Security Threat Report 3

The Clock Starts at App Store Publication
For most product organizations, publishing an application to the App Store or
Google Play is a milestone event — the culmination of a release cycle. The 2026
data reframes that milestone. App store publication is now, in operational terms,
a security exposure event.
Threat telemetry from one Digital.ai customer recorded a platform integrity
attack on their application within one hour and fifty-six minutes of the
application becoming available in the store. Emulator detection events followed
within four and a half hours. Tampering attempts followed within thirty-six
hours. The pattern across our broader customer base is consistent: the window
between an application reaching the store and facing its first hostile contact
is now measured in hours, not days, and certainly not the weeks that AppSec
planning cycles have historically assumed.
This compression is not the result of a single technique or a single attacker
population. It is the cumulative effect of automated discovery, AI-assisted binary
inspection, and the increasing efficiency with which attacker tooling can be
pointed at newly published targets. The application does not need to be high-
profile. It does not need to be financial. The default condition for any application
reaching a public store in 2026 is that it will be examined by hostile tooling, and
that examination will begin within hours.
What This Means for How the Industry
Has Been Investing
The dominant investment pattern in application security over the past decade Before AI-assisted reverse
has been source-code analysis. SAST, software composition analysis, and the engineering became a mainstream
broader category of pre-deployment vulnerability discovery serve a real and attacker capability, the practical case
continuing purpose: they tell development teams what is broken in source for application hardening rested on
before it ships. the high-value edge of the application
portfolio — financial services apps,
The 2026 data suggests they are no longer sufficient on their own.
payment apps, the small set of
SAST addresses vulnerabilities in code the organization controls. The problem
targets where an attacker’s
the 2026 data describes is different. It is the problem of an attacker, equipped
expected return justified the weeks
with widely available AI tooling, obtaining a copy of the shipped binary, reverse
of specialist work required to mount
engineering it in an afternoon, mapping the backend APIs it communicates with,
a sophisticated attack. The 2026
and identifying exploitation paths that no source-code review would surface
data indicates that the economic
because the attack does not depend on a vulnerability in the source. It depends
logic underlying that prioritization
on the binary being readable.
no longer holds. When the cost
Application hardening (code obfuscation, anti-tamper, white-box cryptography, of attacking any given application
runtime application self-protection, and resistance to dynamic instrumentation) has collapsed, the population of
is what makes the shipped binary resistant to that workflow. It is the discipline applications that warrant hardening
that addresses the attack surface SAST cannot reach: the surface that exists expands accordingly.
after the application leaves the organization’s infrastructure and enters the
hands of users, attackers, and everyone in between.
Digital.ai • 2026 App Security Threat Report 4

The Three Forces
The body of this report organizes the 2026 findings around three forces that the
data makes visible.
Convergence
1
The platform and category distinctions that have historically driven
AppSec budget allocation are collapsing. iOS and Android attack rates are
now within three percentage points of each other, closing a gap that stood
at twenty-one points in 2023. The assumptions that justified meaningfully
lower hardening investment on Apple’s platform are no longer supported
by the data.
Expansion
2
Verticals that were emerging targets in 2025 are primary targets in 2026.
Connected vehicle apps are now attacked at the same rate as banking
apps. Medical device apps recorded the largest single-year jump of any
vertical we track. The cost-benefit calculation that previously protected
categories with high technical complexity and modest commercial return
has shifted across every vertical we measure.
3 Globalization
The attacker population is no longer concentrated in North America.
EMEA, LATAM, and APAC attack rates have all overtaken NA in 2026 —
the first time this has been true in the history of the report. The diffusion
of frontier AI model access through 2025 is the most plausible explanation
for the convergence.
Each force is independently observable in the data. Together, they support the
thesis that AI has not merely increased attack volume. It has restructured the
economics of attacking applications, and the restructure is the new baseline.
A note on methodology. The 2022 figure cited above was collected on a
different basis than the data published in subsequent Threat Reports, and the
customer base contributing to the dataset has expanded across the period.
Section 6 addresses these continuity questions in detail. The trajectory the data
describes is robust to those caveats; the precision of any single year’s number is
appropriately treated as approximate.
Digital.ai • 2026 App Security Threat Report 5

SECTION 2
Convergence
For more than a decade, application iOS vs. Android Attack Rates by Category, 2026
security investment decisions have
iOS Android
rested on a working assumption: iOS
Any attack
apps face meaningfully less attack
86%
pressure than Android apps, and
89%
hardening budgets should reflect
Unsafe Environment
that gap. The assumption was never
74%
wrong. It was supported by the
84%
data, by the architectural realities of
Instrumentation
the two platforms, and by attacker
55%
behavior that consistently favored the
79%
path of least resistance.
Integrity
The 2026 data falsifies
23%
the assumption.
45%
In 2023, iOS apps faced roughly half
0% 25% 50% 75% 100%
the attack rate of Android apps — a
twenty-one point gap that justified
Figure 2: Application attack rates, 2026, by category (Android vs. iOS)
the 2-to-1 budget allocations common
in mature AppSec programs. In 2026,
iOS apps face 97% of Android’s attack What the Data Shows
rate. The gap has closed to under
The 2026 numbers across the four categories we measure:
three percentage points, and the
trajectory of the closure indicates • Any attack: iOS 86%, Android 89%
that platform difficulty is no longer
• Unsafe environment: iOS 74%, Android 84%
determining where attackers spend
• Instrumentation: iOS 55%, Android 79%
their effort.
• Integrity: iOS 23%, Android 45%
This is the first force the 2026
data makes visible. The platform
and category distinctions that
The headline is the overall convergence. The categories beneath it tell a more
have historically shaped AppSec
textured story. Three of the four point toward the same explanation — that
investment are converging, and
platform difficulty has been eroded by attacker capability — and one resists.
the assumption underneath those
Examining the categories in turn is what gives the convergence finding its
distinctions has expired.
analytical weight.
Digital.ai • 2026 App Security Threat Report 6

Why the Instrumentation: The tooling stack required continuous
adaptation to keep pace with Apple’s
Gap Closed the Leading Edge
operating system and runtime
The structural advantages iOS has of the Convergence changes, and effective use against a
specific application target required
historically held against attackers
iOS instrumentation attacks jumped
the kind of platform expertise that
remain technically real. Apple controls
from approximately 44% in 2025 to
limited the population of attackers
the supply chain, the app store, the
54% in 2026. Android instrumentation
willing to invest in it.
operating system, and the hardware.
dropped slightly, from 81% to 79%, on
These advantages have not gone That barrier has eroded. The Frida
a high base.
away. What has changed is that and Objection ecosystems have seen
attackers no longer need them to be 2025 2026 continued community investment
removed in order to be productive. through 2024 and 2025. AI-assisted
44% scripting has lowered the skill required
AI-assisted reverse engineering does
to point those tools at a specific
not require iOS to be easier than
Android. It absorbs the additional 55% application and extract useful results.
iOS reversing and attacking has
difficulty. A workflow that previously
0% 25% 50% 75% 100%
always benefited from substantially
required a specialist familiar with
longer reversing into modifying into
Apple’s runtime, the Swift and
Figure 3: iOS instrumentation
debugging cycles. This is caused by
Objective-C metadata layers, and the
attack rates, 2025-2026
the need to understand assembly
toolchain idiosyncrasies of Apple’s
while reversing, the tight restrictions
platform can now be supported by
2025 2026
of Mach-O while modifying, and the
an attacker with general reverse
difficulty of iOS sideloading. AI agents
engineering competence and access
81%
can translate assembly faster than
to a capable language model. The
humans can. They can understand
platform is still harder, but the
79%
and modify the binary without
attacker no longer cares as much.
violating Mach-O file format and iOS
The mechanism is the same one that 0% 25% 50% 75% 100%
runtime rules. They will even run the
Section 1 described at the population
Figure 4: Android instrumentation application on a device somewhere
level. When the cost of overcoming
and give you back the runtime logs.
attack rates, 2025-2026
a platform’s defenses drops, the
What was a specialist capability
platform’s defenses matter less in
is becoming standard practice for
target selection. iOS apps are now The ten-point single-year move on
any attacker targeting a high-value
attacked at nearly the same rate iOS is the sharpest move in any attack
iOS application.
as Android apps not because iOS category on either platform across
got worse, but because attacker the period this report covers. That The implication for AppSec
capability got better fast enough move is the clearest signal in the 2026 programs is direct. Anti-debugging,
that the platform difference stopped data of platform difficulty eroding anti-hooking, and dynamic analysis
functioning as a deterrent. under attacker capability. resistance are no longer Android-first
concerns. The category of attack that
The three category-level findings that Dynamic instrumentation — the use
moved most on iOS in 2026 is the
follow are tests of this hypothesis. of tools like Frida and Objection
category most directly addressed by
Two of them confirm it directly and to attach to a running application,
these protections, and organizations
the third confirms it by exception. observe its behavior, modify its
whose iOS instrumentation defenses
execution, and extract its secrets
are materially lighter than their
— has historically been a specialist
Android instrumentation defenses
activity on iOS.
are out of position relative to the
threat data.
Digital.ai • 2026 App Security Threat Report 7

Unsafe Environment: a Counter-Trend 2025 2026
Dip with a Structural Explanation
80%
iOS unsafe-environment attacks dipped slightly in 2026, from approximately
80% in 2025 to 74%. Android stayed roughly flat, from 84% to 84%. 74%
In a year when nearly every other number in the report went up, the iOS unsafe-
0% 25% 50% 75% 100%
environment decline is the kind of data point that invites overinterpretation. The
most likely explanation is not that attackers lost interest. It is that the supply of Figure 5: iOS unsafe-environment
jailbroken iOS devices in the wild has tightened. attack rates, 2025-2026
Unsafe-environment attacks require the device to actually be jailbroken or
convincingly emulated. Apple’s pace of patching has continued to compress the 2025 2026
window between vulnerability disclosure and operating system update, and the
technical difficulty of producing a public jailbreak for recent iOS versions has 84%
constrained the supply of jailbroken devices available to opportunistic attackers.
The metric is now reflecting the iOS device population as much as it reflects 84%
attacker behavior.
0% 25% 50% 75% 100%
A qualifier worth stating clearly: a dedicated attacker can still modify an
application package to run on an unsupported device or operating system Figure 6: Android unsafe-
version. The constraint described above is on opportunistic activity, not on environment attack rates,
committed targeted activity. The dip is real, but it is narrow, and it should not be
2025-2026
read as evidence that iOS unsafe-environment risk has receded materially.
This sub-finding is the one place in this section where the data moves in the
opposite direction from the convergence story. It does not contradict the
broader hypothesis. It indicates that one specific attack category is gated by an
external variable — jailbreak availability — that AI-assisted tooling has not yet
routed around at scale.
Digital.ai • 2026 App Security Threat Report 8

Integrity: The 2025 2026 Building an agent that executes
it reliably is more cumbersome
Exception That
23% than the LLM-assisted workflows
Proves the Rule that have driven the other attack
23% categories upward, and the
Integrity is the category where the
productivity gains attackers have
iOS architectural advantage has 0% 25% 50% 75% 100% realized in instrumentation and
not eroded.
reverse engineering have not yet
Figure 8: iOS integrity attack rates,
Android integrity attacks dropped reached integrity attacks at the
2025-2026
from 51% in 2025 to 45% in 2026. same rate.
iOS integrity attacks were essentially
The pattern is consistent. Where AI
Modifying an iOS application is not
flat, moving from 23% to 23%. The
assists attackers, the iOS-Android
the same class of work as modifying
platform gap on integrity remains
gap closes. Where AI assists
an Android application. Modifying
roughly twenty-two percentage
attackers least, the gap holds. The
Java bytecode and re-signing an
points — almost exactly where
integrity finding does not contradict
APK is well-documented, well-
the overall iOS-Android gap
the convergence hypothesis.
tooled, and accessible to attackers
stood in 2023, before the broader
It refines it.
with general competence. Modifying
convergence began.
a compiled iOS binary requires The implication is that integrity
2025 2026 assembly-level work, navigating the protections — anti-tamper, signature
metadata interdependencies of Swift verification, repackaging detection
51% and Objective-C, and producing an — remain disproportionately
artifact that survives the runtime’s important on Android in 2026,
45% fragility under modification. The iOS and the Android integrity decline
runtime is genuinely less forgiving of is a signal worth watching rather
0% 25% 50% 75% 100% small changes. Producing a tampered than a trend to plan around. The
iOS application that runs reliably is architectural advantage iOS holds in
Figure 7: Android integrity
a workflow problem before it is a this category is real, and the 2026
attack rates, 2025-2026
security problem. data does not yet show it eroding.
It is the only category where this
This workflow is exactly the kind of
remains true.
This is the most analytically important problem AI assistance has been least
finding in Section 2, because it is the effective at accelerating. An LLM is
place where the data tests whether at its strongest when an attacker
the convergence hypothesis actually can interrogate it, extract a piece of
explains what is happening, or insight or code, and apply it. It is at
whether it is a coincidence draped its weakest when the task requires
over a less coherent story. sustained context across many tool
The integrity finding is what boundaries, multiple iterative cycles
makes the difference. of build-test-fail-modify, and the kind
of patience-with-state that current
models do not maintain reliably
across long sessions. An agent could
theoretically execute this workflow.
Digital.ai • 2026 App Security Threat Report 9

What This Means for AppSec Programs
Three implications follow from the convergence finding.
1 First, AppSec budget allocations that still reflect a 2-to-1 Android-to-iOS
hardening ratio are misaligned with the 2026 threat data. Organizations
whose iOS hardening posture is materially lighter than their Android
posture should treat the convergence as a reallocation signal, not as
a finding to monitor.
2 Second, instrumentation resistance is no longer an Android-first concern.
The category of attack that moved most on iOS in 2026 is the category
most directly addressed by anti-hooking, anti-debugging, and dynamic
analysis defenses. iOS apps that lack these protections are exposed to
an attacker capability that did not exist at the same maturity twelve
months ago.
3 Third, integrity protections retain their disproportionate importance on
Android, and the architectural reality underneath that gap is unlikely to
change in the short term. The Android integrity decline is a signal worth
watching. It is not yet a trend.
In 2023, iOS apps faced half the attack rate of Android apps. In 2026, they face
97% of it — and the gap that remains is closing fastest in the most sophisticated
attack category. The assumption underneath a decade of AppSec budget
allocations has expired. The 2026 data is the moment to align hardening
investment with the threat data rather than with the inherited platform hierarchy.
The arrival of the 2026 data is the moment to align hardening investment with
the threat data rather than with the inherited platform hierarchy.
Digital.ai • 2026 App Security Threat Report 10

SECTION 3
Expansion
In 2025, this report could
Attack Rates by Vertical, 2023-2026
meaningfully distinguish between
primary targets and emerging targets. 100%
Financial services and telecom were
90%
primary. Automotive and healthcare
were emerging. The distinction
80%
informed how the AppSec industry
talked about vertical risk and how 70%
organizations within each vertical
60%
calibrated their investment. 2023 2024 2025 2026
In 2026, the distinction has dissolved.
Financial services Automotive Mobile apps connected Telecom
Three of the four verticals we track to medical devices
are now attacked at rates above 86%.
The fourth, telecom, is above 93%.
The expansion is not metaphorical; Figure 9: Application attack rates, 2023-2026, by vertical1
it is measurable, and it is consistent
across every vertical we monitor. Automotive: Convergence at
The argument is that AI lowered the the Category Level
cost of attacking applications, which
In 2025, automotive apps were a rising target. In 2026, they are attacked at
changed the cost-benefit calculation
the same rate as banking apps. The 91% figure is statistically identical to
for attackers across every vertical
financial services.
we measure. The verticals where that
calculation shifted most are the ones Connected-vehicle apps crossed the threshold from convenience feature to
where attack rates moved most. primary control surface, and attacker attention followed. The 2025 report
described automotive apps as an emerging target because they contained
What follows are four cases that test
remote unlock, OTA updates, and charging payments. In 2026, those features are
the claim.
standard. Most major automakers ship apps that can locate, unlock, start, and in
• Financial services: some cases drive a vehicle. The app is the key, the dashboard, and the wallet.
62% > 67% > 87% > 91%
When a single app controls a $40,000 asset sitting in a driveway, the value of
• Automotive: 86% > 91% compromising it is no longer theoretical. The 5-point increase reflects attackers
calibrating to that reality: the apps got more valuable to compromise, so more
• Mobile apps connected to
attackers attempted to compromise them.
medical devices: 78% > 86%
The AI dimension is what makes the convergence with financial services
• Telecom: 91% > 93%
significant rather than coincidental. Automotive apps were historically protected
in part by their technical complexity — vehicle telematics protocols, custom
The largest single-year jump is mobile binary formats, OEM-specific authentication flows. Reverse engineering that
apps connected to medical devices, at complexity required expertise that limited the attacker population. AI-assisted
8 points. The all-time high in FinServ tooling has made the expertise more accessible. The protection that came from
is financial services, at 91%. “this is hard to figure out” has weakened, and the attack rate has converged with
the vertical that was never protected by complexity in the first place.
1. All ∆#pp represent 2025-2026 change
Digital.ai • 2026 App Security Threat Report 11

Medical Device Connected Apps: 100%
The Largest Single-Year Jump
90%
Mobile apps connected to medical devices2 recorded the largest year-over-year
jump of any vertical we track, moving from 78% in 2025 to 86% in 2026 — an 80%
8 point increase. This number is the answer to the question “where is the cost-
benefit calculation shifting most?” 70%
2025 2026
Two factors reinforce each other. The first is the value of healthcare records,
which sell for a multiple of payment card data on dark markets because they
Figure 10: Mobile apps connected
don’t expire the way a card does, they include the identity material needed for
to medical devices attack rates,
downstream fraud, and they unlock prescription, insurance, and care-delivery
2025-2026
scams that pure financial data cannot. The asset has always been valuable. What
changed is what it cost to reach.
The second is the historical investment gap. Mobile app development in this
category has lagged financial services in security maturity. The verticals where
attackers have had to do the most work to extract the most value are precisely
the verticals where AI-assisted tooling produces the largest marginal gains. The
+8 point jump is consistent with attackers discovering that medical-device-
connected apps offer a better return on effort than they did when reverse
engineering required specialized expertise.
When the Consequence isn’t Data Exposure
The 8 point jump warrants separate examination because the consequences
of compromise in this vertical are categorically different from the others in this
report. The apps Digital.ai monitors in this category are not general wellness
software; they are the interface layer for hardware that delivers insulin, monitors
cardiac rhythms, calibrates infusion pumps, and reports continuous glucose data
to clinicians. A compromised app in this category does not expose data alone
— it exposes the integrity of dosing, monitoring, and alerting workflows that
patients and physicians are relying on in real time. The cost-benefit calculation
attackers apply to other verticals applies here as well, but the consequence side
of that calculation includes outcomes that data-exposure breach response was
never designed to address.
2. In prior reports, this category was labeled “healthcare.” The 2026 report refines that label to “mobile
apps connected to medical devices,” which more accurately describes what Digital.ai’s customer base
in this vertical actually deploys. The underlying measured population is consistent with prior years; the
change is one of nomenclature, not scope.
Digital.ai • 2026 App Security Threat Report 12

Financial Services: 100% This is why telecom rates were
already at 91% before AI-driven cost
Acceleration
collapse became a primary mover
from the Highest 80% in the data. The demand was there
before the measurement was. The
Baseline
2026 number reinforces that telecom
Financial services has typically 60% is a permanent priority target, and
been the most attacked vertical 2023 2024 2025 2026 the increase to 93% suggests the cost
we measure. The 2026 number, collapse is now driving incremental
91%, is the highest we have ever attention even at the ceiling of the
Figure 11: Financial services apps
recorded for any vertical we have rate distribution.
attack rates, 2025-2026
tracked over time. Telecom is the vertical that ties
The argument here is different from Telecom: the Force the others together. Attacks on
automotive and healthcare. Financial financial services, healthcare, and
Multiplier
services apps were never protected automotive apps are partly attacks on
by complexity or by attacker Telecom attack rates were already at the telecom apps that authenticate
disinterest. They have always been 91% when we began measuring them them. The expansion is not just that
the highest-priority target. The 2026 in 2025, and rose to 93% in 2026. more verticals are being attacked. It
finding is not that financial services Telecom is the highest-rate vertical in is that the verticals being attacked
became attractive to attackers — the report. are becoming more interconnected
they have always been attractive as authentication and identity flows
The reason is that telecom apps are
— but that the rate of increase has cross categories.
not just targets in their own right.
continued from a baseline that was
They are force multipliers for attacks
already industry-leading. 100%
on other verticals.
The implication for less mature
SIM-swap economics keep telecom
90%
verticals is that the ceiling is not yet
apps under continuous pressure. SIM
visible. Verticals reading this report
swapping remains one of the highest-
and seeing themselves in the +5 to 80%
leverage attacks available because if
+8 point range cannot assume
the attacker compromises the phone
the increase will plateau as they 70%
number, they have compromised the
2025 2026
approach financial services’ level.
SMS-based 2FA on every account that
The most mature vertical we serve
depends on it — financial services
is still accelerating. Figure 12: Telecom apps attack
apps, healthcare patient portals, and
rates, 2025-2026
This is also the data point that most increasingly automotive apps that
directly supports the cost-collapse use phone-based authentication
hypothesis at the population level. for vehicle access. The value of
A vertical that was already getting compromising a telecom app is at
maximum attacker attention is still least partly the downstream value of
seeing more. That is consistent with every account it unlocks. Attackers
a world in which AI has lowered the who cannot reach a banking app
per-attack cost enough that the same directly can often reach it through the
attacker population can mount more carrier app that controls the bank’s
attacks per unit of effort, even against authentication factor.
targets they were already prioritizing.
Digital.ai • 2026 App Security Threat Report 13

What This Means for AppSec Programs
Three implications follow:
1 The distinction between primary and emerging targets has dissolved.
Programs that calibrate hardening investment to a vertical’s historical
threat profile are calibrating to outdated information. The 2026 baseline is
that any vertical with customer-facing applications is a primary target.
2 The verticals that moved most year-over-year — healthcare and
automotive — are the verticals where the gap between threat data and
historical investment is largest. The investment correction those verticals
require is therefore disproportionate to their year-over-year delta. They
are not catching up to a moving target; they are starting from behind.
3 Vertical-specific assumptions about what attackers want and how much
effort they will invest are all downstream of the cost-collapse finding
from Section 1. Programs that treat their vertical as exceptional — that
attackers don’t really target medical devices, that automotive apps are
too obscure to reverse engineer — are operating on assumptions the
data has already falsified.
AI lowered the cost of attacking applications, and the cost-benefit calculation
shifted across every vertical we measure. The verticals where the shift was
largest are the verticals where the rate moved most. The verticals where the
shift will be largest next are the ones whose programs still treat the old
calculation as current.
Digital.ai • 2026 App Security Threat Report 14

SECTION 4
Globalization
For most of the period covered by
our threat report North America has
been the most-attacked region in
our data. The pattern was consistent
enough that organizations in EMEA,
APAC, and LATAM could reasonably
treat geographic distance from the
primary attacker population as a soft
defensive factor. The 2026 data ends
that pattern.
In 2026, North America is the least-
Regional Attack Rates by Geography, 2025-2026
attacked region we measure. EMEA,
2025 2026
LATAM, and APAC all now exceed it.
APAC
The shift is not gradual; it occurred
0.31%
substantially within a single reporting
0.85%
year, and the magnitude of the moves
EMEA
outside North America is larger than
0.53%
any prior year-over-year regional
1.24%
change in the report’s history.
LATAM
The argument is that AI-assisted
0.26%
attack tooling diffused outward
1.15%
from North America through 2025,
NA
and the regional attack data is the
0.41%
trailing indicator of that diffusion.
0.49%
The section examines three sub- 0% 0.5% 1% 1.5%
findings that test this claim — the
EMEA and APAC catch-up, North Figure 13: Application attack rates, 2025-2026, by region
America’s actual decline, and
LATAM’s disproportionate move.
The findings that follow rest on that The 2026 figures:
This is also the section where the
vantage point.
• APAC 0.85% (from 0.31%)
report’s data has its strongest claim
Note that in the following chart we
to a unique vantage point. User- • EMEA 1.24% (from 0.53%)
are tracking the number of application
level instance attack rates, broken
• LATAM 1.15% (from 0.26%)
instance populations as opposed to
out regionally, across protected
the number of applications in the • NA 0.41% (from 0.49%)
applications in production, is the
App and Play Stores. In other words,
kind of measurement that requires
we are measuring all installations of
telemetry from a real population of
The multiples outside North America
an app across end user populations.
monitored apps over time. It is not
range from 2.3× (EMEA) to 4.4×
derivable from public sources, vendor
(LATAM). North America declined by
surveys, or threat intelligence feeds.
16% over the same period.
Digital.ai • 2026 App Security Threat Report 15

AI Diffusion as the Central Hypothesis
Through 2024 and into early 2025, the United States was the largest single
market for consumer-grade frontier AI models. Similarweb traffic data showed
ChatGPT’s US share at roughly 17–19% during that period, with the top five
markets (US, India, Brazil, UK, Indonesia) accounting for approximately 36%
of total traffic.3 Indian usage climbed rapidly through 2025, with the country
reaching ChatGPT’s second-largest market position and OpenAI disclosing 100
million weekly active users in India by early 2026.4 European enterprise adoption
accelerated in parallel: surveys of large European companies showed generative
AI use crossing 65% by 2025.5 Adoption in LATAM and broader APAC followed
on shorter lags than the typical enterprise software diffusion cycle would predict,
with Brazil and Indonesia appearing consistently in ChatGPT’s top traffic markets
through 2025.6
The attacker subset of these user populations (the individuals applying
frontier-model capabilities to reverse engineering, exploit generation,
and dynamic analysis) diffused alongside.
North America’s Decline
North America’s drop from 0.49% to 0.41% is the single regional data point The third is measurement effect.
that the AI-diffusion hypothesis does not fully explain. Diffusion can account The customer base contributing to
for the rest of the world catching up. It does not explain why North America our regional data has shifted across
itself moved backward in a year when nearly every other number in the report the period. If the North American
moved forward. customer mix has moved toward
better-instrumented and better-
Three candidate explanations are worth naming, none of which the data
defended applications faster than
fully resolves.
other regions’ customer mixes, the
The first is defender maturity. North American organizations have had longer
regional comparison may reflect
exposure to the AI-driven threat curve and may have responded with hardening
customer composition as much as
investments earlier than peers in other regions. If those investments are working
attacker behavior.
at the population level, the 2026 number is partial evidence of that response.
The honest position is that the data
The hypothesis is plausible but not testable from this dataset alone — it would
names the question without resolving
require visibility into hardening adoption rates by region, which we do not have
it. The decline is real. The mechanism
at the same resolution as the attack data.
is not yet established.
The second is attacker substitution. The same AI-driven cost collapse that
lowered the cost of attacking applications also lowered the cost of switching
targets. North America-based attackers, observing that international targets
now offer comparable yield with potentially less defender pressure and less law-
enforcement attention, may have shifted attention outward. The decline in NA
attacks would in this case be partly the result of attackers redirecting effort,
not abandoning it.
3. Similarweb, ChatGPT traffic distribution, 2024–2025.
4. OpenAI, February 2026 user disclosure.
5. ISG, 2025 Global 2000 generative AI adoption survey (cited via Glean, “State of AI at Work 2025”).
6. Similarweb, ChatGPT top traffic markets, 2025.
Digital.ai • 2026 App Security Threat Report 16

Two caveats moderate the finding. What This Means for
LATAM is our smallest regional
AppSec Programs
sample, and small-base percentage
moves are noisier than larger-base
Geographic insulation is no longer
moves. Some of the 4.4× is sampling
a defensive assumption that holds.
variance rather than underlying
Organizations whose application
activity change. And the 2025 LATAM
security posture has reflected an
number may have understated true
implicit “we are not the primary
attack rates because of regulatory
target” calibration based on operating
and detection lag in the region. As
outside North America are calibrated
detection capability and reporting
to the previous decade’s threat
practices among LATAM customers
distribution, not to the current one.
mature, part of the 2026 increase
Two specific implications.
represents better visibility into
LATAM’s Outsized
activity that was already occurring. First, regional benchmarking against
Move North American peers — common in
The defensible reading is that LATAM
EMEA financial services and APAC
is now the second-most-attacked
LATAM moved from 0.26% to 1.15%, a
telecom in particular — should now
region in our data, that the move
4.4× increase that is the largest year-
treat North American attack rates
reflects a combination of real activity
over-year move in any regional or
as a floor rather than a ceiling. The
increase and improved detection,
vertical data point in this report.
reference point organizations have
and that the underlying conditions
The most substantively interesting historically used to calibrate their
— established attacker infrastructure
explanation is that Latin America — investment is the lowest-rate region
plus newly accessible AI tooling —
particularly Brazil — has an active in the 2026 data.
make continued elevation likely
and well-documented mobile
rather than transient. Second, organizations operating in
banking malware ecosystem that has
regions with established attacker
historically operated with less law-
infrastructure (LATAM banking, EMEA
enforcement pressure than equivalent
financial services, APAC telecom)
groups in North America or EMEA.
should expect that AI-assisted
Grandoreiro and the broader
tooling reaching attacker populations
family of Brazilian-origin Android
with existing operational capability
banking trojans have demonstrated
produces faster acceleration than
organizational sophistication and
tooling reaching attacker populations
operational continuity over years, not
starting from scratch. The verticals
months. AI-assisted tooling reaching
and regions where attackers were
that population is a particularly
already organized are the ones where
potent combination because the
the cost collapse compounds fastest.
human capital and operational
The expansion of attack rates outside
infrastructure for app-targeting
North America is not a forecast. It is
attacks were already in place.
the 2026 baseline. The question for
The tooling is the marginal addition,
organizations operating outside North
not the foundational capability.
America in 2027 is not whether they
will face attack pressure comparable to
North American peers. It is how their
hardening posture will close the gap
that opened between 2024 and 2026.
Digital.ai • 2026 App Security Threat Report 17

SECTION 5
From Source Code
Vulnerabilities to
Runtime Threats
The 2026 data describes a threat surface that source-level vulnerability
discovery does not address. In other words, SAST is necessary but it is
|no longer sufficient.
SAST examines code the organization controls, before it ships, and identifies
weaknesses the development team can fix. The problem the 2026 data
describes is different. It is the problem of an attacker, equipped with
widely available AI tooling, obtaining a copy of the shipped binary, reverse
engineering it in an afternoon, mapping the backend APIs it communicates
with, and identifying exploitation paths that no source-code review surfaces —
because the attack does not depend on a weakness in the source. It depends
on the binary being readable.
Application hardening — code obfuscation, anti-tamper, white-box
cryptography, runtime application self-protection, and resistance to dynamic
instrumentation — is the discipline that makes the shipped binary resistant to
that workflow. It addresses the attack surface that exists after the application
leaves the organization’s infrastructure and enters the hands of users,
attackers, and everyone in between.
Within the Digital.ai portfolio, the Arxan Security capabilities are the ones
built to address the threat surface this report describes. The category itself
traces back to research conducted at Purdue University in 2001 and to the
foundational patent on guard-based software tamperproofing that Arxan
licensed and commercialized. Today, Digital.ai is the largest provider of
application hardening capabilities in the industry, with the broadest customer
portfolio across financial services, healthcare, automotive, and the other
verticals this report examines.
What follows is a translation of the three forces — Convergence, Expansion,
and Globalization — into the specific actions the 2026 data calls for.
Digital.ai • 2026 App Security Threat Report 18

From Convergence: From Globalization:
Rebalance Platform Investment Stop Assuming
The platform-budget assumption that has shaped a decade of AppSec Geographic
planning has expired. AppSec programs operating with iOS hardening
Insulation
investment materially below Android hardening investment should treat the
convergence as a signal to rebalance, not as a finding to monitor. Geographic distance from the primary
attacker population has worked as
The action is straightforward. Audit the current iOS hardening posture
a soft defensive factor for most of
against the Android hardening posture. Identify the gap. Close it as a
the period this report covers. It has
planning priority for the next budget cycle.
stopped working.
Particular emphasis on instrumentation resistance. The category that moved
The action is to reframe the regional
most on iOS in 2026 — a ten-point single-year jump — is the category most
reference point. Organizations
directly addressed by anti-debugging, anti-hooking, and dynamic analysis
operating outside North America
defenses. iOS applications that lack those protections are exposed to an attacker
should stop using North American
capability that did not exist at the same maturity twelve months ago.
attack rates as a ceiling for hardening
The defensive response is the corresponding hardening capability, applied
investment planning. They should
at the iOS level with the seriousness historically reserved for Android.
treat them as a floor.
Integrity protections retain their disproportionate importance on Android.
Organizations operating in
The architectural reality underneath that gap is unlikely to change in the short
regions with established attacker
term, and Android-side anti-tamper, signature verification, and repackaging
infrastructure — Latin American
detection should remain a planning priority even as iOS investment increases.
banking, EMEA financial services,
The rebalancing is additive, not substitutive.
APAC telecom — should plan
for compounding rather than for
From Expansion:
plateau. The combination of pre-
Recalibrate Vertical Assumptions existing attacker capability and
newly accessible AI tooling is the
The distinction between primary-target and emerging-target verticals has
combination that produced the largest
dissolved. AppSec programs in verticals that were not primary targets two
year-over-year regional move in this
years ago — automotive, healthcare, manufacturing-adjacent industrial, and any
consumer-facing vertical not historically associated with high attacker interest — report’s history. The conditions that
should treat 2026 as the year their threat profile changed. produced that move are not transient.
The action is calibration. Stop benchmarking against historical peer-vertical attack The recommendation is preparation
rates. Benchmark against the 2026 cross-vertical baseline. Treat the assumption rather than specific reallocation. The
that attackers do not really target the category as falsified by the data. regional data is the noisiest in the
For verticals with patient-safety, physical-asset, or critical-infrastructure report, the diffusion mechanism is
dimensions, the calibration extends further. The consequence profile of a still in motion, and the appropriate
successful attack now combines the data exposure that defined enterprise response varies by where an
breach response with the operational exposure that has historically been organization sits in the diffusion
treated as a separate risk category. Medical device app compromise could curve. The honest call to action is that
carry patient-safety implications. Connected-vehicle app compromise carries organizations whose AppSec posture
physical-asset implications. The defensive posture in these verticals needs to
has implicitly relied on geographic
reflect the combined consequence, not the data-exposure consequence alone.
distance from the threat should make
Programs that treat their vertical as exceptional are operating on assumptions that reliance explicit, examine it, and
the data has already falsified. The recalibration is overdue in the verticals stop relying on it.
where the year-over-year delta was largest. It is warranted in every vertical
the report examines.
Digital.ai • 2026 App Security Threat Report 19

The Asymmetry the Data Describes
AI created two simultaneous acceleration curves in enterprise software.
Enterprises are heavily invested in the first (building software). The 2026 data is
the most complete evidence yet available that the second (attacking software)
requires investment commensurate with its acceleration.
The asymmetry is not abstract. The AI-driven productivity gains accruing
to attackers are not a future risk to plan for. They are present in the data,
distributed across every platform, vertical, and region this report examines. The
question is not whether the second curve continues. The data establishes that it
is continuing. The question is whether the AppSec investment response arrives in
time to matter.
AI reset the economics of attacking applications. The economics will not
reset back. The investment posture that recognizes this is the one that will be
defensible looking back from 2027, 2028, and the years that follow.
Digital.ai • 2026 App Security Threat Report 20

SECTION 6
Methodology
The findings in this report are drawn from real-time threat telemetry collected
from applications protected by Digital.ai Arxan Security capabilities and
operating in production environments. We collected telemetry data across
billions of application instances in Q4 2025, and the figures throughout this
document reflect attacker activity observed against monitored applications
during that collection window.
What is Measured
A monitored application is an application instrumented with Digital.ai threat
detection capabilities and reporting telemetry to our analysis infrastructure.
An attack is a discrete event in which monitored telemetry indicates
hostile activity against the application — tampering, repackaging, dynamic
instrumentation, execution in an unsafe environment, or related categories
of adversarial behavior. The percentages cited throughout the report represent
the share of monitored applications that experienced at least one attack event
during the collection window, unless otherwise specified.
The category-level figures (instrumentation, integrity, unsafe environment)
reflect the share of monitored applications that experienced an attack of the
relevant category. The regional figures reflect user-level instance attack rates
within each region — a measurement that captures the share of application
instances in a given geography facing hostile activity, rather than the share
of distinct applications.
Customer Base Composition
Digital.ai protects applications for customers in financial services, gaming,
medical technology, security (including authentication and identity), and many
other verticals. Geographic coverage spans North America, South America,
Europe, the Middle East, Africa, Australia, and Asia.
The customer base has expanded across the period covered by this report.
Comparisons across years should be read with that expansion in mind.
The 2022 figure cited in Section 1 was collected before the current Threat
Report format was standardized and reflects a smaller and differently composed
customer base than the 2026 figure. The trajectory the data describes is robust
across the customer base composition changes, but the precision of any single
year’s number is appropriately treated as approximate. Year-over-year deltas
within the 2023–2026 period are more directly comparable than comparisons
to the 2022 baseline.
Digital.ai • 2026 App Security Threat Report 21

What This Dataset Can and Cannot Say
The dataset measures attacks against applications that customers chose to
instrument with our protections. It is not a random sample of all applications
in the wild. The findings describe the threat landscape as it appears within
a population of applications whose owners have already determined that
protection is warranted. The implication is that the figures may understate the
attack rate against unprotected applications, where attacker activity is more
likely to succeed unobserved.
The regional figures — user-level instance attack rates broken out by geography
— reflect telemetry that is not derivable from public sources, vendor surveys, or
threat intelligence feeds. The findings in Section 4 rest on that vantage point.
Questions About the Data
Questions about methodology, dataset scope, or specific findings can be
directed to the Digital.ai Threat Research team at threat-team@digital.ai.
Important Notices
This 2026 Application Security Threat Report (“Report”) contains analytical Third-party products, tools, datasets,
findings, observations, and forward-looking commentary about the application- and organizations referenced in
security threat environment, the role of AI in attacker capability and economics, this Report — including ChatGPT
and the actions enterprises may consider taking in response. These findings and OpenAI; Frida and Objection;
reflect Digital.ai’s current views as of the publication date and are based on the Similarweb; ISG and Glean; Apple,
telemetry and methodology described in Section 6. Correlations identified in the App Store, and iOS; Android and
Report — including the correlation between frontier AI model releases and the Google Play; and the malware
trajectory of observed attack rates — are presented as analytical observations. families named in Section 4 —
They are not, by themselves, evidence of causation, and the Report should not appear solely for identification,
be read as concluding that any outcome was caused solely or primarily by AI, by commentary, and analytical context.
any particular AI model or vendor, or by any other single factor. Forward-looking All such names and marks are the
observations are inherently uncertain and may differ materially from actual property of their respective owners,
outcomes as a result of changes in the threat environment, attacker tooling, and no endorsement, affiliation, or
AI development and adoption, defender response, platform-security policies, partnership with any third party is
and broader regulatory and market conditions. intended or implied. The Report
is intended to inform enterprise
Findings reported at the vertical (financial services, mobile apps connected
application-security strategy; it is not
to medical devices, automotive, telecom), regional, or platform (iOS, Android)
legal, regulatory, medical, or other
level reflect aggregate patterns within the monitored population. They do not
professional advice, and it does not
characterize, evaluate, or attribute attack activity to any specific identified
establish any standard of care.
customer, product, organization, or individual. References to consequence
Digital.ai undertakes no obligation to
categories — including data exposure, operational exposure, patient-safety
update or revise any statement in the
considerations, physical-asset considerations, and critical-infrastructure
Report as a result of new information
considerations — describe risk categories observed at a population level and
or subsequent events, except as
are not assessments of, or representations about, the security posture of any
required by law.
particular product, manufacturer, or service. The dataset is not a random sample
of all applications in the wild; it measures applications whose owners chose to
instrument them with Digital.ai protections, and year-over-year comparisons
should be read together with the methodology disclosures in Section 6.
Digital.ai • 2026 App Security Threat Report 22

About Digital.ai
Digital.ai enables the world’s most complex organizations to deliver trusted software at AI speed.
By applying agentic AI across the critical stages of software delivery — from planning through security,
testing, and delivery — Digital.ai helps enterprises remove bottlenecks, reduce risk, and improve the flow
of software value to production. Its solutions integrate into existing environments, allowing organizations to
transform to AI-first without disruption. Today, 53% of the Fortune 100 trust Digital.ai to make that happen.
Additional information about Digital.ai can be found at digital.ai and on LinkedIn, YouTube, and X.
Digital.ai • 2026 App Security Threat Report 23

<!-- CONVERSION_METADATA: {"source": "https://github.com/jacobdjwilson/awesome-annual-security-reports", "date": "2026-12-03", "model": "unknown"} -->
