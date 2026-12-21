EXPO
sing.
human
risk

Introduction
In our current cybersecurity
environment, where threat actors
carry snazzy monikers like ‘Volt
Typhoon’ and ‘Dark Scorpius’,
it’s unfortunate that everyday
users often get overlooked or
underestimated in cyber risk
assessments.
|     | Key Findings  |      03 |
| --- | ------------- | ------- |
But ask security leaders about what
keeps them up at night—where
they feel the most exposed—and it’s  Benchmarking Risky Behavior        04
likely they’ll mention threats lurking
inside their own organizations.        Real-world phishing        06
We aim to flip the script on human
|     |        Malware events   |      11 |
| --- | ----------------------- | ------- |
risk in this report—expose it in
order to reduce our exposure to it.
|     |        Browsing violations   |      15 |
| --- | ---------------------------- | ------- |
We’ll shine the light of data from
Mimecast’s expansive telemetry on
|     | When Risk Becomes Habit  |       18 |
| --- | ------------------------ | -------- |
what risky behavior looks like, how
often it occurs, and who’s engaging
| in it.  |        Repetitive risky behaviors   |       19 |
| ------- | ----------------------------------- | -------- |

Here’s a sample of
|     |        Multiple risky behaviors  |       20 |
| --- | -------------------------------- | -------- |
what we uncovered.

|     |        Risky users: targeted or tricked  |       23 |
| --- | ---------------------------------------- | -------- |
|     | Conclusion                               |       25 |

Exposing Human Risk Page | 3
key
48% Almost half of
employees engaged in
behaviors that exposed
their organizations to
cyber risk.
fin
1/3 Of users violated web
browsing policies
meant to keep
web
browsing them safe.
din
5% Expect about 5% of
your workforce to fall
for phishing attacks
phishing
attacks each year.
gs.
13% Click rates on phishing
emails among users
averaged 13%. Training
phishing
emails reduces that by 25%.
1 in 7 Who are these risky employees?
About malware-prone
10+
employees triggered Executives, sales, and the board of
directors top our list for risk exposure.
events each.
Read on to discover other “phishy”
profiles based on role and tenure.

Benchmarking
Risky Behavior
This section measures how
often employees engage
in behaviors that put their
organizations at risk to
various cybersecurity threats.
r i S K

%84
Exposing Human Risk Page | 5
phishing
We focus on three types of risky behaviors:
clicking on phishing emails, downloading
or executing malware, and violating web
browsing policies. These aren’t mutually
malware exclusive, of course, and we’ll examine rates of
recidivism in a later section.
Overall, almost half (48%) of all users engaged
in at least one of these behaviors during the
web timeline of our analysis. Browsing violations
browsing
occurred most often (36% of users) and
malware events were the least common at
~2% of users.
Figure 1: Percentage of users engaging in risky behaviors
We’ve included two categories for phishing in If you’re wondering how well that works, hold
the chart, one for clicking on real, malicious that thought—we’ll get there. For now, just
phishing attempts and another for simulated note that users are less likely to fall for real
phishing exercises run by their organizations phish than the fake ones.
to help inoculate them against the real thing.

Exposing Human Risk Page | 6
Real-world Observed phishing attempts
phishing
We’ve already shown that 7% of all users were
hooked by at least one phishing email. But
let’s back up and establish some prerequisite
While phishing isn’t the most common according measures. Over one-third (36.7%) of users never
to Figure 1 above, we’ll start here because it’s received a real-world phishing attempt during
arguably top of mind when people think of the span of time in which historical event data
human risk. And there’s good reason for that. is available (which differs for each organization
The long-running and widely regarded Data and user).
Breach Investigations Report from Verizon
consistently lists phishing as a top threat action. Among users who did receive phishing attempts,
Cyentia Institute’s Information Risk Insights Study the typical rate was approximately six per year,
found that phishing was among the top three though there is variation in that rate across the
initial access techniques for 18 of 20 sectors. user population. This can be seen in figure 2
below (each dot represents 1% of users).
How often do phishing attacks cross Mimecast? About 13% of users received fewer than one
How likely are users to click on them? How phish per year, but 4% of them were targeted
many phishing failures should your organization with more than 100. Who are those users most
expect in a given year? We reel in answers to targeted by phishing? Good question—we’ll
those questions and more. tackle that later.
Figure 2: Distribution of phishing attempts per user per year.
Each dot represents 1% of users

