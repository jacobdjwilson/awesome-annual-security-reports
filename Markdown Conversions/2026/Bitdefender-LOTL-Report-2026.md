# The Use & Abuse of Trusted Tools

**What 8 million security events reveal about distinguishing Living off the Land attacks from the legitimate IT tasks they imitate**

_Joint research based on data from Bitdefender analyzed by Cyentia Institute (2026)_

---

## Table of Contents

- [In This Report](#in-this-report)
- [The Paradox](#the-paradox)
- [Key Findings](#key-findings)
- [Part 1: The Most Risky LOTL Tools](#part-1-the-most-risky-lotl-tools)
  - [How often are LOTL tools abused?](#how-often-are-lotl-tools-abused)
  - [Which LOTL tools are abused most often?](#which-lotl-tools-are-abused-most-often)
  - [Which tools are riskier than they look?](#which-tools-are-riskier-than-they-look)
  - [Does geography change the list?](#does-geography-change-the-list)
- [Part 2: Profiling Malicious vs Mundane](#part-2-profiling-malicious-vs-mundane)
  - [Does commonality correlate with functionality?](#does-commonality-correlate-with-functionality)
  - [Which behaviors actually signal abuse?](#which-behaviors-actually-signal-abuse)
  - [Do LOTL tools have different abuse profiles?](#do-lotl-tools-have-different-abuse-profiles)
  - [Is abuse easier to spot in some tools?](#is-abuse-easier-to-spot-in-some-tools)
  - [Five more abuse profiles for LOTL tools](#five-more-abuse-profiles-for-lotl-tools)
    - [reg.exe](#regexe)
    - [rundll32.exe](#rundll32exe)
    - [svchost.exe](#svchostexe)
    - [tasklist.exe](#tasklistexe)
    - [cmd.exe](#cmdexe)
- [What to Do with All of This](#what-to-do-with-all-of-this)
  - [The watchlist](#the-watchlist)
  - [Eight questions for your own telemetry](#eight-questions-for-your-own-telemetry)
  - [Practical guidance from Bitdefender](#practical-guidance-from-bitdefender)
  - [Why detection and blocking each fall short](#why-detection-and-blocking-each-fall-short)
- [About the Contributors](#about-the-contributors)
  - [About Bitdefender](#about-bitdefender)
  - [About Cyentia Institute](#about-cyentia-institute)

---

## In This Report

- **The Paradox**
- **Part 1:** Identifying the Most Risky LOTL Tools
- **Part 2:** Profiling the Malicious vs Mundane
- **Part 3:** What to Do with All of This

---

## The Paradox

Here are two stats that seem like they can’t both be true. Bitdefender analyzed 700,000 security events and found that 84% of major attacks involved living-off-the-land (LOTL) binaries. The analysis you’re about to read, based on billions of LOTL executions, found just 16 attacks per 1 million uses of those same tools.

Both are true, because they count different things. The first counts how many major attacks involve these tools: nearly all of them. The second counts how much of these tools’ everyday use is an attack: almost none of it. The distance between those two numbers is precisely why living off the land works. It’s very effective, but also very elusive.

PowerShell, the command prompt, and dozens of other administrative utilities ship with Windows, carry valid Microsoft signatures, and run constantly in nearly every organization on Earth. An attacker who uses them doesn’t need to smuggle anything past your defenses. Like a Jedi waving off a patrol (“these aren’t the droids you’re looking for”), they only need to look like one more administrator going about their tasks. Some nation-state groups have run entire campaigns against critical infrastructure with little more than what Windows provides out of the box.

That’s the problem this report is about, and it has a consequence worth stating up front: you cannot blocklist your way out of living off the land. The tools can’t be blocked (the admins would revolt) and can’t be ignored (the attackers are counting on it). What the data argues for instead is scoring behavior in context: the same tool, judged by what it’s doing, where, and for whom. The rest of this report is the evidence for that argument: first which tools deserve your attention, then what those tools actually do when they’re abused, and finally what that means for how you defend.

> Living off the land (LOTL) isn’t a new idea. Rather than bringing their own malware, attackers use what’s already installed on the systems they target. PowerShell, the command prompt, and dozens of other admin utilities come pre-installed with the OS, carry valid signatures, and run in nearly every organization out there. It’s effective and elusive. Entire attack campaigns have been run with little more than Windows provides out of the box.
>
> See Bitdefender’s TechZone explainer for a LOTL primer.

To dig into all of this, we analyzed a two-week sample[^1] of Bitdefender GravityZone endpoint telemetry from early 2026 encompassing nearly 3 billion LOTL processes executions that generated more than 8.4 million security events across 5,500+ organizations. After anonymization, the dataset was exported for independent analysis by Cyentia Institute.

---

## Key Findings

- **0.000016** — **Abuse hides inside an enormous volume of normal work.** Within our sample of nearly 3 billion LOTL tool executions, only a small fraction (0.0016%) were assessed as malicious. That’s 16 attacks for every 1 million process executions.
- **15%** — More than 1 in 7 of the 5,500+ global organizations detected malicious use of LOTL tools during just a two-week period.
- **37%** — `powershell.exe` and `cmd.exe` together account for 37% of all malicious LOTL activity. They were also the most widely used for legitimate tasks.
- **10X** — **Attackers’ first moves look like admin work.** The discovery duo of `net1.exe` and `hostname.exe` are abused at a rate that’s 10X what their usage predicts.
- **60X** — **Remote management isn’t a remote risk.** The abuse ratio of Tactical RMM, LogMeIn, and ScreenConnect is 20 to 60 times higher than the baseline for all tools.
- **156X** — **Context matters for determining malice.** Observed alone, `tasklist.exe` shouldn’t cause alarm. But when it appears in context with access token manipulation, the event is 156 times more likely to be malicious.
- **250X** — **Abuse of AI agents is below the radar, yet off the charts.** Just 427 attacks involved OpenAI’s Codex coding agent. Yet its ratio malicious events to overall use is 250 times higher than that of PowerShell.

---

## Part 1: The Most Risky LOTL Tools

Processes like `cmd.exe`, `powershell.exe`, `svchost.exe`, and `rundll32.exe` are present on virtually every Windows system, which is a big part of why attackers like them. But if this were only about which processes are most common, it wouldn’t be a very interesting report. The real question is how often they’re used maliciously, and that’s what this section seeks to answer.

### How often are LOTL tools abused?

First, some definitions. Bitdefender monitors how these tools are used across its customer base and flags suspicious activity as a security event for further investigation. Each security event is assessed in context to determine whether it’s malicious, meaning it was likely used in an attack.

How often do such attacks happen? Not often, and that’s the challenge. Only about 0.3% of observed LOTL tool usage generated a security event, and just ~0.5% of those events were assessed as malicious. Multiply through (without rounding), and you get 0.0016% of all LOTL activity. Roughly 16 attacks per 1 million executions.

![Figure 1: Graphic illustrating 2.9 billion LOTL process executions, with 0.3% generating security events and 0.5% of those deemed malicious, depicted as a tiny red sliver representing the needle-in-a-haystack problem.](figure-1)

**FIGURE 1**
Of 2.9 billion LOTL process executions, 0.3% generated security events, with 0.5% of those deemed malicious. That red sliver illustrates the needle-in-a-haystack problem in one picture.

The overwhelming majority of LOTL activity is legitimate. That’s good news for your environment and bad news for your SOC. Defenders are hunting for handfuls of malicious executions mixed in with millions of normal ones, and attackers are deliberately making theirs look like routine IT work.

At this point, you're probably wondering which specific tools account for that small malicious fraction. Let's take a first pass at that.

### Which LOTL tools are abused most often?

Let’s start with simple counting to answer this question. Table 1 ranks tools in three ways: overall usage, number of security events (or alerts) generated, and the number of malicious incidents (attacks).

Not surprisingly, `powershell.exe` and `cmd.exe` sit at or near the top of all three lists. Together they account for half of all security events and 37% of the malicious ones, so if you could only watch two tools, it would be these two. But they also top the list for overall usage. So, it’s not as though you can block those two processes and be done with it. More context is necessary to distinguish high rates of regular use vs. abuse.

The story is different for `net.exe`, `net1.exe`, and `hostname.exe`. Together, they produce more than a fifth of all security events, yet only one edges into the top 10 for attacks. These are commands attackers run to orient themselves after infiltrating a network. Yet administrators, scripts, and inventory tools also run the same commands constantly, so their use alone tells you very little. Once again, context matters for assessing malice.

The malicious list also includes tools that barely register by usage. `sc.exe`, the command-line tool for creating, configuring, and stopping Windows services, jumps to #3 for malicious events after being absent from the first two columns. `regsvr32.exe`, which LOLBAS has long documented as a way to run code through a signed Microsoft binary, ranks fourth. And `pwsh.exe` (PowerShell 7, which is installed separately from the Windows PowerShell that ships with the operating system) has about as many malicious events as `netsh.exe` with far less overall usage.

![Table 1: Graphical table ranking the top 10 LOTL tools across three columns: overall usage, security events, and malicious security events.](table-1)

**TABLE 1**
Top 10 tools by overall usage, security events, and malicious security events

On the other end, heavy use doesn’t mean heavy abuse. `powercfg.exe` is the third most-used tool in the dataset and appears on neither of the other two lists. The same goes for `ping.exe` and `certutil.exe`. The security-event and malicious lists also overlap less than you might expect. Five tools (`powershell.exe`, `cmd.exe`, `rundll32.exe`, `schtasks.exe`, and `net.exe`) appear on both, so a tool that generates a lot of alerts is not necessarily one that attackers frequently abuse.

Not shown in Table 1 is `codex-command-runner.exe`, OpenAI’s Codex coding agent. At just 427 malicious events, it didn’t break into the top 10 tools. But its ratio of overall use to abuse, is 250 times higher than PowerShell! Certainly something to watch as AI-driven attacks continue to rise.

Raw counts still favor the common tools. Much of PowerShell’s malicious volume comes from it being everywhere, and the ten tools in the malicious column add up to only 56% of malicious events. The rest is spread thin across a long tail of less common tools. To find the tools that are riskier than their footprint suggests, we have to account for how common they are. That’s next.

> **How GravityZone monitors LOTL tool use.** GravityZone observes process activity across the environments it protects and evaluates it in context: what the tool is, what it is doing, what triggered it, and what else is happening on the system. Rather than classifying a tool as good or bad, each observed behavior is assessed and scored for severity. Most activity scores low, and attention engages as scores rise. The binary is almost never the signal; the behavior in context is.

### Which tools are riskier than they look?

Top 10 lists are good for spotting the tip of the iceberg, but a broader (and more nuanced) assessment will better inform defensive strategies. To get there, we'll look at 100 of the most-abused LOTL processes through two different measures of risk.

In selecting the top 100, we summed the severity scores[^2] assessed by Bitdefender for every security event generated by each LOTL tool. The higher the total score for a tool, the more high-confidence, high-severity incidents were attributed to it. Thus, the riskiest tools rise to the top of the list.

Figure 2 plots those 100 tools, with commonality (percentile rank for usage among all tools) on the x-axis and the total severity score (representing risk) on the y-axis. The upper right holds tools that are both widespread and heavily associated with attacks, including several previously listed in Table 1 (e.g., `cmd.exe`, `powershell.exe`, and `net.exe`).

> **Attackers using AI reach for the same tools.** Two Bitdefender-tracked cases, a year apart, make the point. LameHug, a 2025 malware family that CERT-UA attributed to APT28 with medium confidence, asked a large language model to write its reconnaissance commands; the model came back with `systeminfo`, `wmic`, `tasklist`, `net`, `ipconfig`, `whoami`, and `dsquery`. In 2026, Bitdefender's investigation of a 3AM ransomware intrusion found an agentic AI loop driving parts of the attack, and four of the five most commonly abused binaries from Bitdefender's earlier research (`netsh.exe`, `powershell.exe`, `reg.exe`, and `rundll32.exe`) appeared in it. AI changes who can run the playbook; so far it hasn't changed the playbook.

![Figure 2: Scatter plot of the top 100 LOTL tools plotted by overall commonality on the x-axis (0.00 Less common to 1.00 More common) and Total severity score on the y-axis (10K to 1M). Labeled points include cmd.exe, powershell.exe, net.exe, net1.exe, hostname.exe, tacticalrmm.exe, cscript.exe, rundll32.exe, taskhostw.exe, csc.exe, netsh.exe, schtasks.exe, quser.exe, w32tm.exe, wmic.exe, swupdater.exe, sc.exe, mpcmdrun.exe, taskkill.exe, svchost.exe, screenconnect.windowsclient.exe, microsoftedgeupdate.exe, reg.exe, certutil.exe, compattelrunner.exe, regsvr32.exe, pwsh.exe, tasklist.exe, updater.exe, atbroker.exe, adobearm.exe, ipconfig.exe, ping.exe, searchprotocolhost.exe, sethc.exe, and rdpclip.exe.](figure-2)

**FIGURE 2**
Top 100 LOTL tools plotted by their overall commonality and total severity scores. The upper right holds tools that are both widespread and associated with many attacks.

- **Y-axis:** Total severity score (`10K`, `100K`, `1M`)
- **X-axis:** `0.00` (Less common), `0.25`, `0.50`, `0.75`, `1.00` (More common)
- **Labeled tools:** `cmd.exe`, `powershell.exe`, `net.exe`, `net1.exe`, `hostname.exe`, `tacticalrmm.exe`, `cscript.exe`, `rundll32.exe`, `taskhostw.exe`, `csc.exe`, `netsh.exe`, `schtasks.exe`, `quser.exe`, `w32tm.exe`, `wmic.exe`, `swupdater.exe`, `sc.exe`, `mpcmdrun.exe`, `taskkill.exe`, `svchost.exe`, `screenconnect.windowsclient.exe`, `microsoftedgeupdate.exe`, `reg.exe`, `certutil.exe`, `compattelrunner.exe`, `regsvr32.exe`, `pwsh.exe`, `tasklist.exe`, `updater.exe`, `atbroker.exe`, `adobearm.exe`, `ipconfig.exe`, `ping.exe`, `searchprotocolhost.exe`, `sethc.exe`, `rdpclip.exe`

That view still rewards volume, though. A tool that runs everywhere will rack up severity scores even if any single use of it is rarely a problem. So we kept the same 100 tools and swapped the x-axis for an abuse ratio, which reflects how likely a tool is to be involved in malicious activity relative to its baseline usage (using an odds ratio). Tools to the right of the dashed line in Figure 3 (next page) are abused more than their commonality would predict, and tools to the left are abused relatively less often.

PowerShell lands almost exactly on the line: its abuse is proportional to its enormous use, with an abuse ratio of approximately 1. `cmd.exe` and the discovery pair `net1.exe` and `hostname.exe` sit well to the right, with an above average abuse ratio. The interesting territory is further right still: tools that aren't used much, but when they appear, the odds of malice are many times higher than for the everyday utilities.

Several of the highest abuse ratios in the dataset belong to RMM and remote-support products: Tactical RMM, ScreenConnect, LogMeIn. They aren't built into Windows, so catalogs like LOLBAS that focus on Microsoft binaries don't include them. But they behave like LOTL tools in every way that matters: signed, trusted, and designed to give someone full control of a machine from somewhere else.

Also in the high-ratio zone: `csc.exe`, the C# compiler that ships with the .NET Framework. Attackers use it to compile malicious code on the victim's own machine, so the payload never crosses the network as a finished executable. And `quser.exe`, a simple utility that lists who's logged on, fits the discovery pattern we keep seeing. We suspect most SOCs aren't paying attention to either.

> **When your management tools become their access tools.** This finding lands hardest on managed service providers, whose business runs on RMM platforms: allowlisted, purpose-built for remote control, which is exactly what an attacker wants, minus the licensing. Bitdefender has observed attackers pairing LOTL techniques with legitimate RMM tools as part of a broader shift toward malware-free operations, and CISA has warned that everyone from cybercriminals to state-sponsored groups uses RMM software for persistence and command and control (CISA AA23-025A).
>
> Three practical consequences. First, an RMM product your organization does not use appearing on an endpoint is a finding, not a curiosity. Second, Bitdefender has seen cases where the abused agent was left behind by a previous service provider, still installed and still trusted; removing tools that are no longer in use matters as much as watching the ones that are. Third, if you are a service provider, your own tooling deserves a place on your own watchlist, because an attacker who compromises it inherits every trust relationship you have built.

![Figure 3: Scatter plot of the top 100 LOTL tools plotted by overall abuse ratio on a log x-axis (0.1 Low abuse ratio to 100.0 High abuse ratio) and Total severity score on the y-axis (1K to 1M), with a vertical dashed reference line at 1.0 marking abuse proportional to use.](figure-3)

**FIGURE 3**
Top 100 LOTL tools plotted by their overall abuse ratio and total severity scores. The dashed line marks abuse proportional to use. The far right contains risky tools your SOC might be missing.

- **Y-axis:** Total severity score (`1K`, `10K`, `100K`, `1M`)
- **X-axis:** `0.1` (Low abuse ratio), `1.0`, `10.0`, `100.0` (High abuse ratio)
- **Labeled tools:** `cmd.exe`, `powershell.exe`, `net1.exe`, `net.exe`, `hostname.exe`, `cscript.exe`, `tacticalrmm.exe`, `rundll32.exe`, `taskhostw.exe`, `schtasks.exe`, `netsh.exe`, `csc.exe`, `wmic.exe`, `quser.exe`, `w32tm.exe`, `taskkill.exe`, `screenconnect.windowsclient.exe`, `swupdater.exe`, `sc.exe`, `svchost.exe`, `compattelrunner.exe`, `feishu.exe`, `mpcmdrun.exe`, `reg.exe`, `microsoftedgeupdate.exe`, `regsvr32.exe`, `pwsh.exe`, `certutil.exe`, `updater.exe`, `expand.exe`, `officec2rclient.exe`, `wermgr.exe`, `screenconnect.clientservice.exe`, `tasklist.exe`, `atbroker.exe`, `python.exe`, `adobearm.exe`, `ipconfig.exe`, `icacls.exe`, `vc_redist.exe`, `logmein.exe`, `onebupdateservice.exe`, `updatersetup.exe`, `wsmprovhost.exe`, `rhc.exe`, `bginfo.exe`, `sethc.exe`, `searchprotocolhost.exe`, `easyasvpngo.exe`, `ping.exe`, `onedrivesetup.exe`, `bginfo64.exe`, `sppextcomobj.exe`, `rdpclip.exe`, `codex-command-runner.exe`, `obupdateservice.exe`, `nltest.exe`

At the far left, `certutil.exe` and `ping.exe` have some of the lowest abuse ratios in the set, but don't misread that. They made this top-100 list because of the total severity they accumulate; their ratios are low because massive legitimate use buries the abuse, not because attackers ignore them. Both appear in CISA's Volt Typhoon advisory. A low ratio means malicious use is harder to spot, not safer to ignore. That is exactly where behavioral context, the subject of Part 2, matters most.

### Does geography change the list?

Attackers don’t use the same tools everywhere, and the organizations they target don’t either. Software, admin habits, and active campaigns all vary from region to region. If your SOC covers environments in multiple parts of the world, a single global watchlist may not reflect what’s most likely to show up in each of them.

So we checked how malicious use of commonly abused tools splits across three regions: the U.S., Europe, and Asia-Pacific. Then we made a chart. Each dot in Figure 4 is a tool, and its position shows how that tool’s malicious use is divided among the three regions. The closer a dot sits to a corner, the more its abuse is concentrated in that region. A dot in the middle is abused in roughly equal measure everywhere, and dots along an edge are split mostly between the two regions at either end.

![Figure 4: Ternary plot showing malicious LOTL tool use distributed across EU (top), US (bottom left), and APAC (bottom right).](figure-4)

**FIGURE 4**
Ternary plot of malicious LOTL tool use by region. A tool near the corner is abused mostly in that region; one in the middle about evenly everywhere; one on an edge is split between the two regions at its ends.

- **Corners:** `EU` (top), `US` (bottom left), `APAC` (bottom right)
- **Labeled tools:** `chrome.exe`, `netsh.exe`, `microsoftedgeupdate.exe`, `sc.exe`, `securityhealthsetup.exe`, `taskhostw.exe`, `chrome_installer_uncompressed.exe`, `python.exe`, `mpcmdrun.exe`, `updatersetup.exe`, `svchost.exe`, `cmd.exe`, `powershell.exe`, `net1.exe`, `expand.exe`, `cscript.exe`, `net.exe`, `compattelrunner.exe`, `hostname.exe`, `reg.exe`

A few anchors: `hostname.exe` sits almost on top of the US corner, notable given its prominence among security events. `reg.exe` and `compattelrunner.exe` cluster tightly in the APAC corner. `netsh.exe` drifts toward Europe. `cmd.exe` is among the more evenly spread tools in the set. These patterns repeat across two independent measurement windows, which is why we're comfortable showing them. Still, watchlists are local things, so look up the tools you care about and check them against what you actually see.

---

## Part 2: Profiling Malicious vs Mundane

Knowing which tools carry risk is half the picture. The other half is what those tools are doing that makes them risky, and that's where detection actually happens. We'll view behavior through MITRE ATT&CK techniques, with one thing clear up front: these aren't lists of what each tool could theoretically do. They're what Bitdefender observed the tools doing in real environments during the measurement window.

### Does commonality correlate with functionality?

We'll start with something fairly simple. In general, the more widely used a tool is, the wider the range of techniques it employs (Figure 5). That makes sense; more useful tools get used more often. The least common tools are typically tied to just a couple of techniques, while the most common are tied to around eight (and a few are linked to dozens).

Part of that is volume: a tool that runs billions of times gets more chances to be seen doing something unusual. But it's also by design. PowerShell and `cmd.exe` are general-purpose on purpose, which means a broader spectrum of normal, which means more room for an attacker to hide inside it. That cuts both ways, and the defensive edge of it is blunt but real: if a user or system has no legitimate need for a broad, general-purpose tool, taking it away removes a lot of attacker room in one step.

![Figure 5: Chart showing distinct ATT&CK techniques observed per tool on a log scale (1 to 200) across usage deciles from Least Common to Most Common, with a black median line and shaded spread. Annotations indicate that least common tools are associated with only a handful of techniques, while most common tools are often associated with 10+ techniques.](figure-5)

**FIGURE 5**
Distinct ATT&CK techniques observed per tool, by usage decile from least to most common. The black line marks the median for each tier; the shading shows the spread.

- **Y-axis:** ATT&CK Techniques (log scale): `1`, `2`, `5`, `10`, `25`, `50`, `100`, `200`
- **X-axis:** Commonality group (`Least Common` to `Most Common`)
- **Annotations:**
  - _Most common tools often associated with 10+ techniques_
  - _Least common tools associated with only a handful of techniques_

### Which behaviors actually signal abuse?

We analyzed all the techniques observed in LOTL tool activity to determine which were most likely to be associated with abuse. Figure 6 plots each technique by how often it was observed overall (x-axis) and how likely it was to be part of malicious activity (y-axis).

![Figure 6: Scatter plot of ATT&CK techniques associated with LOTL activity, showing Total observations on the x-axis (100 to 100,000,000) and Posterior likelihood malicious on the y-axis (0.00% to 0.75%), with the 15 strongest signals of abuse labeled.](figure-6)

**FIGURE 6**
ATT&CK techniques associated with LOTL activity, plotted by total observations vs. likelihood of being malicious. The 15 strongest signals of abuse across all LOTL activity are labeled.

- **Y-axis:** Posterior likelihood malicious (`0.00%`, `0.25%`, `0.50%`, `0.75%`)
- **X-axis:** Total observations (`100`, `100,000`, `100,000,000`)
- **Labeled techniques:** Reflective Code Loading, Pre-OS Boot, Encrypted Channel, Debugger Evasion, Non-Application Layer Protocol, BITS Jobs, Email Collection, Web Service, Non-Standard Port, Steal Web Session Cookie, Lateral Tool Transfer, Create or Modify System Process, Use Alternate Authentication Material, Native API, Access Token Manipulation

> **How Bitdefender attributes techniques.** When GravityZone records a security event, the behaviors involved (process relationships, command parameters, file and registry activity, network connections) are mapped to MITRE ATT&CK techniques at detection time. A technique appears in this analysis only because a tool was seen performing it.

Techniques most strongly associated with abuse tend to be rare, and the ones we see all the time sit near the bottom of the chart. Given that nearly all LOTL activity is legitimate, that's not too surprising, but it does matter for detection.

We should also say something about scale before going further. Even the top technique on this chart is malicious less than 1% of the time it's observed. That sounds small until you compare it to the baseline from earlier in the report, where 0.0016% of all LOTL tool usage was malicious.

The high-signal techniques cluster into a handful of groups:

- **Running code in memory and evading analysis.** Reflective code loading (loading code directly into memory rather than writing it to disk) tops the chart; it's a hallmark of fileless attacks. Debugger evasion, where code checks whether it's being watched before it runs, is nearby. Neither is part of anyone's routine administration.
- **Boot tampering.** Pre-OS boot activity is rare, yet carries one of the highest malicious likelihoods on the chart.
- **Unusual network behavior.** Encrypted channels, non-application-layer protocols, non-standard ports, web-service callbacks. When a built-in utility starts encrypting its own traffic or talking on odd ports, ask who it's talking to.
- **Persistence and moving things around.** BITS jobs (abusing the Windows background transfer service) and lateral tool transfer both rank high.
- **Credentials and data.** Stealing web session cookies, using alternate authentication material, and email collection all point at account takeover and harvesting.

Down in the bottom-right live the techniques you see constantly: access token manipulation, native API use, service creation, remote access tooling. Plenty of malicious activity involves them, but they're part of so much legitimate activity that any single sighting tells you little on its own. The fix for that isn't to ignore them. It's context, specifically which tool is doing them. That's next, and it's where this report does its most useful work.

### Do LOTL tools have different abuse profiles?

Every tool has built-in functionality, but admins and attackers often use them for slightly different tasks. This means we can create profiles of what legitimate use and abuse look like and, most importantly, how they differ. We’ll demonstrate this for `wmic.exe`, the command-line interface to Windows Management Instrumentation (WMI).

![Figure 7: Scatter plot comparing the share of benign vs. malicious events involving each ATT&CK technique for wmic.exe. Benign share runs from 20% to 0% along the x-axis, Malicious share runs from 0% to 30% along the y-axis, and a dashed diagonal line separates malicious-leaning techniques above from benign-leaning techniques below.](figure-7)

**FIGURE 7**
Techniques observed for `wmic.exe` by share of malicious vs. benign events involving each technique. Techniques above the dashed line lean malicious; below it, benign.

- **Y-axis:** Malicious (`0%`, `10%`, `20%`, `30%`)
- **X-axis:** Benign (`20%`, `15%`, `10%`, `5%`, `0%`)
- **Labeled techniques:** Windows Management Instrumentation, Access Token Manipulation, Exploitation for Client Execution, Command and Scripting Interpreter, System Information Discovery, System Network Configuration Discovery, System Network Connections Discovery, Execution Guardrails, System Services
- **Annotation:** _Access token manipulation was observed in about 20% of malicious events involving wmic.exe and nearly none of the benign activity associated with that process._

Microsoft deprecated `wmic.exe`, but it remains almost everywhere. Admins and management software (SCCM and its kin) use it to pull system details and run tasks on local and remote machines. Attackers use it for the same reasons. Volt Typhoon ran reconnaissance through it against US critical infrastructure (CISA AA23-144A), and LameHug's AI-written playbook reached for it in 2025.

Figure 7 contrasts legitimate and malicious use of `wmic.exe`, with each dot representing a technique. The x-axis shows the share of benign `wmic.exe` events that involved that technique, and the y-axis shows the share of malicious events. Techniques sitting on the dashed line show up about equally in both. The further a dot sits above the line, the more that technique leans toward malicious use (and the further below, the more it leans benign).

Access Token Manipulation is the outlier here. It appears in about 20% of malicious `wmic.exe` events and almost none of the benign ones. Access tokens are how Windows tracks who a process runs as; manipulating them is how an attacker impersonates another user or escalates privileges. Administrators have essentially no reason to do that with `wmic.exe`, which makes this single pairing one of the cleanest detection opportunities in the entire dataset. Meanwhile, WMI activity itself shows up heavily in both columns (that's just what the tool is for), and the network-discovery techniques actually lean benign.

This gets at a question that matters a lot for defenders: When does a trusted administrative tool cross the line into a weapon? Figure 7 shows how often each technique appears with `wmic.exe`, but not whether a technique is more concerning when coming from `wmic.exe` than from elsewhere.

To investigate that, we compared how risky each technique is when `wmic.exe` performs it relative to that technique's base rate across all tools. This helps surface pairings that are risky in the specific context of `wmic.exe`, including some involving less common techniques that a global rule might not catch. Techniques in the top section of Figure 8 are more likely to be malicious when `wmic.exe` does them, and those in the bottom are less likely.

![Figure 8: Diverging horizontal bar chart ranking abuse behaviors for wmic.exe relative to the baseline across all tools, with higher-risk behaviors extending right in the top half and lower-risk routine behaviors extending left in the bottom half.](figure-8)

**FIGURE 8**
Top abuse behaviors to monitor for `wmic.exe`. Behaviors ranked by likelihood of malicious activity when performed by `wmic.exe`, absent any other warning signs.

> **How to read profile tables.** Each profile ranks the behaviors observed from one tool. The vertical line is the baseline: how concerning that behavior is coming from any tool. Bars extending right mean the behavior is more concerning when this tool performs it; bars extending left, less. The top half is an investigate list; the bottom half is noise you can safely damp. Six tools get this treatment in this report.

The top of the table is a SOC to-do list: impair defenses, ingress tool transfer, obfuscated files or information. That is `wmic.exe` disabling security tooling, pulling files in from outside, or hiding what it runs. Those pairings are worth investigating on their own, with no other alert required. The bottom is just as useful in the opposite direction: `wmic.exe` doing registry queries, software inventory, or scheduled-task work is less concerning than those techniques generally. That's the routine management traffic that makes blanket wmic alerts unbearable.

This is the trade-off blocklists can't make. Blocking `wmic.exe` outright, even though it's in daily use, breaks things; alerting on every use buries analysts. Targeting the tool-and-behavior pair helps avoid both of those traps.

### Is abuse easier to spot in some tools?

Now that we’ve demonstrated that it's possible to differentiate malicious vs. benign usage of a LOTL tool based on observed behaviors, let's extend that beyond a one-off example. One tool makes a nice illustration, but defenders need to know whether this approach is realistic at scale, across the tools they actually see every day.

To kick that off, we first looked for tools with a high contrast between the techniques observed in malicious vs. benign use. Figure 9 shows the outcome of that process. The pink-shaded group on the right holds the tools that differ most substantially in the techniques associated with malicious vs. benign usage. The group on the lower left is the opposite (tools whose malicious and benign behavior look a lot alike).

![Figure 9: Scatter plot of common tools showing contrast between malicious and benign behaviors, with Most benign technique percentile on the x-axis (0% to 75%) and Most malicious technique percentile on the y-axis (0% to 75%). A shaded region on the right highlights higher-contrast tools, while the lower-left holds lower-contrast tools.](figure-9)

**FIGURE 9**
Common tools' contrast between malicious and benign behaviors

- **Y-axis:** Most malicious technique percentile (`0%`, `25%`, `50%`, `75%`)
- **X-axis:** Most benign technique percentile (`0%`, `25%`, `50%`, `75%`)
- **Regions:** _Lower contrast_ (left), _Higher contrast_ (pink-shaded region on the right)
- **Labeled tools:** `powershell.exe`, `sc.exe`, `taskhostw.exe`, `svchost.exe`, `cmd.exe`, `netsh.exe`, `reg.exe`, `setup.exe`, `wmic.exe`, `taskkill.exe`, `rundll32.exe`, `cscript.exe`, `tasklist.exe`, `git.exe`, `winscp.exe`

The encouraging news: the high-contrast set includes most of the heavy hitters from Part 1: `powershell.exe`, `cmd.exe`, `rundll32.exe`, `wmic.exe`, `netsh.exe`. The tools that matter most are also the ones where behavior is most informative. The set also surfaces names that haven't come up yet: `sc.exe` (the service control utility) and `taskkill.exe`, and, more surprisingly, `git.exe` and `winscp.exe`. Developer and file-transfer tools are living-off-the-land tools too; attackers move data and payloads with whatever respectable software is already installed.

### Five more abuse profiles for LOTL tools

Let’s apply the same analysis to five more common tools in the high-contrast region of Figure 9. Each gets a short introduction covering what it is, who uses it, and how attackers have abused it, which is then followed by a chart depicting the relative risk of observed techniques.

#### reg.exe

`reg.exe` edits the Windows registry from the command line: the configuration store for nearly everything on the system. Installers, scripts, and admins use it constantly. Attackers use it to persist (autorun keys) and to steal credentials. Volt Typhoon exported password-hash hives with it (CISA AA23-144A), and in this dataset its malicious use concentrates sharply in Asia-Pacific environments.

The profile has one standout: system service discovery carries far more relative risk than anything else on its list, while modify registry, the thing `reg.exe` exists to do, falls on the low-concern side. `reg.exe` editing the registry is routine; `reg.exe` enumerating services is someone mapping what’s running on the box.

![Figure 10: Diverging horizontal bar chart showing top abuse behaviors to monitor for reg.exe relative to baseline.](figure-10)

**FIGURE 10**
Top abuse behaviors to monitor for `reg.exe`

#### rundll32.exe

`rundll32.exe` exists to run code packaged inside DLLs; Windows itself and legitimate installers invoke it constantly. That also makes it a free execution vehicle: an attacker who points it at a malicious DLL gets their code run by a signed Microsoft binary. It has been a fixture of loader and ransomware tradecraft for years, most recently in Bitdefender's 3AM ransomware investigation, where it appeared inside an AI-assisted attack chain.

![Figure 11: Diverging horizontal bar chart showing top abuse behaviors to monitor for rundll32.exe relative to baseline.](figure-11)

**FIGURE 11**
Top abuse behaviors to monitor for `rundll32.exe`

The profile matches that reputation. It reads like the later, destructive stages of an attack: data destruction and data encrypted for impact rank high alongside subvert trust controls and access token manipulation. Note also that subverting trust controls is the strongest signal of abuse for `rundll32.exe` but indicates the exact opposite for `wmic.exe`. Once again, context matters.

#### svchost.exe

`svchost.exe` is the host process for Windows services; dozens of instances run on any healthy system, launched by the operating system itself. Almost nobody runs it by hand, which is exactly why malware likes to use its name or inject into the real thing: unfamiliar activity hides under the most familiar process name on the box.

![Figure 12: Diverging horizontal bar chart showing top abuse behaviors to monitor for svchost.exe relative to baseline.](figure-12)

**FIGURE 12**
Top abuse behaviors to monitor for `svchost.exe`

The profile flips the patterns. Modify registry is high-concern here even though it’s low-concern for `reg.exe`; access token manipulation, the alarm bell for `wmic.exe`, is the least concerning technique on svchost’s list, because hosting services and juggling tokens is its normal job.

#### tasklist.exe

`tasklist.exe` prints the list of running processes. Help-desk staff and scripts use it for troubleshooting, and it changes nothing it touches. For an attacker, it answers an urgent early question, “Which security products are running on this box?” It’s part of Volt Typhoon’s documented command set (CISA AA23-144A).

![Figure 13: Diverging horizontal bar chart showing top abuse behaviors to monitor for tasklist.exe relative to baseline.](figure-13)

**FIGURE 13**
Top abuse behaviors to monitor for `tasklist.exe`

The most surprising profile in the set: essentially all of `tasklist.exe`’s tool-specific risk sits in a single pairing, access token manipulation. A tool that only reads, seen alongside token handling, has little honest explanation. It is one of the cleanest investigate-on-sight signals in the data.

#### cmd.exe

`cmd.exe` is the legacy Windows shell: decades of scripts, scheduled tasks, and installers run through it, on effectively every endpoint. It appears in many intrusions for the same reason: it’s the glue that launches everything else. LameHug’s AI-generated commands simply assumed it was there.

No single signature behavior here; the risk spreads across defense evasion, execution, and impact: hide artifacts, inter-process communication, indicator removal, inhibit system recovery. Hiding activity and blocking recovery is the cluster worth watching. And in a final inversion, access token manipulation, the alarm for `wmic.exe` and `tasklist.exe`, is `cmd.exe`’s most benign behavior.

![Figure 14: Diverging horizontal bar chart showing top abuse behaviors to monitor for cmd.exe relative to baseline.](figure-14)

**FIGURE 14**
Top abuse behaviors to monitor for `cmd.exe`

Read the six together and the lesson is plain: access token manipulation alone is a loud alarm from `wmic.exe` or `tasklist.exe` and routine background noise from `svchost.exe` or `cmd.exe`. A single global rule for the technique either misses the abuse or floods you with noise. Tool and technique, together, avoid the trade-off.

---

## What to Do with All of This

Parts 1 and 2 add up to an uncomfortable picture. The tools attackers favor are the same ones that keep every Windows estate running, malicious use is about 16 in every million executions, and the same behavior can be an alarm from one tool and routine from another. This part covers what to do about it: it provides a watchlist, items to check against your own telemetry, and guidance from Bitdefender.

### The watchlist

One page, compiled from the profiles. High-concern pairings are investigation triggers on their own; low-concern pairings are context that should dampen alerts, not raise them.

| Tool | Investigate on sight | Routine for this tool |
| --- | --- | --- |
| `wmic.exe` (Fig. 8) | Impair defenses · ingress tool transfer · obfuscated files or information · access token manipulation | Registry queries · software and service discovery · scheduled tasks |
| `reg.exe` (Fig. 10) | System service discovery · sandbox evasion · execution guardrails | Modify registry · user execution · logon scripts |
| `rundll32.exe` (Fig. 11) | Subvert trust controls · access token manipulation · data destruction · data encrypted for impact · drive-by compromise | Location discovery · user execution · inter-process communication |
| `svchost.exe` (Fig. 12) | Sandbox evasion · modify registry · hijack execution flow · elevation control abuse · binary proxy execution | Service discovery · scheduled tasks · access token manipulation |
| `tasklist.exe` (Fig. 13) | Access token manipulation · hide artifacts · log enumeration | Process listing · software discovery · location discovery |
| `cmd.exe` (Fig. 14) | Hide artifacts · inter-process communication · indicator removal · inhibit system recovery | Access token manipulation · boot or logon autostart |
| Any RMM or remote-support tool | Presence in an environment that didn't deploy it | Presence where it's the managed standard |

### Eight questions for your own telemetry

1. Which of your users ran a shell (`powershell.exe`, `cmd.exe`) yesterday, and how many look suspicious?
2. Do service accounts in your environment ever run `hostname.exe`, `whoami.exe`, or `quser.exe`? Should they?
3. Is there any RMM or remote-support software in your environment your team did not deploy, or did not remove when a previous provider left?
4. Has `csc.exe` (the .NET compiler) ever executed on a non-developer machine?
5. When did `wmic.exe` last touch access tokens in your environment, and did anyone investigate?
6. Which endpoints ran `net.exe` or `net1.exe` against domain groups in the last month?
7. Can your tooling tell you what a signed Windows binary did, or just that it ran?
8. If an attacker used only the tools already on your endpoints, which of your current alerts would fire?

### Practical guidance from Bitdefender

1. **Remove what has no reason to be there.** The breadth finding cuts both ways: general-purpose tools give attackers the most room to hide, so they're also where restriction buys the most. Inventory which users and systems genuinely need PowerShell, `wmic.exe`, scripting hosts, and compilers, and remove or restrict the rest. The goal isn't to block tools defenders can't live without; it's to stop granting every endpoint capabilities only attackers will use.
2. **Build your watchlist from pairs, not tools.** As the profiles showed, the same technique can indicate an attack from one tool and background noise from another. Alert on risky tool-and-behavior pairings, and treat the rare, high-signal techniques (reflective code loading, boot tampering, debugger evasion) as investigation triggers in their own right.
3. **Treat unexpected remote access software as an incident.** Not a cleanup item, not a policy ticket. If an RMM product your organization didn’t deploy runs on an endpoint, assume someone is using it for exactly what it was designed for.
4. **Baseline your discovery commands.** `hostname.exe`, `net.exe`, and `quser.exe` are an attacker’s first minutes on a system, and they’re cheap to baseline, because most environments have predictable patterns for who runs them and from where. Deviations are early, inexpensive signals.
5. **Restrict first, then judge detection by behavior.** Once unneeded tools and capabilities are gone, leverage detection that understands context. Can your stack see what a trusted binary does and score it against its normal behavior? Restriction per user, plus detection that reads tool plus behavior, is what eight million security events argue for.

![Figure 15: Decision flowchart for every tool-and-behavior pair: starting from "A LOTL tool on an endpoint", asking "Does this user ever use it?" (if no: "Remove it for this user"; if yes: ask "Do they use this capability?"), and if no: "Block the capability", or if yes: "Allow — and detect in context".](figure-15)

**FIGURE 15**
Two questions that decide the right defense for every tool-and-behavior pair: what a user never uses can be removed outright; what they use, but only partly, keeps working with the unused capabilities blocked; only what remains needs watching.

- **A LOTL tool on an endpoint** → **Does this user ever use it?**
  - **no** → **Remove it for this user**
  - **yes** → **Do they use this capability?**
    - **no** → **Block the capability**
    - **yes** → **Allow — and detect in context**

### Why detection and blocking each fall short

Most organizations answer living-off-the-land risk in one of two ways.

The first is detection: let the tools run, and rely on endpoint detection to flag suspicious use for review. This report shows why that approach is necessary (context genuinely separates malicious from benign use of the same binary) and also what it costs. At roughly 16 malicious uses per million, the analyst triaging LOTL alerts is searching for the rarest kind of needle, and every benign event reviewed is paid for in attention most security teams don't have to spare.

The second is policy: application control or allowlisting that blocks the tools outright. The same data shows why that holds only at the edges. These binaries are the operational plumbing of Windows; `net.exe` and `powershell.exe` run constantly, everywhere, for legitimate reasons. A fleet-wide policy strict enough to deny attackers breaks administration; one loose enough to keep the help desk running denies attackers nothing. And a static policy has to be written for everyone at once, while the usage measured here varies by organization, by team, and by individual user.

The data points at a third approach, because the legitimate use that makes blanket blocking impossible isn't spread evenly. Even at the organization level, several of the high-contrast tools never appear in a third to half of environments: `tasklist.exe` ran in just 40% of organizations during the window, `git.exe` in 48%, `cscript.exe` in 57%.

![Figure 16: Chart showing the share of organizations where each high-contrast tool ran at least once during the measurement window.](figure-16)

**FIGURE 16**
Share of organizations where each high-contrast tool ran at least once during the measurement window.

Within an organization, use concentrates further still, by team, by role, and by individual user, and most users have no need for most of these tools:

![Figure 17: Grid illustrating tool usage across organizational roles (IT admin, Help desk, Developer, Finance, Sales, HR, Marketing, Legal) for powershell, cmd, hostname, net, sc, reg, certutil, and wmic. Most cells are empty ("never used"), while active cells show either "used by this user" or "used, but some capabilities never".](figure-17)

**FIGURE 17**
Who actually uses which tools: a filled cell means that user ran the tool during the measurement window. Most of the grid is empty: attack surface that can be removed per user at no operational cost. (Illustrative pattern; per user telemetry is not part of this dataset.)

- **Tools (columns):** `powershell`, `cmd`, `hostname`, `net`, `sc`, `reg`, `certutil`, `wmic`
- **Roles (rows):** `IT admin`, `Help desk`, `Developer`, `Finance`, `Sales`, `HR`, `Marketing`, `Legal`
- **Legend:**
  - _used by this user_
  - _never used_ (never used: an attacker landing here finds an empty toolbox)
  - _used, but some capabilities never_

Roles are only a rough guide, though. Two people in the same department can rely on different tools, or use the same tool in different ways: one help desk analyst runs PowerShell scripts every day, another never opens it. A policy written per role either blocks someone’s real work or leaves capabilities open for everyone in that role who never needs them. The unit that fits is the individual user.

An endpoint that has never run `wmic.exe` loses nothing when `wmic.exe` is blocked there, and an attacker landing on it finds the cave empty: nobody says "it's dangerous to go alone, take this." The same logic reaches inside the tools that can't be removed. An administrator may need PowerShell every day and still never once run it with encoded commands, so that capability can be blocked for them while the tool keeps working. This is the hardening mirror of this report's central detection finding: the meaningful unit is the tool-and-behavior pair, whether you're watching it or switching it off.

GravityZone PHASR (Proactive Hardening and Attack Surface Reduction) automates this approach. It learns which tools each user needs and which features of those tools they use, then restricts everything else for that user. Tools a user never runs are blocked for them. Tools they need keep working, but the features they never use, and attackers often do, are turned off. This removes most LOTL techniques from an attacker’s reach instead of leaving them to be detected later. Teams can do this manually with application control, as guidance point 1 describes. In practice, keeping track of what every user needs, and updating it as their work or threat vectors change, takes more time than most teams have.

Learn more about Living off the Land Attacks and GravityZone PHASR.

---

## About the Contributors

### About Bitdefender

Bitdefender is a cybersecurity leader delivering best-in-class threat prevention, detection, and response solutions worldwide. Guardian over millions of consumer, enterprise, and government environments, Bitdefender is one of the industry’s most trusted experts for eliminating threats, protecting privacy, digital identity and data, and enabling cyber resilience. With deep investments in research and development, Bitdefender Labs discovers hundreds of new threats each minute and validates billions of threat queries daily. The company has pioneered breakthrough innovations in antimalware, IoT security, behavioral analytics, and artificial intelligence and its technology is licensed by more than 180 of the world’s most recognized technology brands. Founded in 2001, Bitdefender has customers in 170+ countries with offices around the world. Trusted. Always.

For more information, visit [https://www.bitdefender.com](https://www.bitdefender.com).

### About Cyentia Institute

The Cyentia Institute is a highly regarded research and data science firm working to advance cybersecurity knowledge and practice. We accomplish that goal by collaborating with security companies to publish data-driven research on a range of topics and through analytic services that help our customers manage cyber risk more confidently.

Cyentia is derived from _Scientia_, the Latin word for Science. We pronounce it “sci-en-tee-ah” but don’t begrudge variations. The brand conveys our pursuit of applying data science to cybersecurity.

Learn more at [https://www.cyentia.com](https://www.cyentia.com).

---

[^1]: Two weeks may not sound like much, but it yields an extremely large volume of telemetry. Frindings from this sample are consistent with Bitdefender’s analysis of related datasets and are thus generally applicable to any other time period.
[^2]: Bitdefender scores each security event by taking into account a variety of factors that together indicate the likelihood and severity of malicious activity. More info: [https://www.bitdefender.com/business/support/en/77209-107389-edr-severity-score.html](https://www.bitdefender.com/business/support/en/77209-107389-edr-severity-score.html)

<!-- CONVERSION_METADATA: {"source": "https://github.com/jacobdjwilson/awesome-annual-security-reports", "date": "2026-12-23", "model": "gemini-4-hydrogen"} -->
