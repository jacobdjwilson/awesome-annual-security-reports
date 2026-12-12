# Why Phishing Still Wins: 2026 Cyber Threat Report

**Organization:** Huntress  
**Year:** 2026  

---

## Table of Contents
- [Old Trick, New Engine](#old-trick-new-engine)
- [A Trusted Platform That Wasn't](#a-trusted-platform-that-wasnt)
- [Phishing Kits Now Ship Like Software](#phishing-kits-now-ship-like-software)
- [The Trends Behind This Shift](#the-trends-behind-this-shift)
  - [Reeling in Access](#reeling-in-access)
  - [Top Phishing Lure Themes](#top-phishing-lure-themes)
  - [Who Scammers Pretend to Be](#who-scammers-pretend-to-be)
  - [Classic Lures and Sneaky Workarounds](#classic-lures-and-sneaky-workarounds)
- [How to Stay Ahead of Phishing](#how-to-stay-ahead-of-phishing)
  - [If It Feels Off, It Probably Is](#if-it-feels-off-it-probably-is)
- [About Huntress](#about-huntress)

---

## Old Trick, New Engine

Phishing has been the easiest way for attackers to get into a business for two decades, and it’s still a favorite. The core mechanism holds steady: attackers borrow trust from something familiar, like a brand, a login page, or a coworker, and get someone to click before they think twice.

**Phishing works because we’re human.**

We're all vulnerable. We all make mistakes when we’re tired, busy, anxious, distracted, and stretched thin. And then someone clicks a link they shouldn't. That’s all it takes for cybercriminals to step inside your digital footprint, compromising endpoints and identities, before anyone realizes what happened.

> *Leads to AiTM landing page*

Phishing isn't just a technology problem. It's a people problem, preying on behaviors, urgency, habits, and trust. These small, self-inflicted slips don’t feel like much at the time, but they stack up fast. Attackers don’t need to break in if we’re opening the door.

That's why building awareness and resilience across your workforce is critical. In this report, we break down the top phishing trends from the Huntress 2026 Cyber Threat Report. We also explore how phishing has become more automated and how attackers have found fresh angles, so you can understand what you’re up against and how to strengthen your most important line of defense: your people.

![Figure 1: Example of E-Signature Phish]

---

## A Trusted Platform That Wasn't

Starting in late 2025, a threat actor abused a legitimate Meta feature connecting businesses with external managers to send authentic, un-spoofed phishing emails directly from Meta's infrastructure.

By placing a URL in the partner name field, victims were routed through a Google Sites redirect, a spoofed Meta Agency Partner Program page, and a branded Facebook Messenger chatbot to harvest credentials, multi-factor authentication (MFA) codes, phone numbers, and identity documents.

The year-long operation automatically logged stolen data into a Telegram channel marked "God of Wealth arrives" before Meta implemented detections and shut it down by June 2026.

> ### THE LESSON
> A real, verified platform can carry a message just as harmful as a spoofed one. Train people to question unfamiliar requests, and pair that habit with controls that catch credential and identity theft, even when the delivery method looks completely legitimate.

![Figure 2: A Google site redirects to a phishing page]

---

## Phishing Kits Now Ship Like Software

The phishing kits Huntress tracked through 2026, including EvilTokens, Kali365, and most recently, Knight Office, run like software products now, with dashboards, billing, support, and a menu of lure templates ready to deploy. This new business model allows phishing to run at a volume no single attacker could sustain by hand, and it rides on the same trusted logins and business workflows your team uses every day.

In the case of Knight Office, we followed a trail that led to a DocuSign-style phishing email demanding an urgent signature. Clicking through routed the victim past a Monday.com tracking link and a compromised Joomla website before landing on a fake Microsoft login page, an adversary-in-the-middle (AiTM) setup built to capture a live session token in real time.

That token handed the attacker an already authenticated session, with no password or MFA prompt required. From there, they registered a rogue device in Microsoft Entra ID and bound a Windows Hello for Business credential to the account, a foothold that survives a password reset.

> ### THE LESSON
> “We have MFA” doesn’t help when the attacker waits for MFA to succeed, then steals the session it creates. Watch for anomalous sign-ins after MFA clears, unfamiliar devices, and new authentication methods added to an account, not just failed passwords.

![Figure 3: Knight Office AiTM lure email]

---

## The Trends Behind This Shift

### Reeling in Access

Phishing was a major attack vector used by adversaries to gain initial access to targeted environments in 2025. Despite vendor disruptions to phishing kits like Raccoon0365 and Lighthouse, these tools still offered strong features for scalable credential theft, like MFA bypass tactics, unique subdomains for victims, and anti-analysis scripts.

To break down 2025 phishing trends, we looked at suspicious emails reported to the Huntress Managed Security Awareness Training (SAT) platform to spot unique attack types. While the data doesn’t represent all potential phishing attacks, it highlights the most common lure themes and techniques used by attackers in 2025.

In our breakdown, the top phishing lure themes were e-signatures (14.2%), invoice notifications (7.8%), and voicemail notifications (7.5%). These top themes carry the most weight for several reasons: they’re familiar in work environments, relatively urgent, and, in the case of e-signature, attackers often send the emails from the actual official site, aka Living off Trusted Sites (LoTS).

Of all attachment types we spotted, `.pdf` was by far the most popular, at 57.7% followed by `.html` (10.2%) and `.docx` (5.9%). These attachment file extensions dominate because attackers have moved away from obvious files like `.exe` that email filters easily catch. PDFs, on the other hand, usually look harmless. Instead of putting malware directly in the file, attackers just include a link to a malicious site. The attachment is a stepping stone, not the payload.

They do the same with HTML and SVG files, redirecting users to a malicious page or loading one through an embedded iFrame. Since there’s often no actual malware in the attachment itself, email security tools can flag them as clean and let them slip through.

#### Top File Extensions (%)
| File Extension | Percentage |
| :--- | :--- |
| .pdf | 57.7% |
| .html | 10.2% |
| .docx | 5.9% |
| .svg | 4.2% |
| .htm | 4.0% |
| .doc | 3.3% |
| .rpmsg | 2.0% |
| .ics | 1.9% |
| .xlsx | 1.3% |
| .zip | 1.0% |
| .txt | 0.7% |
| .pptx | 0.7% |
| .mail | 0.6% |
| .mp3 | 0.4% |
| .xhtml | 0.4% |

![Figure 4: Most prevalent phishing attachment file extensions in 2025]

---

### Top Phishing Lure Themes

| Lure Theme | Percentage (%) |
| :--- | :--- |
| E-Signature Request | 14.2% |
| Invoice Notification | 7.8% |
| Voicemail Notification | 7.5% |
| File Share | 6.8% |
| Payment Notification | 2.2% |
| Password Expiration | 2.1% |
| Remittance Advice | 2.0% |
| Account Verification | 1.8% |
| Message Notification | 1.5% |
| Document Review Request | 1.0% |

![Figure 5: Most common phishing lure themes in 2025]

---

### Who Scammers Pretend to Be

Microsoft continued its reign as the top impersonated brand in phishing campaigns, making up 31.6% of all phishing emails we analyzed. Widespread adoption, along with its role as a cornerstone of digital productivity tools, makes it an attractive and believable phishing lure. Attackers used phishing lures that mimicked all things Microsoft, from Teams to Microsoft Office 365, compromising accounts and giving them access to emails, files, internal communications, and more.

DocuSign, Intuit, Google, and PayPal continued to be popular impersonated brands, while RingCentral, a cloud communications company, made its debut among the most popular impersonated brands. Attackers impersonated RingCentral by creating fake voicemail lures, tricking targets to "listen to the voice message" or "view the transcript," driving adversary-in-the-middle (AiTM) attacks.

Callback phishing, a tactic that uses fake invoices and bogus charges to convince victims to call a “support” number, took off in 2025, often impersonating PayPal.

Attackers exploit the built-in trust people have in well-known brands through LoTS attacks. Instead of linking straight to a malicious page like a typical phishing email, these attacks send victims to legitimate platforms, like file-sharing or collaboration sites, where the harmful link is hidden inside a hosted document on a legitimate platform. It works because people naturally let their guard down on familiar, trusted sites, especially once they feel they’ve moved beyond the risks of their inbox.

#### Frequency of Impersonated Brands (%)
| Brand | Percentage |
| :--- | :--- |
| Microsoft | 31.6% |
| Other | 22.9% |
| DocuSign | 17.9% |
| RingCentral | 2.7% |
| Intuit | 2.5% |
| Google | 2.3% |
| Adobe | 1.9% |
| ADP | 1.9% |
| PayPal | 1.9% |
| Dropbox | 1.4% |

![Figure 6: Brands most commonly impersonated in phishing emails in 2025]

---

### Classic Lures and Sneaky Workarounds

It’s no surprise that threat actors are still leaning on the classics. Those annoying shipping notification emails or the text claiming you owe unpaid toll charges. Why mess with a formula that still works?

But today’s scams don’t just rely on familiar stories. They’re layered with stealthy tactics. Think QR codes padded with ASCII characters to slip past security tools, or legitimate URLs twisted through open redirects to quietly funnel victims to malicious sites.

And these lures keep working for one simple reason: they target people, not just systems. Phishing plays on emotion, pushing users to click fast and think later. In 2025, urgency and trust dominated the playbook, showing up in 56.3% of the phishing emails we analyzed.

#### Psychological Hooks Frequency (%)
| Hook | Percentage |
| :--- | :--- |
| Urgency | 30.6% |
| Trust | 25.7% |
| Curiosity | 16.3% |
| Authority | 15.5% |
| Fear | 8.1% |
| Financial Gain | 3.1% |
| Helpful | 0.6% |

![Figure 7: Most common psychological hooks used in phishing emails throughout 2025]

---

## How to Stay Ahead of Phishing

### If It Feels Off, It Probably Is

Phishing isn’t going anywhere, and it will continue to evolve with a core formula that won’t change: exploit trust, manufacture bogus urgency, and tempt someone to click. That’s the reality.

But here’s the silver lining: the same human element that attackers exploit can also be your greatest defense.

Security awareness isn’t about blaming users for mistakes. It’s about building instincts—knowing when to pause when something seems strange, and verification over reaction. When employees feel comfortable questioning a voicemail notification, double-checking a DocuSign request, or reporting a suspicious PayPal invoice without fear, you shift from reactive cleanup to proactive defense.

Resilience doesn’t mean eliminating every click. It means reducing risk, shortening response time, and limiting impact when something slips through. Because the question isn’t whether phishing attempts will hit your inbox. They will at some point. The question is whether your people will recognize the hook—and know what to do next.

- **Hit the pause button** if an email or text pushes you to respond right now. Would a legit business reach out like this? (Probably not.)
- **Trust the feeling that something's off.** Think weird wording, odd formatting, or an unexpected attachment. Instead of clicking the link, go straight to the company’s official website or app yourself.
- **Look closely at the sender’s email address, the URL, or the phone number.** Tiny differences matter.
- **Report potential phishing.** Better safe than sorry, and security teams would rather check a false alarm than clean up an intrusion later.
- **Invest in Managed Security Awareness Training (SAT)** for the entire organization. Cybersecurity is everyone’s responsibility, and people should be equally equipped, no matter what role they play in a business.
- **Don’t be afraid to stop and ask yourself** if the message makes sense.

---

## About Huntress

Huntress is a global cybersecurity company on a mission to make enterprise-grade products accessible to all businesses. Purpose-built from the ground up, the Huntress Agentic Security Platform unleashes end‑to‑end protection in the age of AI. From Endpoint Detection and Response (EDR) and Identity Threat Detection and Response (ITDR) to Security Information and Event Management (SIEM), Security Awareness Training (SAT), and Security Posture Management, the Huntress Agentic Security Platform is targeted protection for endpoints, identities, data, and employees, delivering trusted outcomes and valuable peace of mind.

Its 24/7 AI-centric Security Operations Center (SOC) is powered by a team of world-renowned engineers, researchers, and security analysts dedicated to stopping cyber threats before they cause harm. Huntress is often the first to respond to major hacks and incidents, with its expert security team sharing real-time tradecraft analysis and actionable advisories with the community.

Currently safeguarding more than 5 million endpoints and 15 million identities, Huntress empowers internal security and IT teams and Managed Service Providers (MSPs) worldwide to protect their businesses with enterprise-grade, accessible security products.

As long as hackers keep hacking, Huntress keeps hunting. Join the hunt at [www.huntress.com](https://www.huntress.com) and follow us on X, Instagram, Facebook, and LinkedIn. [See it in action →](https://www.huntress.com)

> ### CLOSING THE GAP
> Phishing will keep finding new platforms to abuse and new gaps to exploit. The layers that catch it make all the difference between how fast attackers move and how fast you can see them, whichever inbox it starts in.

<!-- CONVERSION_METADATA: {"source": "https://github.com/jacobdjwilson/awesome-annual-security-reports", "date": "2026-12-11", "model": "gemini-3.8-flash"} -->