Exposing Human Risk Page | 7
Impersonation is also a common type of
What kind of phish are swimming around? phishing across all industries (especially
Mimecast’s detections are vast, spanning more Healthcare and Education) and further
than 42,000 organizations around the globe, and corroborates that point. This adds more
as you might imagine, they scoop up all manner evidence to the fact that insiders are vectors of
of phish. These are examined and categorized attacks far more often than they’re the villains
into the phishing subtypes you see listed on behind them.
the left side of Figure 3. We then compare
normalized detection rates (per user per year) Note that we’ve included subtypes for blocked
for each subtype across industries. The shading and phishing URLs in a separate tier of the
is relative to columns in the table to help table. We did that because those detections are
highlight which types of phish are most common explicitly triggered by users clicking on phishing
to each industry. messages, resulting in attempts to connect
to malicious sites. Thus, they represent an
Your eye is likely drawn to the dark crimson outbound, rather than inbound, view of phishing
band for credential harvesting that runs activity. We chose not to add color shading to
unbroken across all sectors. If you needed more further emphasize this difference, but it’s worth
evidence that attackers covet legitimate user noting the relatively high rate of detections for
credentials as a means of attaining and elevating blocked URLs across all sectors.
access into target environments, here it is.
Figure 3: Comparative rates of phishing subtypes detected by sector
PS IT Retail Sci/Tech Education Finance Manufacturing Government Construction Healthcare
Abused Fee Fraud 0.008 0.005 0.008 0.006 0.002 0.009 0.005 0.014 0.009 0.003
Abused Fee Scam 0.057 0.058 0.062 0.061 0.011 0.073 0.038 0.090 0.067 0.024
Abused Legitimate Services 0.000 0.000 0.000 0.000 0.000 0.000 0.000 0.000 0.000 0.000
BEC Whaling 0.003 0.004 0.005 0.004 0.000 0.004 0.004 0.000 0.005 0.001
Credential Harvesting 0.986 1.182 1.074 1.125 0.045 1.491 0.941 0.332 1.683 0.347
Dating 0.001 0.001 0.002 0.001 0.000 0.001 0.001 0.001 0.002 0.001
Exploit 0.004 0.005 0.004 0.004 0.000 0.011 0.004 0.001 0.008 0.002
Fraud 0.099 0.113 0.097 0.077 0.007 0.122 0.087 0.028 0.107 0.042
Impersonation 0.491 0.893 0.563 0.599 0.041 0.712 0.542 0.134 0.720 0.379
Low Reputation 0.015 0.012 0.014 0.011 0.000 0.020 0.012 0.002 0.018 0.006
Malicious File 0.000 0.000 0.000 0.000 0.000 0.000 0.000 0.000 0.000 0.000
Malspam 0.001 0.001 0.000 0.000 0.000 0.001 0.001 0.000 0.000 0.000
Monitored Actor 0.202 0.204 0.197 0.201 0.008 0.274 0.180 0.069 0.272 0.065
Romance Fraud 0.000 0.000 0.000 0.000 0.000 0.000 0.000 0.000 0.001 0.000
Sending MTA Detection 0.000 0.000 0.000 0.000 0.000 0.000 0.000 0.000 0.000 0.000
Suspected Spam 0.050 0.049 0.049 0.048 0.002 0.260 0.040 0.028 0.048 0.015
Suspicious Message Content 0.001 0.003 0.001 0.001 0.000 0.001 0.001 0.002 0.001 0.001
Unsolicited Bulk Mail 0.000 0.000 0.000 0.000 0.000 0.000 0.000 0.000 0.000 0.000
Require user action: Blocked URL 1.669 2.604 1.292 1.066 0.142 2.054 1.431 0.491 1.568 0.700
Phishing URL 0.012 0.009 0.009 0.004 0.001 0.075 0.011 0.005 0.016 0.009

