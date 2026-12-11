# FOURTH ANNUAL 2026 App Security Threat Report
### How AI Reset the Economics of Attacking Apps

**Organization:** Digital.ai  
**Year:** 2026  

---

## Table of Contents
- [Bottom Line Up Front](#bottom-line-up-front)
- [Section 1: The Two Curves](#section-1-the-two-curves)
  - [The Clock Starts at App Store Publication](#the-clock-starts-at-app-store-publication)
  - [What This Means for How the Industry Has Been Investing](#what-this-means-for-how-the-industry-has-been-investing)
  - [The Three Forces](#the-three-forces)
- [Section 2: Convergence](#section-2-convergence)
  - [What the Data Shows](#what-the-data-shows)
  - [Why the Gap Closed](#why-the-gap-closed)
  - [Instrumentation: The Leading Edge of the Convergence](#instrumentation-the-leading-edge-of-the-convergence)
  - [Unsafe Environment: A Counter-Trend Dip with a Structural Explanation](#unsafe-environment-a-counter-trend-dip-with-a-structural-explanation)
  - [Integrity: The Exception That Proves the Rule](#integrity-the-exception-that-proves-the-rule)
  - [What This Means for AppSec Programs (Convergence)](#what-this-means-for-appsec-programs-convergence)
- [Section 3: Expansion](#section-3-expansion)
  - [Automotive: Convergence at the Category Level](#automotive-convergence-at-the-category-level)
  - [Medical Device Connected Apps: The Largest Single-Year Jump](#medical-device-connected-apps-the-largest-single-year-jump)
  - [Financial Services: Acceleration from the Highest Baseline](#financial-services-acceleration-from-the-highest-baseline)
  - [Telecom: The Force Multiplier](#telecom-the-force-multiplier)
  - [What This Means for AppSec Programs (Expansion)](#what-this-means-for-appsec-programs-expansion)
- [Section 4: Globalization](#section-4-globalization)
  - [AI Diffusion as the Central Hypothesis](#ai-diffusion-as-the-central-hypothesis)
  - [North America’s Decline](#north-americas-decline)
  - [LATAM’s Outsized Move](#latams-outsized-move)
  - [What This Means for AppSec Programs (Globalization)](#what-this-means-for-appsec-programs-globalization)
- [Section 5: From Source Code Vulnerabilities to Runtime Threats](#section-5-from-source-code-vulnerabilities-to-runtime-threats)
  - [From Convergence: Rebalance Platform Investment](#from-convergence-rebalance-platform-investment)
  - [From Expansion: Recalibrate Vertical Assumptions](#from-expansion-recalibrate-vertical-assumptions)
  - [From Globalization: Stop Assuming Geographic Insulation](#from-globalization-stop-assuming-geographic-insulation)
  - [The Asymmetry the Data Describes](#the-asymmetry-the-data-describes)
- [Section 6: Methodology](#section-6-methodology)
  - [What is Measured](#what-is-measured)
  - [Customer Base Composition](#customer-base-composition)
  - [What This Dataset Can and Cannot Say](#what-this-dataset-can-and-cannot-say)
  - [Questions About the Data](#questions-about-the-data)
  - [Important Notices](#important-notices)
- [About Digital.ai](#about-digitalai)

---

## Bottom Line Up Front

AI has reset the economics of attacking applications, and the AppSec investment posture inherited from the previous decade no longer matches the data it was built to address.

This report is the evidence for that claim. Three forces — Convergence, Expansion, and Globalization — describe how the reset is showing up in the data. The implication for enterprise security strategy follows from the three forces taken together: the assumptions that calibrated AppSec investment to platform, vertical, and geography were calibrated to a threat economy that no longer exists.

---

## Section 1: The Two Curves

In October 2025, a Digital.ai customer published an application to the app store. One hour and fifty-six minutes later, our telemetry recorded the first platform integrity attack against it. Emulator detection events followed within four and a half hours. Tampering attempts within thirty-six.

The window between app store publication and first hostile contact is now measured in hours. That compression is not the story of one customer or one application. It is the visible surface of a deeper shift: AI has created two simultaneous acceleration curves in enterprise software. One is for building it. The other is for attacking it.

The first curve is widely understood and heavily invested in. Engineering organizations across every vertical we monitor are deploying AI-assisted development tooling, shipping features faster than at any point in the history of the industry, and treating AI-augmented productivity as a baseline expectation rather than a competitive advantage.

The second curve has received far less attention. It should receive more because AI has reset the economics of attacking applications, and the AppSec investment posture inherited from the previous decade no longer matches the data it was built to address. The 2026 Threat Report is the evidence for that claim.

![Figure 1: Trajectory of application attack rates, 2022–2026, with AI model release timeline overlay showing active attack rate rising from 55% in 2022 to 57% in 2023 (ChatGPT-3.5), 65% in 2024 (GPT-4), 83% in 2025 (GPT-5), and 87% in 2026 against a stylized index of AI-enabled attacker capability.]

In 2022, 55% of the applications we monitored faced active attacks. In 2023, that number rose to 57%. In 2024, 65%. In 2025, 83%. In 2026, 87%. The trajectory is not gradual. It bends sharply upward beginning in 2024 and continues to climb through 2026, mapping closely to the public release cadence of frontier AI models — ChatGPT-3.5 in November 2022, ChatGPT-4 in March 2023, ChatGPT-5 in August 2025, and the broader proliferation of capable open-source and commercial models in the intervening period.

The correlation is not the whole argument, but it is the shape of the argument. Activities that once required specialized reverse engineers, custom tooling, and weeks of manual effort can now be accelerated through AI-assisted code inspection, exploit generation, and dynamic analysis scripting. The skill floor for sophisticated application attacks has dropped. The cost has dropped. The time-to-execution has dropped. The 87% number is what that drop looks like in aggregate.

### The Clock Starts at App Store Publication

For most product organizations, publishing an application to the App Store or Google Play is a milestone event — the culmination of a release cycle. The 2026 data reframes that milestone. App store publication is now, in operational terms, a security exposure event.

Threat telemetry from one Digital.ai customer recorded a platform integrity attack on their application within one hour and fifty-six minutes of the application becoming available in the store. Emulator detection events followed within four and a half hours. Tampering attempts followed within thirty-six hours. The pattern across our broader customer base is consistent: the window between an application reaching the store and facing its first hostile contact is now measured in hours, not days, and certainly not the weeks that AppSec planning cycles have historically assumed.

This compression is not the result of a single technique or a single attacker population. It is the cumulative effect of automated discovery, AI-assisted binary inspection, and the increasing efficiency with which attacker tooling can be pointed at newly published targets. The application does not need to be high-profile. It does not need to be financial. The default condition for any application reaching a public store in 2026 is that it will be examined by hostile tooling, and that examination will begin within hours.

### What This Means for How the Industry Has Been Investing

The dominant investment pattern in application security over the past decade has been source-code analysis. SAST, software composition analysis, and the broader category of pre-deployment vulnerability discovery serve a real and continuing purpose: they tell development teams what is broken in source before it ships.

The 2026 data suggests they are no longer sufficient on their own.

SAST addresses vulnerabilities in code the organization controls. The problem the 2026 data describes is different. It is the problem of an attacker, equipped with widely available AI tooling, obtaining a copy of the shipped binary, reverse engineering it in an afternoon, mapping the backend APIs it communicates with, and identifying exploitation paths that no source-code review would surface because the attack does not depend on a vulnerability in the source. It depends on the binary being readable.

Application hardening (code obfuscation, anti-tamper, white-box cryptography, runtime application self-protection, and resistance to dynamic instrumentation) is what makes the shipped binary resistant to that workflow. It is the discipline that addresses the attack surface SAST cannot reach: the surface that exists after the application leaves the organization’s infrastructure and enters the hands of users, attackers, and everyone in between.

> Before AI-assisted reverse engineering became a mainstream attacker capability, the practical case for application hardening rested on the high-value edge of the application portfolio — financial services apps, payment apps, the small set of targets where an attacker’s expected return justified the weeks of specialist work required to mount a sophisticated attack. The 2026 data indicates that the economic logic underlying that prioritization no longer holds. When the cost of attacking any given application has collapsed, the population of applications that warrant hardening expands accordingly.

### The Three Forces

The body of this report organizes the 2026 findings around three forces that the data makes visible.

1. **Convergence**  
   The platform and category distinctions that have historically driven AppSec budget allocation are collapsing. iOS and Android attack rates are now within three percentage points of each other, closing a gap that stood at twenty-one points in 2023. The assumptions that justified meaningfully lower hardening investment on Apple’s platform are no longer supported by the data.

2. **Expansion**  
   Verticals that were emerging targets in 2025 are primary targets in 2026. Connected vehicle apps are now attacked at the same rate as banking apps. Medical device apps recorded the largest single-year jump of any vertical we track. The cost-benefit calculation that previously protected categories with high technical complexity and modest commercial return has shifted across every vertical we measure.

3. **Globalization**  
   The attacker population is no longer concentrated in North America. EMEA, LATAM, and APAC attack rates have all overtaken NA in 2026 — the first time this has been true in the history of the report. The diffusion of frontier AI model access through 2025 is the most plausible explanation for the convergence.

Each force is independently observable in the data. Together, they support the thesis that AI has not merely increased attack volume. It has restructured the economics of attacking applications, and the restructure is the new baseline.

_A note on methodology._ The 2022 figure cited above was collected on a different basis than the data published in subsequent Threat Reports, and the customer base contributing to the dataset has expanded across the period. Section 6 addresses these continuity questions in detail. The trajectory the data describes is robust to those caveats; the precision of any single year’s number is appropriately treated as approximate.

---

## Section 2: Convergence

For more than a decade, application security investment decisions have rested on a working assumption: iOS apps face meaningfully less attack pressure than Android apps, and hardening budgets should reflect that gap. The assumption was never wrong. It was supported by the data, by the architectural realities of the two platforms, and by attacker behavior that consistently favored the path of least resistance.

The 2026 data falsifies the assumption.

In 2023, iOS apps faced roughly half the attack rate of Android apps — a twenty-one point gap that justified the 2-to-1 budget allocations common in mature AppSec programs. In 2026, iOS apps face 97% of Android’s attack rate. The gap has closed to under three percentage points, and the trajectory of the closure indicates that platform difficulty is no longer determining where attackers spend their effort.

This is the first force the 2026 data makes visible. The platform and category distinctions that have historically shaped AppSec investment are converging, and the assumption underneath those distinctions has expired.

![Figure 2: Application attack rates, 2026, by category (Android vs. iOS) comparing Any attack (iOS 86%, Android 89%), Unsafe Environment (iOS 74%, Android 84%), Instrumentation (iOS 55%, Android 79%), and Integrity (iOS 23%, Android 45%).]

### What the Data Shows

The 2026 numbers across the four categories we measure:

- **Any attack:** iOS 86%, Android 89%
- **Unsafe environment:** iOS 74%, Android 84%
- **Instrumentation:** iOS 55%, Android 79%
- **Integrity:** iOS 23%, Android 45%

The headline is the overall convergence. The categories beneath it tell a more textured story. Three of the four point toward the same explanation — that platform difficulty has been eroded by attacker capability — and one resists. Examining the categories in turn is what gives the convergence finding its analytical weight.

### Why the Gap Closed

The structural advantages iOS has historically held against attackers remain technically real. Apple controls the supply chain, the app store, the operating system, and the hardware. These advantages have not gone away. What has changed is that attackers no longer need them to be removed in order to be productive.

AI-assisted reverse engineering does not require iOS to be easier than Android. It absorbs the additional difficulty. A workflow that previously required a specialist familiar with Apple’s runtime, the Swift and Objective-C metadata layers, and the toolchain idiosyncrasies of Apple’s platform can now be supported by an attacker with general reverse engineering competence and access to a capable language model. The platform is still harder, but the attacker no longer cares as much.

The mechanism is the same one that Section 1 described at the population level. When the cost of overcoming a platform’s defenses drops, the platform’s defenses matter less in target selection. iOS apps are now attacked at nearly the same rate as Android apps not because iOS got worse, but because attacker capability got better fast enough that the platform difference stopped functioning as a deterrent.

The three category-level findings that follow are tests of this hypothesis. Two of them confirm it directly and the third confirms it by exception.

### Instrumentation: The Leading Edge of the Convergence

iOS instrumentation attacks jumped from approximately 44% in 2025 to 55% in 2026. Android instrumentation dropped slightly, from 81% to 79%, on a high base.

![Figure 3: iOS instrumentation attack rates, 2025-2026, showing an increase from 44% to 55%.]

![Figure 4: Android instrumentation attack rates, 2025-2026, showing a slight decrease from 81% to 79%.]

The ten-point single-year move on iOS is the sharpest move in any attack category on either platform across the period this report covers. That move is the clearest signal in the 2026 data of platform difficulty eroding under attacker capability.

Dynamic instrumentation — the use of tools like Frida and Objection to attach to a running application, observe its behavior, modify its execution, and extract its secrets — has historically been a specialist activity on iOS. The tooling stack required continuous adaptation to keep pace with Apple’s operating system and runtime changes, and effective use against a specific application target required the kind of platform expertise that limited the population of attackers willing to invest in it.

That barrier has eroded. The Frida and Objection ecosystems have seen continued community investment through 2024 and 2025. AI-assisted scripting has lowered the skill required to point those tools at a specific application and extract useful results. iOS reversing and attacking has always benefited from substantially longer reversing into modifying into debugging cycles. This is caused by the need to understand assembly while reversing, the tight restrictions of Mach-O while modifying, and the difficulty of iOS sideloading. AI agents can translate assembly faster than humans can. They can understand and modify the binary without violating Mach-O file format and iOS runtime rules. They will even run the application on a device somewhere and give you back the runtime logs. What was a specialist capability is becoming standard practice for any attacker targeting a high-value iOS application.

The implication for AppSec programs is direct. Anti-debugging, anti-hooking, and dynamic analysis resistance are no longer Android-first concerns. The category of attack that moved most on iOS in 2026 is the category most directly addressed by these protections, and organizations whose iOS instrumentation defenses are materially lighter than their Android instrumentation defenses are out of position relative to the threat data.

### Unsafe Environment: A Counter-Trend Dip with a Structural Explanation

iOS unsafe-environment attacks dipped slightly in 2026, from approximately 80% in 2025 to 74%. Android stayed roughly flat, from 84% to 84%.

![Figure 5: iOS unsafe-environment attack rates, 2025-2026, declining from 80% to 74%.]

![Figure 6: Android unsafe-environment attack rates, 2025-2026, holding steady at 84% to 84%.]

In a year when nearly every other number in the report went up, the iOS unsafe-environment decline is the kind of data point that invites overinterpretation. The most likely explanation is not that attackers lost interest. It is that the supply of jailbroken iOS devices in the wild has tightened.

Unsafe-environment attacks require the device to actually be jailbroken or convincingly emulated. Apple’s pace of patching has continued to compress the window between vulnerability disclosure and operating system update, and the technical difficulty of producing a public jailbreak for recent iOS versions has constrained the supply of jailbroken devices available to opportunistic attackers. The metric is now reflecting the iOS device population as much as it reflects attacker behavior.

A qualifier worth stating clearly: a dedicated attacker can still modify an application package to run on an unsupported device or operating system version. The constraint described above is on opportunistic activity, not on committed targeted activity. The dip is real, but it is narrow, and it should not be read as evidence that iOS unsafe-environment risk has receded materially.

This sub-finding is the one place in this section where the data moves in the opposite direction from the convergence story. It does not contradict the broader hypothesis. It indicates that one specific attack category is gated by an external variable — jailbreak availability — that AI-assisted tooling has not yet routed around at scale.

### Integrity: The Exception That Proves the Rule

Integrity is the category where the iOS architectural advantage has not eroded.

Android integrity attacks dropped from 51% in 2025 to 45% in 2026. iOS integrity attacks were essentially flat, moving from 23% to 23%. The platform gap on integrity remains roughly twenty-two percentage points — almost exactly where the overall iOS-Android gap stood in 2023, before the broader convergence began.

![Figure 7: Android integrity attack rates, 2025-2026, dropping from 51% to 45%.]

![Figure 8: iOS integrity attack rates, 2025-2026, remaining flat from 23% to 23%.]

This is the most analytically important finding in Section 2, because it is the place where the data tests whether the convergence hypothesis actually explains what is happening, or whether it is a coincidence draped over a less coherent story. The integrity finding is what makes the difference.

Modifying an iOS application is not the same class of work as modifying an Android application. Modifying Java bytecode and re-signing an APK is well-documented, well-tooled, and accessible to attackers with general competence. Modifying a compiled iOS binary requires assembly-level work, navigating the metadata interdependencies of Swift and Objective-C, and producing an artifact that survives the runtime’s fragility under modification. The iOS runtime is genuinely less forgiving of small changes. Producing a tampered iOS application that runs reliably is a workflow problem before it is a security problem.

This workflow is exactly the kind of problem AI assistance has been least effective at accelerating. An LLM is at its strongest when an attacker can interrogate it, extract a piece of insight or code, and apply it. It is at its weakest when the task requires sustained context across many tool boundaries, multiple iterative cycles of build-test-fail-modify, and the kind of patience-with-state that current models do not maintain reliably across long sessions. An agent could theoretically execute this workflow. Building an agent that executes it reliably is more cumbersome than the LLM-assisted workflows that have driven the other attack categories upward, and the productivity gains attackers have realized in instrumentation and reverse engineering have not yet reached integrity attacks at the same rate.

The pattern is consistent. Where AI assists attackers, the iOS-Android gap closes. Where AI assists attackers least, the gap holds. The integrity finding does not contradict the convergence hypothesis. It refines it.

The implication is that integrity protections — anti-tamper, signature verification, repackaging detection — remain disproportionately important on Android in 2026, and the Android integrity decline is a signal worth watching rather than a trend to plan around. The architectural advantage iOS holds in this category is real, and the 2026 data does not yet show it eroding. It is the only category where this remains true.

### <a id="what-this-means-for-appsec-programs-convergence"></a>What This Means for AppSec Programs

Three implications follow from the convergence finding:

1. **First,** AppSec budget allocations that still reflect a 2-to-1 Android-to-iOS hardening ratio are misaligned with the 2026 threat data. Organizations whose iOS hardening posture is materially lighter than their Android posture should treat the convergence as a reallocation signal, not as a finding to monitor.
2. **Second,** instrumentation resistance is no longer an Android-first concern. The category of attack that moved most on iOS in 2026 is the category most directly addressed by anti-hooking, anti-debugging, and dynamic analysis defenses. iOS apps that lack these protections are exposed to an attacker capability that did not exist at the same maturity twelve months ago.
3. **Third,** integrity protections retain their disproportionate importance on Android, and the architectural reality underneath that gap is unlikely to change in the short term. The Android integrity decline is a signal worth watching. It is not yet a trend.

In 2023, iOS apps faced half the attack rate of Android apps. In 2026, they face 97% of it — and the gap that remains is closing fastest in the most sophisticated attack category. The assumption underneath a decade of AppSec budget allocations has expired. The 2026 data is the moment to align hardening investment with the threat data rather than with the inherited platform hierarchy.

---

## Section 3: Expansion

In 2025, this report could meaningfully distinguish between primary targets and emerging targets. Financial services and telecom were primary. Automotive and healthcare were emerging. The distinction informed how the AppSec industry talked about vertical risk and how organizations within each vertical calibrated their investment.

In 2026, the distinction has dissolved.

Three of the four verticals we track are now attacked at rates above 86%. The fourth, telecom, is above 93%. The expansion is not metaphorical; it is measurable, and it is consistent across every vertical we monitor.

The argument is that AI lowered the cost of attacking applications, which changed the cost-benefit calculation for attackers across every vertical we measure. The verticals where that calculation shifted most are the ones where attack rates moved most.

![Figure 9: Application attack rates, 2023-2026, by vertical: Financial services, Automotive, Mobile apps connected to medical devices, and Telecom.][^1]

What follows are four cases that test the claim:

- **Financial services:** 62% > 67% > 87% > 91%
- **Automotive:** 86% > 91%
- **Mobile apps connected to medical devices:** 78% > 86%
- **Telecom:** 91% > 93%

The largest single-year jump is mobile apps connected to medical devices, at 8 points. The all-time high in FinServ is financial services, at 91%.

### Automotive: Convergence at the Category Level

In 2025, automotive apps were a rising target. In 2026, they are attacked at the same rate as banking apps. The 91% figure is statistically identical to financial services.

Connected-vehicle apps crossed the threshold from convenience feature to primary control surface, and attacker attention followed. The 2025 report described automotive apps as an emerging target because they contained remote unlock, OTA updates, and charging payments. In 2026, those features are standard. Most major automakers ship apps that can locate, unlock, start, and in some cases drive a vehicle. The app is the key, the dashboard, and the wallet.

When a single app controls a $40,000 asset sitting in a driveway, the value of compromising it is no longer theoretical. The 5-point increase reflects attackers calibrating to that reality: the apps got more valuable to compromise, so more attackers attempted to compromise them.

The AI dimension is what makes the convergence with financial services significant rather than coincidental. Automotive apps were historically protected in part by their technical complexity — vehicle telematics protocols, custom binary formats, OEM-specific authentication flows. Reverse engineering that complexity required expertise that limited the attacker population. AI-assisted tooling has made the expertise more accessible. The protection that came from “this is hard to figure out” has weakened, and the attack rate has converged with the vertical that was never protected by complexity in the first place.

### Medical Device Connected Apps: The Largest Single-Year Jump

Mobile apps connected to medical devices[^2] recorded the largest year-over-year jump of any vertical we track, moving from 78% in 2025 to 86% in 2026 — an 8 point increase. This number is the answer to the question “where is the cost-benefit calculation shifting most?”

![Figure 10: Mobile apps connected to medical devices attack rates, 2025-2026, displaying an 8-point jump from 78% to 86%.]

Two factors reinforce each other:
1. The first is the value of healthcare records, which sell for a multiple of payment card data on dark markets because they don’t expire the way a card does, they include the identity material needed for downstream fraud, and they unlock prescription, insurance, and care-delivery scams that pure financial data cannot. The asset has always been valuable. What changed is what it cost to reach.
2. The second is the historical investment gap. Mobile app development in this category has lagged financial services in security maturity. The verticals where attackers have had to do the most work to extract the most value are precisely the verticals where AI-assisted tooling produces the largest marginal gains. The +8 point jump is consistent with attackers discovering that medical-device-connected apps offer a better return on effort than they did when reverse engineering required specialized expertise.

#### When the Consequence isn’t Data Exposure

The 8 point jump warrants separate examination because the consequences of compromise in this vertical are categorically different from the others in this report. The apps Digital.ai monitors in this category are not general wellness software; they are the interface layer for hardware that delivers insulin, monitors cardiac rhythms, calibrates infusion pumps, and reports continuous glucose data to clinicians. A compromised app in this category does not expose data alone — it exposes the integrity of dosing, monitoring, and alerting workflows that patients and physicians are relying on in real time. The cost-benefit calculation attackers apply to other verticals applies here as well, but the consequence side of that calculation includes outcomes that data-exposure breach response was never designed to address.

### Financial Services: Acceleration from the Highest Baseline

Financial services has typically been the most attacked vertical we measure. The 2026 number, 91%, is the highest we have ever recorded for any vertical we have tracked over time.

![Figure 11: Financial services apps attack rates, 2023-2026, showing an increase across 2023 (62%), 2024 (67%), 2025 (87%), and 2026 (91%).]

The argument here is different from automotive and healthcare. Financial services apps were never protected by complexity or by attacker disinterest. They have always been the highest-priority target. The 2026 finding is not that financial services became attractive to attackers — they have always been attractive — but that the rate of increase has continued from a baseline that was already industry-leading.

The implication for less mature verticals is that the ceiling is not yet visible. Verticals reading this report and seeing themselves in the +5 to +8 point range cannot assume the increase will plateau as they approach financial services’ level. The most mature vertical we serve is still accelerating.

This is also the data point that most directly supports the cost-collapse hypothesis at the population level. A vertical that was already getting maximum attacker attention is still seeing more. That is consistent with a world in which AI has lowered the per-attack cost enough that the same attacker population can mount more attacks per unit of effort, even against targets they were already prioritizing.

### Telecom: The Force Multiplier

Telecom attack rates were already at 91% when we began measuring them in 2025, and rose to 93% in 2026. Telecom is the highest-rate vertical in the report.

![Figure 12: Telecom apps attack rates, 2025-2026, increasing from 91% to 93%.]

The reason is that telecom apps are not just targets in their own right. They are force multipliers for attacks on other verticals.

SIM-swap economics keep telecom apps under continuous pressure. SIM swapping remains one of the highest-leverage attacks available because if the attacker compromises the phone number, they have compromised the SMS-based 2FA on every account that depends on it — financial services apps, healthcare patient portals, and increasingly automotive apps that use phone-based authentication for vehicle access. The value of compromising a telecom app is at least partly the downstream value of every account it unlocks. Attackers who cannot reach a banking app directly can often reach it through the carrier app that controls the bank’s authentication factor.

This is why telecom rates were already at 91% before AI-driven cost collapse became a primary mover in the data. The demand was there before the measurement was. The 2026 number reinforces that telecom is a permanent priority target, and the increase to 93% suggests the cost collapse is now driving incremental attention even at the ceiling of the rate distribution.

Telecom is the vertical that ties the others together. Attacks on financial services, healthcare, and automotive apps are partly attacks on the telecom apps that authenticate them. The expansion is not just that more verticals are being attacked. It is that the verticals being attacked are becoming more interconnected as authentication and identity flows cross categories.

### <a id="what-this-means-for-appsec-programs-expansion"></a>What This Means for AppSec Programs

Three implications follow:

1. **The distinction between primary and emerging targets has dissolved.** Programs that calibrate hardening investment to a vertical’s historical threat profile are calibrating to outdated information. The 2026 baseline is that any vertical with customer-facing applications is a primary target.
2. **The verticals that moved most year-over-year — healthcare and automotive — are the verticals where the gap between threat data and historical investment is largest.** The investment correction those verticals require is therefore disproportionate to their year-over-year delta. They are not catching up to a moving target; they are starting from behind.
3. **Vertical-specific assumptions about what attackers want and how much effort they will invest are all downstream of the cost-collapse finding from Section 1.** Programs that treat their vertical as exceptional — that attackers don’t really target medical devices, that automotive apps are too obscure to reverse engineer — are operating on assumptions the data has already falsified.

AI lowered the cost of attacking applications, and the cost-benefit calculation shifted across every vertical we measure. The verticals where the shift was largest are the verticals where the rate moved most. The verticals where the shift will be largest next are the ones whose programs still treat the old calculation as current.

---

## Section 4: Globalization

For most of the period covered by our threat report North America has been the most-attacked region in our data. The pattern was consistent enough that organizations in EMEA, APAC, and LATAM could reasonably treat geographic distance from the primary attacker population as a soft defensive factor. The 2026 data ends that pattern.

In 2026, North America is the least-attacked region we measure. EMEA, LATAM, and APAC all now exceed it. The shift is not gradual; it occurred substantially within a single reporting year, and the magnitude of the moves outside North America is larger than any prior year-over-year regional change in the report’s history.

The argument is that AI-assisted attack tooling diffused outward from North America through 2025, and the regional attack data is the trailing indicator of that diffusion. The section examines three sub-findings that test this claim — the EMEA and APAC catch-up, North America’s actual decline, and LATAM’s disproportionate move.

This is also the section where the report’s data has its strongest claim to a unique vantage point. User-level instance attack rates, broken out regionally, across protected applications in production, is the kind of measurement that requires telemetry from a real population of monitored apps over time. It is not derivable from public sources, vendor surveys, or threat intelligence feeds. The findings that follow rest on that vantage point.

> _Note that in the following chart we are tracking the number of application instance populations as opposed to the number of applications in the App and Play Stores. In other words, we are measuring all installations of an app across end user populations._

![Figure 13: Application attack rates, 2025-2026, by region, tracking user-level instance rates: APAC (0.31% to 0.85%), EMEA (0.53% to 1.24%), LATAM (0.26% to 1.15%), and North America (0.49% to 0.41%).]

The 2026 figures:

- **APAC:** 0.85% (from 0.31%)
- **EMEA:** 1.24% (from 0.53%)
- **LATAM:** 1.15% (from 0.26%)
- **NA:** 0.41% (from 0.49%)

The multiples outside North America range from 2.3× (EMEA) to 4.4× (LATAM). North America declined by 16% over the same period.

### AI Diffusion as the Central Hypothesis

Through 2024 and into early 2025, the United States was the largest single market for consumer-grade frontier AI models. Similarweb traffic data showed ChatGPT’s US share at roughly 17–19% during that period, with the top five markets (US, India, Brazil, UK, Indonesia) accounting for approximately 36% of total traffic.[^3] Indian usage climbed rapidly through 2025, with the country reaching ChatGPT’s second-largest market position and OpenAI disclosing 100 million weekly active users in India by early 2026.[^4] European enterprise adoption accelerated in parallel: surveys of large European companies showed generative AI use crossing 65% by 2025.[^5] Adoption in LATAM and broader APAC followed on shorter lags than the typical enterprise software diffusion cycle would predict, with Brazil and Indonesia appearing consistently in ChatGPT’s top traffic markets through 2025.[^6]

The attacker subset of these user populations (the individuals applying frontier-model capabilities to reverse engineering, exploit generation, and dynamic analysis) diffused alongside.

### North America’s Decline

North America’s drop from 0.49% to 0.41% is the single regional data point that the AI-diffusion hypothesis does not fully explain. Diffusion can account for the rest of the world catching up. It does not explain why North America itself moved backward in a year when nearly every other number in the report moved forward.

Three candidate explanations are worth naming, none of which the data fully resolves:

1. **Defender maturity.** North American organizations have had longer exposure to the AI-driven threat curve and may have responded with hardening investments earlier than peers in other regions. If those investments are working at the population level, the 2026 number is partial evidence of that response. The hypothesis is plausible but not testable from this dataset alone — it would require visibility into hardening adoption rates by region, which we do not have at the same resolution as the attack data.
2. **Attacker substitution.** The same AI-driven cost collapse that lowered the cost of attacking applications also lowered the cost of switching targets. North America-based attackers, observing that international targets now offer comparable yield with potentially less defender pressure and less law-enforcement attention, may have shifted attention outward. The decline in NA attacks would in this case be partly the result of attackers redirecting effort, not abandoning it.
3. **Measurement effect.** The customer base contributing to our regional data has shifted across the period. If the North American customer mix has moved toward better-instrumented and better-defended applications faster than other regions’ customer mixes, the regional comparison may reflect customer composition as much as attacker behavior.

The honest position is that the data names the question without resolving it. The decline is real. The mechanism is not yet established.

### LATAM’s Outsized Move

LATAM moved from 0.26% to 1.15%, a 4.4× increase that is the largest year-over-year move in any regional or vertical data point in this report.

The most substantively interesting explanation is that Latin America — particularly Brazil — has an active and well-documented mobile banking malware ecosystem that has historically operated with less law-enforcement pressure than equivalent groups in North America or EMEA. Grandoreiro and the broader family of Brazilian-origin Android banking trojans have demonstrated organizational sophistication and operational continuity over years, not months. AI-assisted tooling reaching that population is a particularly potent combination because the human capital and operational infrastructure for app-targeting attacks were already in place. The tooling is the marginal addition, not the foundational capability.

Two caveats moderate the finding:
- LATAM is our smallest regional sample, and small-base percentage moves are noisier than larger-base moves. Some of the 4.4× is sampling variance rather than underlying activity change.
- The 2025 LATAM number may have understated true attack rates because of regulatory and detection lag in the region. As detection capability and reporting practices among LATAM customers mature, part of the 2026 increase represents better visibility into activity that was already occurring.

The defensible reading is that LATAM is now the second-most-attacked region in our data, that the move reflects a combination of real activity increase and improved detection, and that the underlying conditions — established attacker infrastructure plus newly accessible AI tooling — make continued elevation likely rather than transient.

### <a id="what-this-means-for-appsec-programs-globalization"></a>What This Means for AppSec Programs

Geographic insulation is no longer a defensive assumption that holds. Organizations whose application security posture has reflected an implicit “we are not the primary target” calibration based on operating outside North America are calibrated to the previous decade’s threat distribution, not to the current one.

Two specific implications:

1. **First,** regional benchmarking against North American peers — common in EMEA financial services and APAC telecom in particular — should now treat North American attack rates as a floor rather than a ceiling. The reference point organizations have historically used to calibrate their investment is the lowest-rate region in the 2026 data.
2. **Second,** organizations operating in regions with established attacker infrastructure (LATAM banking, EMEA financial services, APAC telecom) should expect that AI-assisted tooling reaching attacker populations with existing operational capability produces faster acceleration than tooling reaching attacker populations starting from scratch. The verticals and regions where attackers were already organized are the ones where the cost collapse compounds fastest.

The expansion of attack rates outside North America is not a forecast. It is the 2026 baseline. The question for organizations operating outside North America in 2027 is not whether they will face attack pressure comparable to North American peers. It is how their hardening posture will close the gap that opened between 2024 and 2026.

---

## Section 5: From Source Code Vulnerabilities to Runtime Threats

The 2026 data describes a threat surface that source-level vulnerability discovery does not address. In other words, SAST is necessary but it is no longer sufficient.

SAST examines code the organization controls, before it ships, and identifies weaknesses the development team can fix. The problem the 2026 data describes is different. It is the problem of an attacker, equipped with widely available AI tooling, obtaining a copy of the shipped binary, reverse engineering it in an afternoon, mapping the backend APIs it communicates with, and identifying exploitation paths that no source-code review surfaces — because the attack does not depend on a weakness in the source. It depends on the binary being readable.

Application hardening — code obfuscation, anti-tamper, white-box cryptography, runtime application self-protection, and resistance to dynamic instrumentation — is the discipline that makes the shipped binary resistant to that workflow. It addresses the attack surface that exists after the application leaves the organization’s infrastructure and enters the hands of users, attackers, and everyone in between.

Within the Digital.ai portfolio, the Arxan Security capabilities are the ones built to address the threat surface this report describes. The category itself traces back to research conducted at Purdue University in 2001 and to the foundational patent on guard-based software tamperproofing that Arxan licensed and commercialized. Today, Digital.ai is the largest provider of application hardening capabilities in the industry, with the broadest customer portfolio across financial services, healthcare, automotive, and the other verticals this report examines.

What follows is a translation of the three forces — Convergence, Expansion, and Globalization — into the specific actions the 2026 data calls for.

### From Convergence: Rebalance Platform Investment

The platform-budget assumption that has shaped a decade of AppSec planning has expired. AppSec programs operating with iOS hardening investment materially below Android hardening investment should treat the convergence as a signal to rebalance, not as a finding to monitor.

- **The action is straightforward:** Audit the current iOS hardening posture against the Android hardening posture. Identify the gap. Close it as a planning priority for the next budget cycle.
- **Particular emphasis on instrumentation resistance:** The category that moved most on iOS in 2026 — a ten-point single-year jump — is the category most directly addressed by anti-debugging, anti-hooking, and dynamic analysis defenses. iOS applications that lack those protections are exposed to an attacker capability that did not exist at the same maturity twelve months ago. The defensive response is the corresponding hardening capability, applied at the iOS level with the seriousness historically reserved for Android.
- **Integrity protections retain their disproportionate importance on Android:** The architectural reality underneath that gap is unlikely to change in the short term, and Android-side anti-tamper, signature verification, and repackaging detection should remain a planning priority even as iOS investment increases. The rebalancing is additive, not substitutive.

### From Expansion: Recalibrate Vertical Assumptions

The distinction between primary-target and emerging-target verticals has dissolved. AppSec programs in verticals that were not primary targets two years ago — automotive, healthcare, manufacturing-adjacent industrial, and any consumer-facing vertical not historically associated with high attacker interest — should treat 2026 as the year their threat profile changed.

- **The action is calibration:** Stop benchmarking against historical peer-vertical attack rates. Benchmark against the 2026 cross-vertical baseline. Treat the assumption that attackers do not really target the category as falsified by the data.
- **Combined consequence profiles:** For verticals with patient-safety, physical-asset, or critical-infrastructure dimensions, the calibration extends further. The consequence profile of a successful attack now combines the data exposure that defined enterprise breach response with the operational exposure that has historically been treated as a separate risk category. Medical device app compromise could carry patient-safety implications. Connected-vehicle app compromise carries physical-asset implications. The defensive posture in these verticals needs to reflect the combined consequence, not the data-exposure consequence alone.

Programs that treat their vertical as exceptional are operating on assumptions that the data has already falsified. The recalibration is overdue in the verticals where the year-over-year delta was largest. It is warranted in every vertical the report examines.

### From Globalization: Stop Assuming Geographic Insulation

Geographic distance from the primary attacker population has worked as a soft defensive factor for most of the period this report covers. It has stopped working.

- **The action is to reframe the regional reference point:** Organizations operating outside North America should stop using North American attack rates as a ceiling for hardening investment planning. They should treat them as a floor.
- **Plan for compounding, not plateaus:** Organizations operating in regions with established attacker infrastructure — Latin American banking, EMEA financial services, APAC telecom — should plan for compounding rather than for plateau. The combination of pre-existing attacker capability and newly accessible AI tooling is the combination that produced the largest year-over-year regional move in this report’s history. The conditions that produced that move are not transient.

The recommendation is preparation rather than specific reallocation. The regional data is the noisiest in the report, the diffusion mechanism is still in motion, and the appropriate response varies by where an organization sits in the diffusion curve. The honest call to action is that organizations whose AppSec posture has implicitly relied on geographic distance from the threat should make that reliance explicit, examine it, and stop relying on it.

### The Asymmetry the Data Describes

AI created two simultaneous acceleration curves in enterprise software. Enterprises are heavily invested in the first (building software). The 2026 data is the most complete evidence yet available that the second (attacking software) requires investment commensurate with its acceleration.

The asymmetry is not abstract. The AI-driven productivity gains accruing to attackers are not a future risk to plan for. They are present in the data, distributed across every platform, vertical, and region this report examines. The question is not whether the second curve continues. The data establishes that it is continuing. The question is whether the AppSec investment response arrives in time to matter.

AI reset the economics of attacking applications. The economics will not reset back. The investment posture that recognizes this is the one that will be defensible looking back from 2027, 2028, and the years that follow.

---

## Section 6: Methodology

The findings in this report are drawn from real-time threat telemetry collected from applications protected by Digital.ai Arxan Security capabilities and operating in production environments. We collected telemetry data across billions of application instances in Q4 2025, and the figures throughout this document reflect attacker activity observed against monitored applications during that collection window.

### What is Measured

- **Monitored Application:** An application instrumented with Digital.ai threat detection capabilities and reporting telemetry to our analysis infrastructure.
- **Attack:** A discrete event in which monitored telemetry indicates hostile activity against the application — tampering, repackaging, dynamic instrumentation, execution in an unsafe environment, or related categories of adversarial behavior. The percentages cited throughout the report represent the share of monitored applications that experienced at least one attack event during the collection window, unless otherwise specified.
- **Category-Level Figures:** Category metrics (instrumentation, integrity, unsafe environment) reflect the share of monitored applications that experienced an attack of the relevant category.
- **Regional Figures:** Regional figures reflect user-level instance attack rates within each region — a measurement that captures the share of application instances in a given geography facing hostile activity, rather than the share of distinct applications.

### Customer Base Composition

Digital.ai protects applications for customers in financial services, gaming, medical technology, security (including authentication and identity), and many other verticals. Geographic coverage spans North America, South America, Europe, the Middle East, Africa, Australia, and Asia.

The customer base has expanded across the period covered by this report. Comparisons across years should be read with that expansion in mind. The 2022 figure cited in Section 1 was collected before the current Threat Report format was standardized and reflects a smaller and differently composed customer base than the 2026 figure. The trajectory the data describes is robust across the customer base composition changes, but the precision of any single year’s number is appropriately treated as approximate. Year-over-year deltas within the 2023–2026 period are more directly comparable than comparisons to the 2022 baseline.

### What This Dataset Can and Cannot Say

The dataset measures attacks against applications that customers chose to instrument with our protections. It is not a random sample of all applications in the wild. The findings describe the threat landscape as it appears within a population of applications whose owners have already determined that protection is warranted. The implication is that the figures may understate the attack rate against unprotected applications, where attacker activity is more likely to succeed unobserved.

The regional figures — user-level instance attack rates broken out by geography — reflect telemetry that is not derivable from public sources, vendor surveys, or threat intelligence feeds. The findings in Section 4 rest on that vantage point.

### Questions About the Data

Questions about methodology, dataset scope, or specific findings can be directed to the Digital.ai Threat Research team at `threat-team@digital.ai`.

### Important Notices

This 2026 Application Security Threat Report (“Report”) contains analytical findings, observations, and forward-looking commentary about the application-security threat environment, the role of AI in attacker capability and economics, and the actions enterprises may consider taking in response. These findings reflect Digital.ai’s current views as of the publication date and are based on the telemetry and methodology described in Section 6. Correlations identified in the Report — including the correlation between frontier AI model releases and the trajectory of observed attack rates — are presented as analytical observations. They are not, by themselves, evidence of causation, and the Report should not be read as concluding that any outcome was caused solely or primarily by AI, by any particular AI model or vendor, or by any other single factor. Forward-looking observations are inherently uncertain and may differ materially from actual outcomes as a result of changes in the threat environment, attacker tooling, AI development and adoption, defender response, platform-security policies, and broader regulatory and market conditions.

Findings reported at the vertical (financial services, mobile apps connected to medical devices, automotive, telecom), regional, or platform (iOS, Android) level reflect aggregate patterns within the monitored population. They do not characterize, evaluate, or attribute attack activity to any specific identified customer, product, organization, or individual. References to consequence categories — including data exposure, operational exposure, patient-safety considerations, physical-asset considerations, and critical-infrastructure considerations — describe risk categories observed at a population level and are not assessments of, or representations about, the security posture of any particular product, manufacturer, or service. The dataset is not a random sample of all applications in the wild; it measures applications whose owners chose to instrument them with Digital.ai protections, and year-over-year comparisons should be read together with the methodology disclosures in Section 6.

Third-party products, tools, datasets, and organizations referenced in this Report — including ChatGPT and OpenAI; Frida and Objection; Similarweb; ISG and Glean; Apple, App Store, and iOS; Android and Google Play; and the malware families named in Section 4 — appear solely for identification, commentary, and analytical context. All such names and marks are the property of their respective owners, and no endorsement, affiliation, or partnership with any third party is intended or implied. The Report is intended to inform enterprise application-security strategy; it is not legal, regulatory, medical, or other professional advice, and it does not establish any standard of care. Digital.ai undertakes no obligation to update or revise any statement in the Report as a result of new information or subsequent events, except as required by law.

---

## About Digital.ai

Digital.ai enables the world’s most complex organizations to deliver trusted software at AI speed. By applying agentic AI across the critical stages of software delivery — from planning through security, testing, and delivery — Digital.ai helps enterprises remove bottlenecks, reduce risk, and improve the flow of software value to production. Its solutions integrate into existing environments, allowing organizations to transform to AI-first without disruption. Today, 53% of the Fortune 100 trust Digital.ai to make that happen.

Additional information about Digital.ai can be found at [digital.ai](https://digital.ai) and on LinkedIn, YouTube, and X.

---

[^1]: All $\Delta\#$pp represent 2025–2026 change.
[^2]: In prior reports, this category was labeled “healthcare.” The 2026 report refines that label to “mobile apps connected to medical devices,” which more accurately describes what Digital.ai’s customer base in this vertical actually deploys. The underlying measured population is consistent with prior years; the change is one of nomenclature, not scope.
[^3]: Similarweb, ChatGPT traffic distribution, 2024–2025.
[^4]: OpenAI, February 2026 user disclosure.
[^5]: ISG, 2025 Global 2000 generative AI adoption survey (cited via Glean, “State of AI at Work 2025”).
[^6]: Similarweb, ChatGPT top traffic markets, 2025.

<!-- CONVERSION_METADATA: {"source": "https://github.com/jacobdjwilson/awesome-annual-security-reports", "date": "2026-12-11", "model": "gemini-3.8-flash"} -->