Exposing Human Risk Page | 8
Phishing
click rates
Receiving phishing emails is one thing; falling for Of those users who did take the bait, the typical
them is another thing entirely. According to our likelihood of clicking was 12.5%, though once
analysis, 89% of users who received real-world again, we see a wide disparity among them. We
phishing never clicked on any of them. Bravo! observed users with click rates as low as 0.1%
and others who fell hook, line, and sinker for
every phishing attempt cast their way.
Figure 4: Distribution of click rates among users for phishing attempts
Real-world phishing (clicked)
Amonguserswhohaveclickedonreal-world
phishing,12.5%isatypicalclickrate.
88.9%ofusersneverclickedon
deliveredphishingmessages.
0 0.1% 1% 10% 100%
Click rate on delivered real-world phishing messages

Exposing Human Risk Page | 9
Expected frequency
of successful phish ssful
How many phishing emails will net clicks in your Using that model, we can make some
organization in the next year? Well, that’s tough projections for a 1,000-person organization.
to answer without knowing more about your Just under 50 users (48) will click on at least one
particular organization. But what we can do is phishing message per year. Nine employees will
apply some math (specifically, Empirical Bayes) fall for two or more, and one poor user will be
to our data on historical delivery and click rates hooked more times than that. Figure 5 visualizes
to model the expected frequency of successful this information.
phishing attacks.
Figure 5: Modeled frequency of successful phishing attacks per anum

Exposing Human Risk Page | 10
Can training help kick the click? Organizations should consider augmenting
There is some evidence that employees can be training and intervention for their employees
trained to kick their clicking habit to a certain most prone to click. This can entail more timely
degree, but the evidence also warns that intervention tied back to real-world clicks and
“clickers gonna click.” risky events.
We examined phishing click rates among These results suggest that, while training
users before and after completing training. We definitely won’t “kick the click” entirely out of
observed very different effects depending on your organization, it can, at least, help curb that
the employee’s propensity to click. Those who behavior among your riskiest users. They also
already exhibited low click rates showed no hint that a more targeted, tailored approach to
additional improvements in the months after a training and other interventions will likely meet
training session. But those with a tendency to with greater success than following the same
click averaged a 25% reduction in click rates. script for everyone.
Figure 11: Comparison of average reduction in
phishing click rates after training

Malware
events
Malicious software, or malware, is While attackers increasingly try to
the multi-tool of the cybercriminal “live off the land,” using existing
world. It offers the ability to tools for their illicit activities,
communicate remotely, issue getting employees to download
commands, gain backdoor access, and/or execute malware is still
find and exfiltrate data, destroy a very common tactic. Thus, it
systems, erase evidence, and undoubtedly constitutes risky
much more. behavior that organizations
want to avoid.
Let’s see how they’re doing.

Exposing Human Risk Page | 12
Observed malware
encounters
Good news is often hard to find in cyber threat But the 2% of users who did download or
reports, so let’s start by recognizing that nearly execute malware obviously can’t be ignored.
all (98%) employees made it through our sample The typical rate of occurrence among them was
time period with a spotless record for malware about 1.5 malware events per year. As we saw
events. That speaks to the many anti-malware with phishing, there’s a lot of variation in that
defenses that exist between users in modern rate in Figure 6. About one in seven employees
organizations and the malware-ridden internet were solely responsible for triggering 10 or more
around them. malware events.
Figure 6: Distribution of malware downloads/executions per user per year

Exposing Human Risk Page | 13
What kind of malware is is the Finance sector. Exploits of vulnerable
milling about? software and hardware top the list for that
sector, possibly because financial services firms
Mimecast sensor collections offer some
tend to have more mature controls in place.
additional granularity on the types of malware
Vulnerabilities open holes in those otherwise
employees are encountering as they carry out
strong defenses that can be quickly weaponized
their activities. The top category for most sectors
and exploited by malware.
is malware samples associated with known
threat actors. Those interested in examples of
In general, there’s far more variation among
specific malware used by various threat groups
organizations than industries. While it is true
will find them aplenty in the MITRE ATT&CK site.
that the majority of manufacturing firms
encounter malware at a higher rate than
educational institutions, the overlapping
distributions serve as a reminder that’s not
always the case.
The oddball in the Monitored Actor dominance
Figure 7: Comparative rates of malware subtypes detected by sector

Exposing Human Risk Page | 14
Expected
frequency of
We used the same basic approach described If that seems like a small number of users
for phishing to model the frequency of malware behind a large number of events, you’ve caught
events to derive a normalized estimate. In a onto an important aspect of human risk: it’s not
1,000-person organization, we expect 14 to evenly distributed across all employees. We’ll
download or execute malware. Seven of those pull more on that thread in the next section, but
employees will trigger malware events on a let’s first finish up our trio of risky behaviors with
monthly basis, and four will find their way into browsing violations.
weekly encounters with malicious software.
Figure 8: Modeled frequency of malware downloads/executions

Browser violations
Browsing violations are Second, while what
different in nature from constitutes malware
phishing and malware is largely objective,
events in two important browsing violations are
ways. dependent upon each
organization’s policies.
First, they don’t What one org considers a
generally cause a direct “bad site” may be viewed
impact to security. as completely fine by
But this behavior others and vice versa.
increases the likelihood
that employees will Anything triggered here
encounter malware represents a violation
embedded in shady of that particular firm’s
(or even legit) sites or browsing policy and thus
become ensnared by the represents undesirable
latest online scam. behavior regardless
of the content of the
particular site.

Exposing Human Risk Page | 16
Observed
frequencyof
As seen back in Figure 1, browsing violations are a lot more common than phishing and malware
events. Users who engage in this behavior are still in the minority, however—64% of them never
triggered violations in our time period of observation. Employees who did log browsing violations
averaged under two per year (see Figure 9 for full distribution).
Figure 9: Distribution of browsing policy violations per user per year

Exposing Human Risk Page | 17
Expected
frequencyof
Since there’s no intermediate step like clicking In an organization of 1,000 employees, we
on a phishing link or executing a malware could expect 244 users to violate web browsing
attachment to measure for this behavior, we’ll policies in a given year. Sixteen of those
jump straight from the observed to the expected employees are likely to generate browsing
frequency. We’ve applied the same approach violations on a monthly basis.
from the previous two behaviors to model the
frequency of browsing violations to derive a
normalized estimate.
Figure 10: Modeled frequency of browsing policy violations

When Risk
Becomes Habit
i
b
a
h
t
Reading through the last section,
you may have noticed a common
and important trend: the majority
of employees refrain from risky
behaviors but a subset make them
a habit. Some repeat offenders
do the same thing over and over
again (e.g., often lured by phishing),
while others engage in multiple
undesirable behaviors (get phished,
download malware, etc). Let’s take
a closer look at the various forms
of high-risk users.

Exposing Human Risk Page | 19
Repetitive We chose not to show it here, but browsing
violations exhibit a similar, though not as
risky behavior
pronounced, pattern of dominance by the
few. The upper 5% of promiscuous browsers
generated 62% of all browsing policy
violations. If we look across all three risky
The next two charts demonstrate that a small behaviors (phishing, malware, and browsing),
number of users can be responsible for an 5% of users are behind 75% of all
abnormally large share of risky behavior. detected events.
That’s a point of concern for anyone managing
human risk. On the positive side, this presents
75%
an opportunity to have a huge impact on risk
exposure by changing the behavior of a
few individuals.
Figure 12: Figure 13:
Phishing events among users Malware events among users
• Just 1% of users are behind 44% of • 1% of users are behind 92% of all
all clicked phishing emails. malware events!
• 5% of users are responsible for • 5% of users are responsible for ALL
83.4% of all clicks. malware events. The remaining 95%
• The remaining 95% of users had a clean record.
collectively account for less than 17% • Malware is far more “lopsided” than
of successful phishing attacks. the other event types.

Exposing Human Risk Page | 20
Multiple
risky behaviors
Having established that a few users tend to Among the 48% of employees who engaged in
cause the bulk of risky events, one may wonder some form of risky behavior, most managed
if the same subset of users repeatedly falling to keep it to just one type (Figure 14). The
for phishing schemes are also downloading percentage of users flagged in two behavior
malware and violating browsing policies at high categories drops to 13%. Less than 1%
rates. Let’s take a look. transgressed in three or more risky behaviors.
Figure 14: Percentage of users engaging in multiple risky behaviors
Now, you’re perhaps wondering which types of misbehaviors tend to occur in tandem. At least, that’s
where our minds went next, leading to creation of the “UpSet” diagram on next page.

Exposing Human Risk Page | 21
Figure 15 presents a breakdown of the 48% of all employees in our dataset who engaged in some
form of undesirable behavior (the bar for the 52% who had a clean record is omitted). Readers
may find certain intersections of behaviors more or less interesting for different reasons, so we’ll
highlight something that stood out to us and leave you to glean your own takeaways.
It’s not surprising that the largest bar that includes real phishing is the combination of users who
failed real and simulated phishing (3.39%). What is interesting is that the next largest bar including
real phishing is the set of users who failed real phishing but nothing else (1.05%). In fact, all the
combinations that involve users who failed real phishing but not simulated phishing amounts to
1.38% of users. Granted, that’s not a huge percentage, but it’s not ignorable either. Why are these
employees slipping through the simulations? Could it be that simulated phishing messages are
too tricky?
Figure 15: Overlaps in risky behaviors among users

Are simulated phish too tricky? Per Figure 16, click rates for simulated phishing
This question posed at the end of the previous trials are much higher than for real-world
paragraph wasn’t just rhetorical. We’ll pick it up phishing attacks. So much so, in fact, that their
for a closer look here. Ideally, regular simulated distributions hardly overlap (which statisticians
phishing trials would root out all employees would interpret as indicating these are
prone to taking the bait so they learn not to bite fundamentally different things).
at the real deal. Over time, we’d expect click
rates for simulated and real phishing attempts A possible explanation of what we’re seeing
to be similar if tests mimicked the actual attacks. here is that real phish are easier for employees
But this is not at all what we see in the data. to spot than their simulated cousins. At the
very least, they don’t appear well calibrated. We
can’t help but wonder if that disparity could be
misleading employees about what real phishing
messages look like, enabling attackers to slip in
through the sims.
Figure 16: Comparison of user click rates between real
vs. simulated phishing emails

Exposing Human Risk Page | 23
Risky users:
targeted or tricked?
The last two subsections have focused on According to Figure 17, managers are targeted
behaviors that cause some employees to by phishing attacks far more often than regular
represent higher risk than others. But is human employees or contractors. That probably reflects
risk entirely based on what users do? Or is there a more public persona and higher levels of
also an aspect of who they are that makes one access/influence. That said, managers are the
user’s risk profile different from another? least likely to click on those phishing messages.
Even so, the last column shows they have the
Mimecast’s phishing telemetry provides a useful highest expected rate of successful phishing
lens through which to study this question incidents (per user, per year). It’s important to
because we can separate receiving phishing note, though, that the rate of apparent targeting
emails (targeting) from the act of being tricked is what elevates managers’ risk profile. That
into clicking on them. We’ll start with a role- suggests shielding them from those attacks
based comparison of these measures. could be more effective than mandating
additional training.
Figure 17: Comparison of phishing risk metrics among organizational roles

Exposing Human Risk Page | 24
Figure 18 takes a more detailed look at risky Lab employees serve as a great example of the
roles by comparing different organizational “targeted vs. tricked” distinction. They receive the
departments or functions. Based on the prior fewest phishing emails but are the most likely
chart, it’s not surprising to see executives receive to click on them. Customers exhibit a similar
pattern. This makes them ideal candidates
the most phishing emails. But sales and the
for some well-designed training or phishing
board of directors are right up there with them.
simulations to lower those click rates and reduce
All of these tend to be very public-facing roles,
their overall risk profile.
which lands them on the phishers’ radar. Even
though these roles tend to have low to average
click rates, their probability of being successfully
phished exceeds all others.
Figure 18: Comparison of phishing risk metrics among departments
Lab employees serve as a great example of
the “targeted vs. tricked” distinction. They
receive the fewest phishing emails but are
the most likely to click on them. Customers
exhibit a similar pattern. This makes them
ideal candidates for some well-designed
training or phishing simulations to lower
those click rates and reduce their overall risk
profile.

Exposing Human Risk Page | 25
Last but not least, let’s see how tenure shapes Click rates show the opposite trend; the newest
an employee’s risk profile. The short story here employees are most readily duped. In terms of
is that the longer you’re around, the more you’re successful attacks, two years of tenure appears
phished. That probably has a lot to do with to be a breakpoint where the expected risk
corporate email addresses being added to more doubles. As with managers, this is due
and more cybercriminal contact lists over time. to elevated targeting of more tenured
employees, and yet more training is unlikely
to offset the risk.
Figure 19: Comparison of phishing risk metrics by tenure with
current employer

con
Cybersecurity
is no longer just
about preventing
external breaches
but managing
clu
the risks that
originate from
within. By
understanding
sion and mitigating
human risk,
cybersecurity
leaders can build
stronger defenses
and reduce the
Despite the “cyber” prefix, cybersecurity starts and ends chances of costly
with people. Human behavior remains a significant
security incidents
vulnerability in even the most secure environments.
The data underscores that nearly half of employees in the future.
exhibit risky behaviors that expose their organizations
to phishing, malware, and other cyber threats. This
persistent human risk poses a challenge to cybersecurity
leaders, but it also presents an opportunity.
Cybersecurity leaders must therefore adopt a proactive,
human-centric approach to managing risk. This requires
moving beyond basic awareness training and focusing
on behavioral change through targeted, continuous
education and reinforcement.
As shown in the Mimecast study, repetitive risky
behaviors are often concentrated within a small
percentage of employees. This small group accounts
for the majority of security incidents. Tailored
interventions for these high-risk users are critical.

Cybersecurity
|     | 1   | 2   |
| --- | --- | --- |
leaders should
implement a
data-driven
| approach to  | Leverage Risk-Specific     | Enhance Risk   |
| ------------ | -------------------------- | -------------- |
|              | Training and Intervention  | Visibility     |
identify, engage,
|     | Use advanced behavioral  | Ensure that user-based risk  |
| --- | ------------------------ | ---------------------------- |
analytics to deliver targeted
| and educate these  |                        | analysis accounts for more     |
| ------------------ | ---------------------- | ------------------------------ |
|                    | training to employees  | than just phishing simulation  |
individuals.   exhibiting repeated risky  exercises. Discrepancies in
|     | behaviors, especially those   | phishing simulations can      |
| --- | ----------------------------- | ----------------------------- |
|     | in roles more susceptible     | diminish the effectiveness    |
|     | to phishing attacks, such as  | of these exercises. Security  |
This includes:
|     | executives and sales teams. | teams should consider  |
| --- | --------------------------- | ---------------------- |
including other behavior-
based data when assessing
human risk.
|     | 3                    | 4                       |
| --- | -------------------- | ----------------------- |
|     | Develop Role-Based   | Adopt a Holistic Human  |
Protections
Risk Management
Framework
Since certain roles (e.g.,
|     | executives, sales, board  | Integrate security  |
| --- | ------------------------- | ------------------- |
members) are more heavily
technologies with a human-
|     | targeted, deploy additional  | centric strategy that fosters  |
| --- | ---------------------------- | ------------------------------ |
layers of protection and
continuous engagement and
|     | monitoring for these        | accountability. Mimecast’s  |
| --- | --------------------------- | --------------------------- |
|     | individuals. This includes  | AI-powered, API-enabled     |
reducing their exposure in
Human Risk Management
|     | public-facing situations. | platform is a perfect  |
| --- | ------------------------- | ---------------------- |
example of how technology
can be used to elevate
visibility, offer strategic
insights, and take decisive
action to reduce risk.

Exposing Human Risk Page | 28
About Mimecast About Cyentia Institute
Mimecast is an AI-powered, API-enabled The Cyentia Institute is a research and data
connected Human Risk Management platform, science firm working to advance cybersecurity
purpose-built to protect organizations from knowledge and practice. Cyentia pursues this
the spectrum of cyber threats. Integrating goal through data-driven studies like this one
cutting-edge technology with human-centric and through a growing portfolio of analytic
pathways, our platform enhances visibility and services.
provides strategic insight that enables decisive
action and empowers businesses to protect www.cyentia.com
their collaborative environments, safeguard
their critical data and actively engage
employees in reducing risk and enhancing
productivity. More than 42,000 businesses
worldwide trust Mimecast to help them keep
ahead of the ever-evolving threat landscape.
From insider risk to external threats, with
Mimecast customers get more. More visibility.
More insight. More agility. More security.
www.mimecast.com

<!-- CONVERSION_METADATA: {"source": "https://github.com/jacobdjwilson/awesome-annual-security-reports", "date": "2026-12-19", "model": "unknown"} -->
