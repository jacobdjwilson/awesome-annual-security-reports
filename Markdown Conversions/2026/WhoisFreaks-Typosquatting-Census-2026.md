# THE WHOISFREAKS LOOKALIKE DOMAIN CENSUS 2026

## Typosquatting and the Top 1,000 Brands: A 2026 Census

Six million lookalike domains around the world's top 1,000 brands: what they are, who runs them, and why the same data can give answers twelve times apart.

By Sameer Asad and Qasim Ali, WhoisFreaks Team  
Published October 21, 2026 · Last updated December 16, 2026  
Data collected 10 September to 12 October 2026  
Web version and dataset: [https://whoisfreaks.com/resources/case-study/typosquatting-and-the-top-1-000-brands-a-2026-census](https://whoisfreaks.com/resources/case-study/typosquatting-and-the-top-1-000-brands-a-2026-census)

## Table of Contents
- [Key findings](#key-findings)
- [Part I: Background](#part-i-background)
  - [1.1 What typosquatting actually is](#11-what-typosquatting-actually-is)
  - [1.2 The eight ways a lookalike gets built](#12-the-eight-ways-a-lookalike-gets-built)
  - [1.3 Why anyone does this: the economics](#13-why-anyone-does-this-the-economics)
  - [1.4 The five kinds of harm, which are routinely conflated](#14-the-five-kinds-of-harm-which-are-routinely-conflated)
  - [1.5 How brands defend, and why they lose on arithmetic](#15-how-brands-defend-and-why-they-lose-on-arithmetic)
  - [1.6 Why measuring this is hard](#16-why-measuring-this-is-hard)
- [Part II: What prior research established](#part-ii-what-prior-research-established)
- [Part III: How the census was built](#part-iii-how-the-census-was-built)
  - [3.1 Targets, and why the brand unit is the label](#31-targets-and-why-the-brand-unit-is-the-label)
  - [3.2 Generating candidates](#32-generating-candidates)
  - [3.3 Measuring the corpus](#33-measuring-the-corpus)
  - [3.4 Finding operators](#34-finding-operators)
  - [3.5 Separating defence from attack](#35-separating-defence-from-attack)
  - [3.6 Corroborating with threat data](#36-corroborating-with-threat-data)
- [Part IV: Results](#part-iv-results)
  - [4.1 What the corpus is made of](#41-what-the-corpus-is-made-of)
  - [4.2 The funnel](#42-the-funnel)
  - [4.3 Activity by technique](#43-activity-by-technique)
  - [4.4 What the crawl actually found](#44-what-the-crawl-actually-found)
  - [4.5 Which brands carry the most lookalikes](#45-which-brands-carry-the-most-lookalikes)
  - [4.6 Where lookalikes are registered](#46-where-lookalikes-are-registered)
  - [4.7 Registration velocity](#47-registration-velocity)
  - [4.8 Threat prevalence, and the twelve-fold gap](#48-threat-prevalence-and-the-twelve-fold-gap)
  - [4.9 Where the threat actually concentrates](#49-where-the-threat-actually-concentrates)
  - [4.10 Ownership separates hostility by a factor of 27](#410-ownership-separates-hostility-by-a-factor-of-27)

---

Every well-known brand is surrounded by a halo of names that are not quite its own. Some are honest mistakes waiting to be made, like gogole.com. Some look like services the brand might plausibly run, like paypal-verify[.]com. Some are the brand's own lawyers, quietly buying the neighbourhood. Most are nothing at all: registered, parked, and left to expire.

The whole halo has rarely been measured, because the parts that don't respond are usually discarded. Large studies of typosquatting around popular brands mostly generate candidate names, resolve them, and set aside everything that doesn't answer. That is a reasonable thing to do when you are guessing at names, but it means the published picture covers the resolving part of the phenomenon, which in our data is about two fifths of it.

We started from registration records instead of guesses, so we could keep all of it. Every lookalike of the Tranco top 1,000 that our discovery sweep found in registration records, past or present: 5,995,643 domains. Then we measured all of them: DNS, WHOIS, subdomains, hosting, live HTTP content, and three threat-intelligence feeds.

| Measure | Value |
| --- | --- |
| Lookalike domains ever registered | 5,995,643 |
| Still registered today | 2,452,366 (40.9%) |
| Resolving in DNS | 2,368,557 (39.5%) |
| Has an IP address (crawled) | 1,927,502 (32.1%) |
| Serving actual web content | 636,307 (10.6%) |
| Directly observed in a threat feed | 12,599 (0.210%) |
| Lookalikes per brand, on average | 6,468 |

_Source: WhoisFreaks Lookalike Domain Census 2026. All counts come from the WhoisFreaks WHOIS, DNS, subdomain, IP reputation and threat-feed data, collected 10 September to 12 October 2026._

Nine out of ten lookalikes ever registered serve no web page at all, and even among the 2.45 million still registered, roughly three in four serve nothing. About one in five hundred has ever been caught doing something a threat feed recorded. And that last number is twelve times smaller than what the identical data yields if the feeds' inferred entries are counted as sightings: a gap created entirely by a definition, which is the single most important thing in this report.

How many lookalike domains surround the top 1,000 brands? The WhoisFreaks Lookalike Domain Census 2026 counted 5,995,643 lookalike domains registered at some point around the Tranco top 1,000, an average of 6,468 per brand. Of these, 2,452,366 are still registered, 636,307 serve real web content and 12,599 (0.21%) were directly observed in a threat feed.

## Key findings

- **Combosquatting, not typos.** In the WhoisFreaks Lookalike Domain Census 2026, 89.4% of the 5,995,643 lookalikes of the top 1,000 brands add a word or token to a correctly spelled brand; classical edit-distance typos are 9.0% (§4.1). Excluding the 72 common-word brand labels, the share is still 84.7%.
- **Most of the halo is dark.** Only 10.6% of lookalikes of the top 1,000 brands serve real web content, so counting every name that resolves overstates the live problem 3.7 times (§4.2).
- **One definition, 12.6 times.** 0.210% of top-1,000 lookalikes are directly observed in WhoisFreaks threat feeds; counting the feeds' inferred entries as sightings turns that into 2.65% (§4.8).
- **Risk concentrates where you can see it early.** Lookalikes under .com.cn and .hl.cn are feed-listed at 25 and 22 times the census base rate (about 21 times each with the largest single operation removed), and feed-listed rates differ about 140-fold between registrars (§4.6).
- **The crawl is biased toward the benign.** Lookalike pages that cannot be fetched are about three times more likely to appear in a threat feed than the average crawled lookalike (Part VII).

## Part I: Background

### 1.1 What typosquatting actually is

Typosquatting is the registration of a domain name that resembles someone else's closely enough to collect their traffic, their credentials, or their mail.

The name comes from the original form: a transposed letter, a doubled consonant, a key struck next to the intended one. gogole.com, amazonn.com, yotube.com. That form still exists: in its purest version (one edit, the brand's own suffix) it is 69,775 domains, 1.2% of our corpus, and counting every edit-distance variant it is 9.0%.

The phenomenon long ago stopped being about typing. The dominant form today adds a word rather than corrupting one: brand-login.com, shop-brand.net, brand-support.org. These are not mistakes anybody makes. They are names that look like something the brand would plausibly own, and they work on recognition rather than on error. In our corpus they are 5.36 million of 6.0 million domains (89%).

This matters for defence. A brand that buys its obvious typos has covered about 1% of the lookalike names around it.

### 1.2 The eight ways a lookalike gets built

Squatspotting, the most recent large measurement study (IFIP Networking 2025), defines eight generation techniques. We adapt its taxonomy: we drop pure TLD-squatting (excluded below) and add homoglyphs, which gives the eight forms in the table. Five are base forms; the rest are hybrids that pair a name change with a change of suffix. Squatspotting was the first study to measure edit distance 2 and the hybrid forms, and the hybrids turn out to carry most of the volume.

| Technique | What changes | Example |
| --- | --- | --- |
| ED1 | one character inserted, deleted, swapped or substituted | googlle.com, amazom.com |
| ED2 | two such edits | digitalcoran.com (from digitalocean) |
| Combosquatting | a word or token welded on, brand spelled correctly | 0-24booking.com, paypal-verify[.]com |
| Sound-squatting | a homophone substituted | utube.com, cloudflair.com |
| Homoglyph | a visually identical character from another script | Cyrillic а in pаypal.com |
| ED1 + TLD | one edit and a different suffix | googlle.ru |
| Combo + TLD | added word and a different suffix | binance-cekilisi[.]top |
| Sound + TLD | homophone and a different suffix | utube.net |

Two notes on scope. Pure TLD-squatting is excluded: google.ru is the same brand on a different suffix, not a lookalike of it. And a name that is exactly a different well-known brand is excluded too: googleapis.com surfaces when you sweep google, and it is a real Google service, not a squat.

#### The correction we had to make to that taxonomy

Conventional practice assigns each domain one technique by a fixed priority order. Under that ordering, 291,463 domains in our corpus land in the edit-distance-2 family. Under an assignment by how the name was actually built, 65,756 do.

77.4% of what priority ordering files as "edit distance 2" is a correctly spelled brand with two characters attached. A name built as my plus booking is two insertions away from booking.com, so a priority rule counts it as a double typo. It is booking with a prefix, and it belongs with the combosquats in how it was made and in how it behaves.

Edit distance 1 barely moves under reattribution (69,795 domains by priority, 69,775 by construction). That is the control that makes the correction believable: one inserted character really is a typo. Everything in this report uses construction, not priority.

### 1.3 Why anyone does this: the economics

The business is simple and it only works at volume.

A domain costs a few dollars a year, less in the aggressive new suffixes. The traffic that arrives at a lookalike arrives for free: someone mistypes, someone clicks a link in an email, someone remembers the brand and guesses the rest. What that visitor is worth is tiny, and it is monetised in four main ways:

- **Pay-per-click parking.** The visitor lands on a page of advertising links and some fraction click. The per-name revenue is small; the operator holds thousands of names.
- **The aftermarket.** The name itself is inventory. Afternic, Sedo, HugeDomains and the rest are resale channels (Dan.com, once another, was folded into Afternic after GoDaddy announced its retirement in 2024), and a lookalike with real type-in traffic has a demonstrable value to exactly one buyer: the brand.
- **Affiliate and referral hijacking.** The visitor is redirected into the brand's own funnel through an affiliate link, and the operator is paid a commission on a sale the brand would have made anyway.
- **Advertising arbitrage.** Traffic is laundered through the lookalike and sold on, which is where typosquatting touches ad fraud.

None of these require deceiving anyone about who they are dealing with. All of them are more profitable the more names you hold, which is why the shape of this corpus is what it is: 5.36 million combosquat names, 90% of which serve nothing at all. That is inventory: held cheaply, monetised thinly, and allowed to lapse when it doesn't pay.

The malicious tail sits on top of that economy and borrows its infrastructure. It is small. It is also the part that costs someone their bank balance.

### 1.4 The five kinds of harm, which are routinely conflated

A single "percent malicious" figure collapses five different things.

1. **Credential and payment theft.** A lookalike renders a convincing login or checkout and keeps what is typed. This is what everyone pictures. It is also the rarest outcome and the shortest-lived, because it attracts takedown.
2. **Malware delivery.** The name is a distribution point rather than a deception. What matters is the click, not the resemblance.
3. **Email interception.** The most underrated case. A lookalike with a mail exchanger configured needs no web page whatsoever; it needs one person to mistype a recipient address in an invoice thread. In this corpus 955,840 domains carry live MX records (none of them a null MX, which declares that a domain accepts no mail), but DNS history shows 2,022,151 that have had one at some point: current DNS sees fewer than half of the lookalikes that have ever been set up to receive mail. Mail capability is routinely provisioned and later withdrawn, and a snapshot of current DNS cannot see it.
4. **Monetisation without deception.** Parking, advertising, resale (§1.3). By volume this is most of what typosquatting is.
5. **Brand dilution and defensive cost.** The brand buys its own lookalikes to keep them out of circulation. This is a large, real, measurable population, and it behaves completely differently from everything else (§4.10).

### 1.5 How brands defend, and why they lose on arithmetic

Three mechanisms exist, and all three are retail responses to a wholesale problem.

- **Defensive registration.** Buy the name before anybody else does. Corporate registrars (MarkMonitor, CSC, Ascio, Safenames) exist to do this at scale, and their portfolios are visible in our data: MarkMonitor's nameservers sit in front of 30,052 corpus domains of which 99.6% serve nothing, which is exactly what a defensive registration should look like.
- **The UDRP**, adopted by ICANN on 26 August 1999, lets a trademark holder recover a domain through an administrative proceeding rather than litigation.
- **The ACPA**, signed into United States law on 29 November 1999 as part of Public Law 106-113, created a cause of action against registering a name in bad faith. Both work. Both are per-domain.

And that is the problem. 5,995,643 lookalikes exist across 927 attributed brands, an average of 6,468 per brand. The two corporate brand-protection registrars most visible in our data, MarkMonitor and CSC, hold 106,778 of them between them (1.8% of the corpus), and our clustering ties 10,804 domains to specific brand owners. Brands are defending a small fraction of their own lookalike surface, and no plausible budget changes that. The question is not how to register your way out; it is how to tell the 0.2% that matters from the 99.8% that does not.

### 1.6 Why measuring this is hard

Three choices, each invisible in a headline number, each worth a factor of several.

- **Which denominator.** Our corpus supports five (ever registered, registered now, resolving, crawled, serving content; the funnel is in §4.2), and they are not interchangeable. A parked name that resolves counts as a live typosquat in any study that stops at resolving, and 3.7× more names resolve than serve anything at all.
- **Observation versus inference.** Threat feeds contain two kinds of entry: domains that were seen doing something, and domains reached from those by pivoting on a shared mail server, registrant or hosting fingerprint. The second kind outnumbers the first by more than eleven to one in our match (146,225 domains against 12,599). Treating them as the same thing multiplies the headline by twelve (§4.8).
- **Whether you can see the page at all.** This one cuts against the measurement rather than for it, and it is the subject of Part VII.

## Part II: What prior research established

Typosquatting has a solid measurement literature and the shape of the problem has been understood for over a decade.

Szurdi et al. (USENIX Security 2014) showed that typosquatting is not a top-brand phenomenon: only 6.8% of the typo domains they found in .com targeted the 10,000 most popular .com sites. Any study restricted to the most popular names (ours included) sees a biased slice.

Agten, Joosen, Piessens and Nikiforakis (NDSS 2015) tracked typosquatting around the 500 most popular sites for seven months. 95% of those sites were targeted by typosquatters, yet 344 of the 500 had no defensive registrations at all. Our §1.5 arithmetic is the same finding at a different scale.

Kintis et al. (ACM CCS 2017) made the observation that has aged best. Combosquatting domains were 100 times more prevalent than typosquatting domains in their data, and long-lived: almost 60% of abusive combosquatting domains stayed active for more than 1,000 days. A combosquat name does not look like a mistake; it looks like a service. Our corpus is 89% combosquat by volume.

Zirngibl et al. (TMA 2022) measured domain parking at scale, identifying 60 million parked domains, 23% of the names they scanned. In a September 2023 follow-up scan they found 58.5 million of 334 million domains (17.5%) parked, and noted that parking infrastructure moves: GoDaddy's CashParking had shifted its hosting from Google to Amazon since the original paper.

Squatspotting (Wung, Kranig, Pauley, Barford, Crovella and Sommers, IFIP Networking 2025) built the broadest taxonomy to date (the basis for §1.2) and an automated intent pipeline over 2,305,556 resolving lookalikes of 721 Tranco top-1,000 domains, collected in September and October 2024. Their headline: typosquatting is largely a gray-hat, profit-driven business led by parking, with outright malicious names at 0.24%: 0.16% flagged by Google Safe Browsing directly and the rest inferred through their DNS graph. We take their taxonomy as our starting point and report against their results throughout.

**What was missing.** Most of these studies start from names that resolve. Squatspotting excludes non-resolving names by design, and Agten et al. and Kintis et al. work from DNS resolution data. Szurdi et al. started from the .com zone file, which keeps delegated names but covers a single suffix. The consequence is that the literature mainly describes the resolving part of typosquatting, and nobody has published the full funnel from registered through resolving to actually serving something. That funnel turns out to be where most of the disagreement between published figures comes from.

## Part III: How the census was built

### 3.1 Targets, and why the brand unit is the label

Tranco top 1 million (Le Pochat et al., NDSS 2019), list generated 2026-09-08, pinned by SHA-256. Walking from rank 1, we kept the first 1,000 domains whose label is at least four characters, reaching rank 1,099.

Those 1,000 targets collapse to 937 unique labels, of which 927 have at least one attributed lookalike in the corpus; those 927 are the denominator for every per-brand figure.

`amazon` appears 14 times across suffixes and country domains, `google` seven. Because discovery is TLD-agnostic, treating each target domain as its own brand would duplicate work and silently weight every per-brand aggregate toward companies that happen to hold many suffixes. The brand unit is the label.

Each label is also classified as a distinctive mark or a generic word, not by word frequency, since `apple` and `nature` are equally common English words, but by trademark distinctiveness. Coined names, proper nouns, acronyms, and arbitrary marks: an ordinary word applied to an unrelated business, which is precisely what makes `apple`, `target` and `amazon` squattable. The classification drops nothing; it decides how each label is swept.

### 3.2 Generating candidates

All eight techniques. Sound-squat candidates are derived from the CMU Pronouncing Dictionary rather than scraped: every entry grouped by phoneme sequence with stress stripped, any group of two or more forming a homophone set, filtered on the wordfreq Zipf scale against a top-80,000 vocabulary. This gives 3,344 homophone pairs and 222 variant labels across 136 brands.

It recovers youtube → utube / ewetube / yewtube, cloudflare → cloudflair, salesforce → sailsforce; as the control, it produces exactly zero variants for google, amazon, netflix and microsoft, whose component sounds have no homophones. Pinned to a package version, the list regenerates identically in six months.

The discovery sweep ran 10 to 25 September 2026 against the WhoisFreaks Domain Typosquats API: 1,159 search terms, 64,569 API requests, 6,395,573 raw results, and 5,995,643 unique domains after deduplication and the two exclusions in §1.2.

### 3.3 Measuring the corpus

| Stage | Source | Result |
| --- | --- | --- |
| DNS, live | Bulk DNS | 2,227,287 domains with records, 141,270 more that exist without any; 15.1M records |
| DNS, historical | DNS database | 43.7M records, 9.25M configuration snapshots |
| WHOIS, live | Bulk WHOIS API | 2,452,366 registered |
| WHOIS, historical | WHOIS History API | ~31.5M records, 5.3 snapshots per domain |
| Subdomains | Subdomains database | 75.4% hit rate, 4.1 subdomains per hit |
| Hosting | IP Security API | 541,333 unique addresses enriched |
| Content | HTTP crawl | 1,927,502 domains with an IP address, fetched once |
| Threat feeds | WhoisFreaks malware, phishing and spam (full dumps) | full-corpus match |

Three terms used throughout:
- **Registered** means live WHOIS returned a registration (2,452,366 domains).
- **Resolving** means the name exists in live DNS (2,368,557): 2,227,287 returned at least one record, and 141,270 exist but answered with none of the record types we queried.
- **Crawled** means the domain had an IPv4 or IPv6 address and was fetched (1,927,502); this is the population for every page-level and hosting statistic in this report.

Two method decisions materially affect the results:

Historical DNS is grouped into configuration snapshots, not per-record rollups. A per-type rollup answers "how many A records has this domain ever had"; it cannot answer "what did this domain look like in March", which is the question. Each snapshot carries a fingerprint computed with the same recipe as the live pass, so history and present join to each other and across domains.

The crawl is deliberately conservative. One request per domain, no inner pages, no retries on 4xx or 5xx, an identifiable User-Agent carrying a contact URL. 4.9% of crawled domains (94,358) answered the identified crawler with a block or challenge page; that is recorded as its own class and never counted as content. Part VII shows why this decision turned out to matter more than we expected.

### 3.4 Finding operators

A single domain tells you almost nothing. `0-24booking.com` could be a scammer, a travel agency, a domain investor or Booking.com's own counsel, and the name does not say. But nobody registers one domain; they register fifty, and they leave the same traces on all fifty.

We build four independent families of evidence: shared hosting (IP addresses), shared DNS configuration (live and historical fingerprints), shared registrant identity (WHOIS), and shared page content (similarity hashes from the crawl). Each family is clustered separately, and two domains are grouped only when two families of different kinds place them together at the same time.

That simultaneity requirement is the whole design. Pooling every edge type into one graph and taking the transitive closure lets A share an address with B, B share a registrant with C, and C share a fingerprint with D: every link legitimate, A and D connected by nothing. In a graph this dense that is not an edge case; it is the default outcome.

![Why clusters need two kinds of evidence at once. Pooling every link chains unrelated domains together; requiring two independent families at every step does not.]

Requiring two independent agreements at every step costs coverage and buys precision.

Two further rules. Evidence that is too common is discarded: an IP address carrying 50,000 domains is an apartment block, not a landlord, so any single key covering more than a set number of domains is dropped: 25 for an address, 25 for a DNS fingerprint, 50 for a registrant identity. And the content family counts only real pages, because two domains serving the same parking template have declared they share a host, not an owner.

Finally, a shape check: for every cluster we measure the longest chain of hops between any two members. A real operator is a hub with satellites, one or two hops across. A false chain is a long line. 99.3% of our clusters measure two hops or less.

The result is 18,489 clusters of three or more domains, covering 102,001 domains (1.7% of the corpus, or 2.1% of the 4,877,923 domains eligible for clustering). That is low by design. The method is built for precision, not coverage: it misses operators, and it is trustworthy about the ones it finds.

### 3.5 Separating defence from attack

For each cluster we ask whether the brand owner holds these names. Five signals, any one sufficient: registrant organisation matches the brand, registrant email at the brand's own domain, a corporate brand-protection registrar, a brand-protection page served by the domain, or a majority of members redirecting to the brand itself.

Two cautions are built into the classification:

"Many brands" is the null hypothesis, not a finding. Every domain here is a lookalike of exactly one brand by construction, so a cluster spanning many brands is what any pile of these domains looks like. Concentration is the surprising case. If every brand were equally likely, three unrelated domains converging on one of 927 brands would be roughly a one-in-a-million event. The real odds are higher for the largest brands (Booking alone is 3% of the corpus), so concentration on a very large brand is weaker evidence than concentration on a small one. Cross-brand spread tracks cluster size and nothing else.

Absence of ownership evidence is not evidence of attack. 87.6% of the corpus has no usable registrant identity, redacted or absent. The correct word for a cluster with no ownership signal is unattributed.

Brand attribution itself needs care, because brand labels include ordinary words in many languages. `badkamerspiegelopmaat.nl` (Dutch, "bathroom mirror made to measure") contains `spiegel`; `0sanfrancisco.com` contains `cisco`; `1-frankfurter-badminton-club.de` contains `forter`. These are structurally identical to real combosquats and no test over the string separates them. Affix reuse across brands helps separate them: a real combosquat affix such as `www`, `my`, `shop` or `online` appears with hundreds of different brands, while a word-fragment collision appears with exactly one, because it is half of one word in one language. It cannot be used as a filter, though. The single-brand group mixes word collisions with names built for one brand alone, and it carries the highest feed-listed rate in the corpus: 1.25× the base rate, against 0.77× to 0.91× for affixes shared by two or more brands.

### 3.6 Corroborating with threat data

We matched all 5,995,643 domains against complete local copies of the WhoisFreaks malware, phishing and spam threat feeds, downloaded on 12 October 2026. The threat feeds used are WhoisFreaks products; inferred entries are flagged in the feed itself. Matching the full dumps locally rather than looking names up one at a time gives total coverage, makes the result independent of any per-request behaviour, and means a re-run when the feeds update costs minutes.

**How a domain gets a threat label.** The feeds aggregate threat lists published by many sources over several years, and each entry carries the date of the list it came from. A domain counts as directly observed when it appears under its own name in at least one of those lists. Labels come from list membership alone: a domain is marked malware, phishing or spam because a list named it, never because of its registrar, suffix or naming pattern. That matters for this report, because §4.6 and §4.9 rank registrars, suffixes and techniques by feed-listed rate, and none of those attributes plays any part in deciding which domains are listed. Inferred entries, reached by pivoting from a listed domain on shared infrastructure or registrant data, are the one place such attributes enter, and they are reported separately (§4.8) and never counted as observed. A feed's first-seen date is the date WhoisFreaks first recorded the domain in its database, not the date of the activity that got it listed.

Feed entries are reduced to a hostname and each parent tested against the corpus, with the corpus as the authority, so no public-suffix list is needed and no false parent can match. `www.example.com` counts as a hit on `example.com`; anything deeper is recorded separately. Observation and inference are kept strictly apart, for reasons §4.8 makes obvious.

## Part IV: Results

### 4.1 What the corpus is made of

Technique by construction, over all 5,995,643 domains:

| Technique | Domains | Share |
| --- | --- | --- |
| Combo + TLD | 2,801,763 | 46.73% |
| Combo | 2,559,415 | 42.69% |
| ED1 + TLD | 406,885 | 6.79% |
| Sound + TLD | 77,297 | 1.29% |
| ED1 | 69,775 | 1.16% |
| ED2 + TLD | 49,588 | 0.83% |
| ED2 | 16,168 | 0.27% |
| Sound | 13,004 | 0.22% |
| Combo + ED + TLD | 750 | 0.01% |
| Homoglyph | 683 | 0.01% |
| Homoglyph + TLD | 233 | <0.01% |
| Combo + ED | 45 | <0.01% |
| Other | 37 | <0.01% |

Combosquatting in its two forms is 89.4% of everything. Classical edit-distance typosquatting, the thing the word describes, is 9.0% (every ED1 and ED2 form, with and without a change of suffix). Homoglyph attacks, which attract disproportionate attention, are 916 domains in six million, and that is a floor since our confusables map covers only the Cyrillic and Greek core.

Under the conventional priority ordering the ED2 family would read 291,463 instead of 65,756; §1.2 explains why we do not use it.

![Left: how lookalikes are built, by construction. Right: the edit-distance-2 family under priority ordering, and how much of it is combosquatting with a longer affix.]

### 4.2 The funnel

![The lookalike funnel. Each bar is a share of the 5,995,643 domains ever registered; the last bar is too small to draw at this scale.]

The headline numbers at the top of this report, drawn to scale. The stages are not strictly nested, and saying so matters: 109,694 domains exist in DNS without a live WHOIS registration record, and 193,503 of the 2,452,366 registered domains are not in DNS at all. Most of the first group is a WHOIS gap rather than a contradiction. Only 5,580 of them returned "not found". The rest are 77,704 names on suffixes or platforms whose WHOIS cannot be queried, including the free hosting subdomains under `.pages.dev` and `.workers.dev`, 26,407 lookups that failed, and 3 with no usable status.

This funnel reconciles most published disagreements. Pick resolving and typosquatting looks like a 2.4-million-domain problem. Pick serving content and it is a 636,000-domain problem. Both are true.

### 4.3 Activity by technique

| Technique | In corpus | Registered | Resolving | Serving content |
| --- | --- | --- | --- | --- |
| Combo + TLD | 2,801,763 | 42.0% | 41.0% | 11.5% |
| Combo | 2,559,415 | 35.9% | 34.0% | 8.7% |
| ED1 + TLD | 406,885 | 56.5% | 55.3% | 15.4% |
| Sound + TLD | 77,297 | 59.2% | 58.1% | 16.8% |
| ED1 | 69,775 | 52.2% | 50.5% | 8.2% |
| ED2 + TLD | 49,588 | 54.8% | 53.4% | 15.2% |
| ED2 | 16,168 | 50.9% | 49.1% | 12.2% |
| Sound | 13,004 | 55.4% | 53.6% | 13.0% |
| Homoglyph | 683 | 18.0% | 17.0% | 1.6% |

Combosquatting dominates by volume and sits at the bottom of the activity table, consistent with the inventory economics of §1.3. The hybrid TLD forms are the most active. That is consistent with Squatspotting, where hybrid forms made up over 75% of resolving lookalikes, though their figure is a share of volume and ours is a per-technique rate, so the two studies agree on direction rather than replicating each other.

Homoglyph domains are the clearest outlier: 18.0% are still registered, against 35.9% to 59.2% for every other technique in the table, and 1.6% serve anything.

### 4.4 What the crawl actually found

Across the 1,927,502 crawled domains, with how often each page class turns up in a threat feed. Lift here compares each class with the crawled population's own feed-listed rate (4,459 of 1,927,502, or 0.231%), so 1.00× means "as likely as any crawled domain":

| Page class | Domains | Share | Feed-listed | Rate | Lift |
| --- | --- | --- | --- | --- | --- |
| content | 636,307 | 33.01% | 903 | 0.1419% | 0.61× |
| empty (under 20 characters of text) | 343,154 | 17.80% | 296 | 0.0863% | 0.37× |
| **fetch_failed** | 181,588 | 9.42% | 1,559 | 0.8585% | 3.71× |
| **http_error** | 176,533 | 9.16% | 459 | 0.2600% | 1.12× |
| parking | 164,931 | 8.56% | 238 | 0.1443% | 0.62× |
| redirect offsite | 162,071 | 8.41% | 89 | 0.0549% | 0.24× |
| **blocked** | 94,358 | 4.90% | 671 | 0.7111% | 3.07× |
| not_configured | 67,158 | 3.48% | 37 | 0.0551% | 0.24× |
| redirect to brand | 28,344 | 1.47% | 20 | 0.0706% | 0.31× |
| default server page | 23,033 | 1.19% | 59 | 0.2562% | 1.11× |
| for sale | 16,624 | 0.86% | 12 | 0.0722% | 0.31× |
| **soft_404** | 10,491 | 0.54% | 78 | 0.7435% | 3.21× |
| brand protection | 10,210 | 0.53% | 5 | 0.0490% | 0.21× |
| login page | 9,937 | 0.52% | 17 | 0.1711% | 0.74× |
| suspended | 2,660 | 0.14% | 6 | 0.2256% | 0.98× |
| phishing warning | 103 | 0.01% | 10 | 9.7087% | 41.97× |

Two classes deserve comment. Empty responses are 17.8% of fetched pages: an HTTP 200 with almost no text. Two unrelated domains in our sample both answered in exactly 10,311 bytes, which points to one template deployed twice. Text-similarity methods cannot see that, because there is no text to compare. That is why the clustering also carries a hash of the raw markup.

And a 200 is not always a page. `taobao101.cn` returns HTTP 200 with the title "404 Not Found": the host is up, the virtual host is not. That gets its own class rather than counting as content.

The three bold classes that mean we could not see the page are the ones enriched in malicious domains. Part VII is about why that matters more than anything else in this table.

The last row is the rarest class and the sharpest: 103 domains whose page is the host's own warning (a browser interstitial, a registrar suspension notice, a hosting provider's abuse page). One in ten is feed-listed, 42× the crawled rate. Counted as a flag rather than as the page's final class, the same warning appears on 8,820 domains, 579 of them feed-listed (28×), which makes it the most useful single triage signal the crawl produced.

### 4.5 Which brands carry the most lookalikes

With 5,995,643 lookalikes across 927 attributed brands, the average brand carries 6,468, but the distribution is skewed, and not in the direction most people expect. Lift in this table and in §4.6 compares each group with the corpus-wide observed rate (0.210%).

| Brand | Lookalikes | Still registered | Serving content | Feed-listed | Lift |
| --- | --- | --- | --- | --- | --- |
| booking | 178,813 | 41.4% | 12.6% | 1,208 | 3.21× |
| windows | 166,655 | 43.6% | 13.7% | 229 | 0.65× |
| google | 154,955 | 31.7% | 4.4% | 512 | 1.57× |
| genius | 139,350 | 46.0% | 11.8% | 60 | 0.20× |
| target | 136,463 | 52.3% | 9.1% | 42 | 0.15× |
| canva | 122,718 | 48.3% | 14.1% | 154 | 0.60× |
| chess | 110,122 | 47.4% | 16.9% | 53 | 0.23× |
| cisco | 104,212 | 38.2% | 11.6% | 48 | 0.22× |
| tesla | 96,519 | 41.8% | 11.3% | 69 | 0.34× |
| inmobi | 95,057 | 41.1% | 22.0% | 35 | 0.18× |
| whatsapp | 90,377 | 65.3% | 1.6% | 3,441 | 18.12× |
| brave | 85,228 | 49.7% | 12.8% | 76 | 0.42× |
| android | 84,308 | 23.0% | 6.7% | 56 | 0.32× |
| icloud | 82,797 | 31.1% | 5.5% | 457 | 2.63× |
| marca | 82,095 | 44.3% | 18.6% | 29 | 0.17× |
| tbank | 81,066 | 41.0% | 6.5% | 78 | 0.46× |
| agora | 80,854 | 43.9% | 14.8% | 45 | 0.26× |
| facebook | 72,653 | 19.2% | 1.1% | 85 | 0.56× |
| youtube | 68,764 | 26.2% | 7.7% | 46 | 0.32× |
| tiktok | 67,687 | 32.8% | 4.8% | 138 | 0.97× |
| gmail | 66,782 | 33.3% | 6.9% | 98 | 0.70× |
| blogger | 59,651 | 24.6% | 7.4% | 12 | 0.10× |
| oracle | 58,474 | 57.0% | 12.1% | 40 | 0.33× |
| taobao | 58,401 | 8.0% | 1.2% | 7 | 0.06× |
| intuit | 57,224 | 45.4% | 11.8% | 17 | 0.14× |
| t-online | 56,556 | 40.8% | 13.0% | 19 | 0.16× |
| azure | 55,695 | 44.4% | 11.1% | 67 | 0.57× |
| erome | 52,720 | 46.3% | 16.3% | 31 | 0.28× |
| wordpress | 51,518 | 26.8% | 7.4% | 36 | 0.33× |
| adjust | 50,970 | 40.7% | 9.2% | 37 | 0.35× |
| baidu | 50,579 | 20.9% | 4.7% | 14 | 0.13× |
| medium | 47,859 | 42.7% | 15.0% | 22 | 0.22× |
| microsoft | 45,442 | 34.6% | 2.7% | 202 | 2.12× |
| ozone | 45,188 | 46.9% | 13.5% | 46 | 0.48× |
| telegram | 44,718 | 31.9% | 7.0% | 367 | 3.91× |
| hilton | 43,488 | 48.8% | 9.4% | 8 | 0.09× |
| yahoo | 42,041 | 58.4% | 1.7% | 35 | 0.40× |
| samsung | 41,184 | 27.6% | 7.7% | 28 | 0.32× |
| wired | 38,168 | 48.5% | 13.0% | 15 | 0.19× |
| paypal | 37,301 | 19.9% | 2.1% | 43 | 0.55× |

Volume and risk are close to unrelated, and the volume leaders are mostly an artifact of language.

`windows`, `genius`, `target`, `chess`, `marca`, `agora`, `medium`, `brave` and `ozone` are ordinary words in English, Spanish, Greek or Portuguese. Their lookalike counts are inflated by businesses whose names legitimately contain those strings, and their feed-listed lift is uniformly low, 0.15× to 0.65×. High volume with low lift is the signature of a linguistic collision, not of targeting. The brand map flags 72 labels as common words. Their 2,428,282 lookalikes are feed-listed at 0.64× the corpus rate, against 1.25× for the distinctive brands.

The brands that carry real lift are a short list with an obvious shape: messaging and identity. WhatsApp at 18.12×, Telegram at 3.91×, Booking at 3.21×, iCloud at 2.63×, Microsoft at 2.12×, Google at 1.57×. Account takeover and travel fraud: both are direct routes from a stolen login to money.

Booking is also a common word, which is why it appears among the ambiguous labels in the limitations. Its risk is concentrated rather than spread: 1,091 of its 1,208 feed-listed lookalikes sit among the 93,996 whose affix no other brand uses, a rate 5.52× the corpus average. Booking lookalikes whose affix is shared with other brands sit below the base rate, at 0.60× to 0.75×.

Three columns repay a second look:
- **WhatsApp's profile is unlike anything else in the table.** 65.3% still registered (the highest in the table) and 1.6% serving content, among the lowest. Bulk-registered, retained, and serving nothing. The campaign in §4.11 is part of that picture, though at 3,936 domains it is a small share of WhatsApp's 90,377 lookalikes. Without it, WhatsApp still runs at 15.92× the corpus rate (2,731 listed of 86,446), measured against the corpus with the operation also removed.
- **The most impersonated household names have the lowest survival.** Facebook sits at 19.2% still registered and 1.1% serving; PayPal at 19.9% and 2.1%; Taobao at 8.0%. The pattern is consistent with active takedown: their lookalikes do not last.
- **Serving rates run from 9% to 19% for the dictionary words and fall to 1 to 3% for the most impersonated brands.** A chess or inmobi lookalike is eight to ten times more likely to serve a website than a paypal lookalike.

### 4.6 Where lookalikes are registered

#### By suffix

| TLD | Lookalikes | Still registered | Serving | Feed-listed | Lift |
| --- | --- | --- | --- | --- | --- |
| .com | 3,097,789 | 37.0% | 9.1% | 3,995 | 0.61× |
| .net | 285,038 | 32.4% | 5.9% | 206 | 0.34× |
| .org | 203,358 | 39.8% | 10.1% | 263 | 0.62× |
| .xyz | 172,861 | 60.4% | 1.8% | 185 | 0.51× |
| .info | 118,888 | 29.5% | 4.3% | 415 | 1.66× |
| .online | 98,761 | 30.7% | 7.6% | 167 | 0.80× |
| .ru | 92,463 | 42.2% | 16.0% | 42 | 0.22× |
| .co.uk | 91,193 | 55.3% | 15.6% | 18 | 0.09× |
| .de | 85,431 | 73.9% | 20.8% | 22 | 0.12× |
| .top | 70,972 | 24.8% | 2.6% | 258 | 1.73× |
| .shop | 69,929 | 43.9% | 8.9% | 206 | 1.40× |
| .com.br | 59,877 | 55.3% | 24.4% | 24 | 0.19× |
| .site | 55,477 | 29.8% | 6.9% | 122 | 1.05× |
| .pages.dev | 53,647 | n/a | 52.9% | 261 | 2.32× |
| .com.cn | 51,278 | 92.8% | 9.5% | 2,684 | 24.91× |
| .store | 43,241 | 36.4% | 8.7% | 55 | 0.61× |
| .us | 40,560 | 33.4% | 4.8% | 58 | 0.68× |
| .cn | 39,509 | 50.6% | 7.7% | 40 | 0.48× |
| .co | 35,941 | 53.0% | 10.1% | 60 | 0.79× |
| .in | 31,109 | 52.8% | 16.4% | 19 | 0.29× |
| .fr | 31,020 | 69.9% | 24.4% | 5 | 0.08× |
| .club | 28,833 | 14.2% | 3.1% | 19 | 0.31× |
| .nl | 28,399 | 69.9% | 25.6% | 12 | 0.20× |
| .ca | 24,697 | 71.8% | 21.2% | 8 | 0.15× |
| .it | 21,766 | 67.1% | 30.3% | 15 | 0.33× |
| .live | 21,276 | 25.2% | 4.9% | 170 | 3.80× |
| .com.au | 18,814 | 78.6% | 31.1% | 6 | 0.15× |
| .app | 18,238 | 63.3% | 21.6% | 45 | 1.17× |
| .pro | 18,060 | 42.1% | 11.5% | 85 | 2.24× |
| .click | 17,951 | 42.0% | 7.2% | 420 | 11.13× |
| .vip | 17,751 | 28.0% | 3.4% | 37 | 0.99× |
| .hl.cn | 15,883 | 100.0% | 1.4% | 722 | 21.63× |
| .cc | 15,493 | 51.4% | 8.8% | 64 | 1.97× |
| .pl | 14,658 | 64.9% | 29.9% | 11 | 0.36× |
| .ch | 14,042 | 79.1% | 25.6% | 3 | 0.10× |

The Chinese second-level suffixes are the single largest concentration of threat in the corpus. `.com.cn` at 24.91× with 2,684 listed domains and `.hl.cn` at 21.63× with 722 have the two highest lifts in the table, roughly double the next suffix (`.click`, 11.13×). Neither figure is one campaign's artifact. The WhatsApp operation in §4.11 puts 3,632 domains and 703 listings under `.com.cn`; without it, `.com.cn` still runs at 20.95× (1,981 listed of 47,646), against the corpus rate with the operation also removed. The clustered `.hl.cn` operation is at most 51 domains and 20 listings, which leaves `.hl.cn` at about 21×. Together they hold 3,406 feed-listed domains, 27% of all 12,599 observed, from 1.1% of the corpus. `.click` at 11.13× is third.

At the other end, the country-code suffixes are far cleaner. `.fr` 0.08×, `.co.uk` 0.09×, `.ch` 0.10×, `.de` 0.12×, `.ca` 0.15×, `.com.au` 0.15×: between seven and twelve times below the corpus average. Several of these registries restrict who may register: `.ca` requires a Canadian presence, `.com.au` an Australian presence, and `.fr` residence or establishment in the European Union, Iceland, Liechtenstein, Norway or Switzerland. They are also the suffixes where lookalikes are most likely to be real sites: `.com.au` serves content on 31.1% of its names, `.it` on 30.3%, `.nl` on 25.6%, against 9.1% for `.com`.

That is the clearest policy signal in this study. Registry friction does not stop lookalike registration; it appears to change who bothers. Agten et al. reached a similar conclusion in 2015: price, local registration requirements and dispute procedures made some suffixes far less prone to typosquatting. One caution: threat feeds may cover country-code domains less thoroughly than gTLDs, so part of the gap could be thinner feed coverage rather than less abuse.

![Feed-listed lift by suffix against the corpus base rate (1×). Orange: above base. Grey: below. Log scale.]

Two artifacts to flag rather than paper over:
- `.es` has no WHOIS data at all: every lookup on its 17,619 names failed, so it is left out of the registration figures rather than counted as registered.
- `.hl.cn` reports 100.0% still registered, without a single "not found" among 15,883 names. That registry does not appear to expose availability the way gTLD WHOIS does, so read its figure as "WHOIS answered" rather than as a measured survival rate.
- And `.pages.dev` has no registration at all: it is a free hosting subdomain, which is why it shows 52.9% serving content and no registration column.

#### By registrar

Shares are of the 2,452,366 registered domains (not the whole corpus).

| Registrar | Domains | Share | Privacy-redacted | Feed-listed rate |
| --- | --- | --- | --- | --- |
| GoDaddy.com, LLC | 430,823 | 17.57% | 4.4% | 0.0652% |
| NameCheap, Inc | 133,440 | 5.44% | 68.6% | 0.2196% |
| (no registrar recorded) | 109,569 | 4.47% | 30.2% | 0.0831% |
| GMO Internet / Onamae | 99,725 | 4.07% | 73.6% | 0.0541% |
| MarkMonitor Inc | 70,224 | 2.86% | 11.5% | 0.1068% |
| Dynadot Inc | 61,972 | 2.53% | 54.4% | 1.6104% |
| HOSTINGER operations, UAB | 57,199 | 2.33% | 8.2% | 0.1748% |
| Cloudflare, Inc | 52,797 | 2.15% | 94.3% | 0.2197% |
| Tucows Domains Inc | 49,967 | 2.04% | 52.7% | 0.1281% |
| Squarespace Domains II | 48,543 | 1.98% | 76.3% | 0.0330% |
| Spaceship, Inc | 45,994 | 1.88% | 13.2% | 0.4066% |
| IONOS SE | 41,123 | 1.68% | 67.3% | 0.0535% |
| CSC Corporate Domains | 36,554 | 1.49% | 6.8% | 0.0274% |
| NameSilo, LLC | 32,024 | 1.31% | 84.2% | 1.0367% |
| Porkbun LLC | 28,186 | 1.15% | 78.7% | 0.1419% |
| Network Solutions | 27,436 | 1.12% | 39.9% | 0.0364% |
| PDR / PublicDomainRegistry | 26,967 | 1.10% | 58.0% | 0.6934% |
| Gname.com Pte. Ltd | 26,845 | 1.09% | 66.2% | 2.7268% |
| InterNetX GmbH | 25,576 | 1.04% | 13.9% | 0.0313% |
| Name.com, Inc | 21,689 | 0.88% | 78.9% | 0.4426% |
| 成都垦派科技有限公司 | 17,328 | 0.71% | 0.1% | 1.6159% |
| 万商云集（成都）科技股份有限公司 | 17,244 | 0.70% | 0.0% | 3.8912% |
| Alibaba Cloud / HiChina | 17,090 | 0.70% | 68.2% | 0.0468% |
| Amazon Registrar, Inc | 16,574 | 0.68% | 2.1% | 0.0603% |
| eNom, LLC | 16,573 | 0.68% | 82.3% | 0.1267% |

The spread between registrars is about 140-fold. 万商云集 at 3.89% and Gname at 2.73% against GoDaddy at 0.065% and CSC at 0.027%. Registrar is one of the strongest single predictors in the whole dataset, and it is available before a domain has resolved even once. These rates describe where feed-listed lookalikes were registered, not the conduct of the registrars named.

The privacy column tells a second story. The corporate brand-protection registrars barely redact (MarkMonitor 11.5%, CSC 6.8%, Amazon 2.1%), because a defensive registration has nothing to hide and some value in being seen. CSC and Amazon sit near the bottom of the feed-listed column, and MarkMonitor, at 0.107%, is mid-table but still about half the corpus rate. That is the §4.10 ownership finding arriving from a third direction.

The two Chinese registrars at the top of the risk column redact almost nothing either (0.1% and 0.0%), which makes their portfolios unusually legible, and is why the campaign attribution in §4.11 was possible at all.

#### By registrant country

Published WHOIS carries a registrant country for 1,276,695 domains: 52.1% of records with WHOIS, and 21.3% of the corpus.

| Country | Domains | Share | Feed-listed rate |
| --- | --- | --- | --- |
| US | 608,482 | 47.66% | 0.3747% |
| JP | 87,543 | 6.86% | 0.0663% |
| CN | 70,236 | 5.50% | 0.3090% |
| DE | 54,444 | 4.26% | 0.0680% |
| BR | 43,020 | 3.37% | 0.1371% |
| GB | 31,563 | 2.47% | 0.4467% |
| CA | 29,092 | 2.28% | 0.0619% |
| LT | 28,850 | 2.26% | 0.1906% |
| FR | 27,979 | 2.19% | 0.1823% |
| ES | 25,828 | 2.02% | 0.1587% |
| IN | 25,059 | 1.96% | 0.0838% |
| RU | 8,838 | 0.69% | 0.3621% |
| HK | 8,552 | 0.67% | 1.3681% |
| TR | 7,705 | 0.60% | 0.3245% |
| MY | 6,300 | 0.49% | 5.3651% |

Malaysia is the outlier: 338 of 6,300 domains feed-listed, a rate of 5.37%, twenty-five times the corpus average and four times Hong Kong's, which is itself elevated. On a base of 6,300 that is a real signal rather than noise, and it is the kind of concentration that usually means a small number of bulk registrants rather than a national pattern.

Read this table with care, though. It describes the fifth of the corpus whose registrant country is published at all, and WHOIS country is self-declared and can reflect a proxy or reseller's jurisdiction rather than the operator's.

### 4.7 Registration velocity

Lookalikes by year of first registration, for selected years. 449,602 domains (7.5%) carry no usable creation date and are excluded.

| Year | Created | Still registered | Feed-listed | Rate |
| --- | --- | --- | --- | --- |
| 2000 | 17,533 | 86.9% | 8 | 0.0456% |
| 2005 | 38,147 | 75.8% | 7 | 0.0184% |
| 2010 | 77,831 | 46.5% | 10 | 0.0128% |
| 2013 | 186,055 | 22.3% | 21 | 0.0113% |
| 2015 | 181,714 | 28.0% | 38 | 0.0209% |
| 2017 | 228,957 | 26.7% | 50 | 0.0218% |
| 2019 | 278,979 | 26.7% | 74 | 0.0265% |
| 2020 | 287,843 | 30.6% | 85 | 0.0295% |
| 2021 | 386,676 | 24.8% | 120 | 0.0310% |
| 2022 | 422,107 | 22.7% | 421 | 0.0997% |
| 2023 | 498,810 | 26.0% | 601 | 0.1205% |
| 2024 | 537,241 | 31.9% | 639 | 0.1189% |
| 2025 | 702,729 | 67.4% | 5,204 | 0.7405% |
| 2026 | 576,288 | 98.2% | 4,667 | 0.8098% |

Recorded lookalike registrations rose from 17,533 in 2000 to 702,729 in 2025, and 2026 had already reached 576,288 when the corpus was frozen in September. Read the early years as a floor rather than a baseline: the 2000 cohort is 87% still registered, which is what a survivor population looks like, so old names that lapsed long ago are under-counted and the real growth is smaller than the raw fortyfold ratio. The largest jumps in the years shown come between 2010 and 2013 (77,831 to 186,055) and between 2024 and 2025 (537,241 to 702,729).

The survival column has a clear trough. The 2013 cohort is 22.3% still registered; the 2000 cohort is 87%. Old names that survive are survivors by definition, recent names have not had time to lapse, and the middle is where attrition actually bites.

One column here must not be read at face value. The feed-listed rate rises sharply from 2022 and reaches 0.81% for 2026, which looks like evidence that recent lookalikes are far more malicious. Some or all of that may be an artifact of the feed windows: the malware dump reaches back to 2021 and the phishing dump to 2023 (§4.8), so a domain registered in 2010 can only be listed for activity since 2021, while a domain registered in 2025 is fully covered. Cohort age and feed coverage are confounded here and this data cannot separate them. We are not claiming an acceleration in malicious intent, only reporting what the measurement shows and why it cannot settle the question.

### 4.8 Threat prevalence, and the twelve-fold gap

12,599 domains (0.210% of the corpus) have been directly observed in a malware, phishing or spam feed under their own name.

| Evidence tier | Domains | Share of corpus |
| --- | --- | --- |
| Directly observed under its own name | 12,599 | 0.210% |
| Provider-extrapolated only | 146,225 | 2.439% |
| Reachable from our own corpus pivots only | 52,206 | 0.871% |
| Listed only beneath a subdomain | 853 | 0.014% |

Across the three feeds, 88.8% of matched entries carry an inferred flag (158,041 of 178,014), against 22,648 with a direct-observation flag. Some entries carry both, so these are not inferred-only shares.

| Feed | Hits on corpus | Directly seen | Extrapolated |
| --- | --- | --- | --- |
| malware | 100,049 | 12,477 | 89,485 |
| phishing | 66,677 | 9,944 | 57,418 |
| spam | 11,288 | 227 | 11,138 |
| total | 178,014 | 22,648 | 158,041 (88.8%) |

The feed columns count feed entries rather than domains, and an entry can be both seen and extrapolated, so "directly seen" and "extrapolated" do not sum to the hits column. The domain-level tiers in the first table are the authoritative counts.

Count the inference as observation and the corpus reads 2.65% feed-listed. Count only what was seen and it reads 0.210%. A factor of 12.6, decided entirely by a definition.

![The same feeds, two definitions. Counting provider inference as observation multiplies the malicious share 12.6 times.]

Pivots are useful: they are how you find the rest of an operation once you have one thread. They are leads, not sightings. This is why the WhoisFreaks feeds label every entry as directly observed or inferred, so a buyer can decide what to block on and what to investigate. Read without that label, the same data supports either a 0.21% or a 2.65% headline.

#### Most observed domains are already dead

64.6% of directly observed domains no longer have an IP address. Threat feeds are historical records: a domain that phished in 2022 is still listed in 2026, correctly.

We expected the opposite. A dead name cannot be observed attacking anyone, so domains without an address should be nearly absent from the feeds. They are not: 0.231% of crawled domains (those with an address) are listed, against 0.200% of the rest. The historical record dominates, and any analysis joining feed data to live DNS is joining two different points in time.

#### The threat-type split is an artifact, and we report it only to prevent its misuse

| Type | Share of observed |
| --- | --- |
| malware | 70.3% |
| phishing | 28.2% |
| spam | 1.5% |

99.97% of observed domains appear in exactly one feed, and the three dumps cover very different periods:

| Feed | Coverage window | Dated rows |
| --- | --- | --- |
| malware | 2021-03-15 to 2026-10-12 (5.6 years) | 13,165,593 |
| phishing | 2023-09-19 to 2026-10-12 (3.1 years) | 7,647,325 |
| spam | 2026-06-25 to 2026-10-03 (3.4 months) | 1,292,197 |

The distribution tracks lookback depth almost exactly. It is not a statement about what operators do, and nobody should derive a trend from it. It also explains a divergence from prior work: Squatspotting reported over 96% of its malicious set as social engineering rather than malware, but its source was Google Safe Browsing, a near-live signal, against our five-and-a-half-year malware archive.

### 4.9 Where the threat actually concentrates

| Technique | Domains | Feed-listed | Rate | Lift |
| --- | --- | --- | --- | --- |
| Combo + TLD | 2,801,763 | 8,284 | 0.2957% | 1.41× |
| Combo + ED + TLD | 750 | 2 | 0.2667% | 1.27× |
| ED1 | 69,775 | 130 | 0.1863% | 0.89× |
| Combo | 2,559,415 | 3,558 | 0.1390% | 0.66× |
| ED2 + TLD | 49,588 | 65 | 0.1311% | 0.62× |
| ED1 + TLD | 406,885 | 489 | 0.1202% | 0.57× |
| ED2 | 16,168 | 14 | 0.0866% | 0.41× |
| Sound + TLD | 77,297 | 51 | 0.0660% | 0.31× |
| Sound | 13,004 | 6 | 0.0461% | 0.22× |
| Homoglyph | 683 | 0 | 0% | 0.00× |

Prior work concluded that attackers prefer names resembling a legitimate extra service of the brand over names resembling a mistake. Half of that replicates, and the half that does not is the useful part.

It is not combosquatting. It is combosquatting on a different suffix. `brand-login.xyz` carries 1.41× the corpus rate (the only major technique above base) while plain combosquatting on the brand's own suffix sits at 0.66×, below base. The effect survives removal of the single largest campaign in the corpus: 1.36× without it, measured against the corpus rate with the campaign also removed.

For triage that is a sharper and cheaper rule than the one in the literature: the suffix is part of the signal, not just the label.

### 4.10 Ownership separates hostility by a factor of 27

Joining the cluster classification against threat feeds that saw none of the WHOIS, registrar or hosting data it was built from:

| Ownership class | Clusters | Domains | Feed-listed | Rate |
| --- | --- | --- | --- | --- |
| Concentrated on one brand, not brand-owned | 4,263 | 23,186 | 804 | 3.468% |
| Spanning many brands | 6,034 | 35,619 | 126 | 0.354% |
| Insufficient brand evidence | 2,671 | 14,930 | 23 | 0.154% |
| No brand attribution | 3,825 | 17,462 | 25 | 0.143% |
| Brand-owned (defensive) | 1,696 | 10,804 | 14 | 0.130% |

26.8×, with a 95% confidence interval of roughly 16 to 45× (Katz log method). The interval treats domains as independent; domains within one operation are correlated, so the real uncertainty is wider. Brand-owned portfolios sit below the corpus base rate of appearing in a threat feed, exactly what a correct ownership test should produce.

The page side points the same way: domains serving a brand-protection page are feed-listed at 0.21× the crawled rate, and domains redirecting to the brand at 0.31× (§4.4). This is consistent evidence rather than an independent test, because a brand-protection page and a majority redirect to the brand are two of the five signals the ownership test itself uses (§3.5).

Posture is reported separately from ownership, because a defensive portfolio is usually parked and that is normal rather than suspicious:

| Ownership | Parked | Dormant | Live | Mixed |
| --- | --- | --- | --- | --- |
| defensive | 16 | 733 | 347 | 600 |
| single_brand | 60 | 1,928 | 1,336 | 939 |
| multi_brand | 255 | 2,194 | 3,029 |

---

|     | 556   |
| sparse_labels | 61     | 800     | 1,562 |     | 248   |
| unbranded     | 65     | 1,237   | 1,742 |     | 781   |
One nuance worth stating plainly. Clusters identified only by a corporate registrar, with no brand label at all, are 0
of 1,566 listed: names like forbescareers.eu, bradescointernetbanking.com, aeromexicorewards.com. These
are real corporate defensive portfolios whose brands simply are not in the Tranco top 1,000. The registrar signal
identifies corporate ownership correctly; what it cannot do is tell you which brand.
4.11 Coordinated operations
Clustered domains are feed-listed at 0.973% against the 0.210% base, a 4.63× enrichment from infrastructure
evidence alone. That headline is 72% one operator, and reporting it without saying so would be true arithmetic
and a false impression.
A WhatsApp-themed operation. 3,936 domains across 273 clusters, 710 of them feed-listed: 18.0%, or 86× the
corpus rate.
| Signal               | Spans           | Corpus domains | In this set |     | Exclusivity    |
| -------------------- | --------------- | -------------- | ----------- | --- | -------------- |
| a single /16 network | 88% of clusters | 3,882          | 3,772       |     | 97.2%          |
| registrant email #1  | 88%             | 522            | 509         |     | 97.5%          |
| registrant email #2  | 88%             | 510            | 494         |     | 96.9%          |
| registrant email #3  | 88%             | 2,598          | 2,210       |     | 85.1%          |
| nameserver provider  | 88%             | 9,468          | 3,773       |     | 39.8% (rented) |

Names run xxx-whatsapp.com.cn: 3,632 of the 3,936 domains and 703 of the 710 listings sit under .com.cn, with
the rest spread across .com, .hl.cn, .tw.cn and other Chinese suffixes. 3,936 is a floor, because it counts only
the names the clustering could attach to the operation. The nameserver is the one signal that is not theirs, and it
reads correctly as rented infrastructure.
This operation is instructive about the limits of clustering. Each of its addresses carries only 14 to 16 domains,
below the threshold at which an address looks like shared infrastructure, so they counted; its three registrant
emails, at 2,598, 522 and 510 domains, sit above the registrant threshold and were discarded as too common.
One operator appearing as 273 separate findings. Threshold-based clustering cannot distinguish rented
shared hosting from a single large operator, and cluster counts should never be read as operator counts.
A .hl.cn operation. 51 domains across 6 clusters, 20 feed-listed: 39.2%, or 187× the corpus rate, the densest
set in the study. A separate grouping from the WhatsApp campaign, with no evidence linking the two: fronted by
a CDN rather than sitting on a dedicated network, different nameservers, no shared registrant identity. It targets
Google, Binance, Telegram and Firefox simultaneously.
These six clusters are the part of the .hl.cn space our infrastructure evidence could resolve into a single hand,
not the whole of it. The suffix carries 15,883 lookalikes in the corpus with 722 feed-listed, 21.63× the base
rate (§4.6), so the clustered 51 are the visible core of something substantially larger that the clustering could not
attribute.
Polish-language streaming phishing. appopenspotify[.]help, disneyplusmailbilling[.]com,
mojspotifypomoc[.]help, disneypluspoland[.]com. Eight or nine members of each cluster listed; the most
statistically extreme cluster in the study at log₁₀ p = −22.4.
A Turkish Binance giveaway scam. binance--cekilisi[.]com, binance--cekilisleri[.]com (çekiliş means
raffle).
Strip the WhatsApp operation and the remaining clustered domains are feed-listed at 0.288%: 1.45× the corpus
rate with the operation also removed, or 1.37× the original rate. Both headline figures are true and only the pair
is honest. Infrastructure clustering is a precision instrument, not a screening one: it does not separate
malicious from benign across six million names, but where a coordinated operation exists it isolates it at 18%,
39% and 90% listed rates.
4.12 Clustering internals
For readers who want to judge the method rather than take it:
Evidence families agreeing Clusters Domains Feed-listed rate Lift
4 327 3,609 0.028% 0.13×
3 3,468 23,431 0.141% 0.67×
2 14,694 74,961 1.278% 6.08×
More evidence does not mean more dangerous; it means more data was available. Content evidence
requires a live crawlable page; registrant evidence requires published WHOIS. A cluster with all four families looks
like an ordinary, visible operation, though visibility alone does not establish benign intent. 353 of the 423 clusters
containing a listed member are supported by hosting and DNS only, with no registrant and no content.
Cluster shape, in domain-hops between the two most distant members:

| Diameter              | Clusters |     | Domains |     |
| --------------------- | -------- | --- | ------- | --- |
| ≤ 2 (one shared core) | 18,366   |     | 98,879  |     |
| 3 to 4 (tight)        | 111      |     | 2,357   |     |
| 5 to 6 (loose)        | 9        |     | 672     |     |
| 7 to 12 (strung out)  | 3        |     | 93      |     |
| 13+ (a chain)         | 0        |     | 0       |     |
Nothing in the corpus forms a chain. That is the check that the simultaneity rule in §3.4 is doing its job.
4.13 Hosting
Per unique domain across the 1,927,502 crawled names: Amazon 29.3%, Cloudflare 16.9%, 91.5% on some
cloud or CDN provider.
That ranking depends on a denominator worth flagging. Counting domain-to-address pairs puts Amazon and
Cloudflare level at about 29% each, but Cloudflare returns two A and two AAAA records per domain (3.52
addresses on average) against Amazon's two (2.06). Per unique domain Amazon is nearly double. Correcting the
denominator turns an apparent tie between the two largest hosts into a clear lead for Amazon.
A large part of Amazon's share is not Amazon customers. The two busiest addresses in the corpus, 3.33.130.190
and 15.197.148.33, each front about 158,000 lookalikes. They are the two addresses GoDaddy's own help page
gives for parking a domain, and ARIN's registration records place both (3.33.130.190, 15.197.148.33) in Amazon
Technologies' address space. Much of the Amazon figure is GoDaddy parking. The move has been under way for
a while: Zirngibl noted in 2023 that GoDaddy's CashParking service had already shifted its parked domains from
Google to Amazon hosting.
One hosting statistic is widely misused, so to be precise: 12.4% of crawled domains sit on an address flagged as a
known attacker. Those 238,206 domains share 13,553 addresses: 17.6 domains per address. The supportable
claim is "shares an address with known-bad activity", not "is malicious".
Private and unreachable addresses (RFC1918, loopback, link-local, CGNAT) are 0.285% of resolving domains.
Squatspotting reported 16.25%. Neither is wrong: brute-force generation sweeps up internal infrastructure that
happens to look like a typo, and starting from registration records does not. It is a clean illustration of how much
the discovery method shapes what you find.
4.14 Parking
Parking identified from nameserver indicators rather than from the page:
Parking or default nameserver Domains Not serving content Share
| afternic.com    | 76,357 | 76,269 |     | 99.9%  |
| --------------- | ------ | ------ | --- | ------ |
| dns-parking.com | 62,343 | 33,183 |     | 53.2%  |
| sedoparking.com | 7,563  | 7,544  |     | 99.7%  |
| parklogic.com   | 6,223  | 6,208  |     | 99.8%  |
| namefind.com    | 5,592  | 5,592  |     | 100.0% |
| parkingcrew.net | 4,143  | 4,137  |     | 99.9%  |

Parking or default nameserver Domains Not serving content Share
| cashparking.com | 4,020 |     | 4,019 | 100.0% |
| --------------- | ----- | --- | ----- | ------ |
| dan.com         | 2,451 |     | 2,449 | 99.9%  |
Across these eight nameservers, 82.6% of domains serve no real content. One of them is not a parking service:
dns-parking.com is Hostinger's default DNS-management nameserver, so many of its names carry real sites.
Excluding it, the share is 99.7% to 100% for every provider. Parking operators by what the page itself declared:
Operator Domains
(unnamed template) 38,004
GoDaddy 30,006
Hostinger 23,173
HugeDomains 20,339
Sedo 17,754
Voodoo 10,513
Spaceship 9,273
Onamae 8,328
Squarespace (expired) 5,760
A note for anyone building parking detection: in our crawl, GoDaddy's platform answered with a Server header
of DPS/2.0.0+sha-… and no "parking" string anywhere in the page. Detecting it from page text alone understates
GoDaddy parking by tens of thousands of domains; in our own first pass, that single omission held the measured
parking rate down at 3.7%.
4.15 Nameservers, and a close match with prior work
Nameserver Domains Not serving Share Squatspotting (2024 data)
| domaincontrol.com (GoDaddy)       | 361,330 | 312,890 | 86.6% 87.2%  |     |
| --------------------------------- | ------- | ------- | ------------ | --- |
| cloudflare.com                    | 379,639 | 239,360 | 63.0% 62.6%  |     |
| afternic.com                      | 76,357  | 76,269  | 99.9% 99.9%† |     |
| googledomains.com                 | 69,170  | 56,759  | 82.1% 70.7%  |     |
| dns-parking.com                   | 62,343  | 33,183  | 53.2% n/a    |     |
| markmonitor.com                   | 30,052  | 29,944  | 99.6% 79.3%  |     |
| ui-dns.com (and .biz/.de/.org)    | 44,969  | 26,109  | 58.1% n/a    |     |
| registrar-servers.com (Namecheap) | 63,382  | 24,030  | 37.9% 80.8%  |     |
| hichina.com (Alibaba)             | 25,897  | 22,773  | 87.9% n/a    |     |
| namebrightdns.com                 | 21,772  | 21,516  | 98.8% 95.5%  |     |
| yahoo.com                         | 18,276  | 18,274  | 100.0% n/a   |     |
| cscdns.net                        | 17,779  | 17,613  | 99.1% n/a    |     |

†Squatspotting reports Afternic in its parking-service table rather than its nameserver table.
The first two land within a percentage point of Squatspotting's figures, on a different corpus collected two years
apart by different methods. The measures are related rather than identical: theirs is the share of a provider's
domains with unknown intent and no HTTP response, ours is the share serving no real content (which also counts
parking pages and errors that did respond). Treat the agreement as encouraging rather than as a replication.
The pattern in the table is the business model in miniature. A registrar-operated nameserver with a very high
non-serving share is holding inventory. A provider that also sells hosting sits lower, because more of its names
actually do something. MarkMonitor at 99.6% and CSC at 99.1% are brand-defensive portfolios sitting dark by
design, which is precisely what a defensive registration is supposed to do.
4.16 Attrition, and why the usual version of this statistic is wrong
56.8% of the corpus (3,403,037 domains) is no longer registered, and the per-TLD spread looks dramatic: 7%
to 75% across the largest suffixes. That figure and the 40.9% still registered do not add to 100%. The remaining
2.3% (140,240 domains) returned no usable live WHOIS answer, and we count them as neither registered nor
lapsed: 83,364 sit on suffixes or platforms whose WHOIS cannot be queried, 56,548 lookups failed (including
every .es name in the corpus), and 328 returned an invalid or empty status. Treating that 2.3% as lapsed would
give 59.1%; we do not, because an unanswered lookup is not evidence that a name has expired.
Almost every published version of that statistic is confounded. A suffix full of recent registrations looks persistent
whatever its real churn, because its names have not had time to lapse.
We can control for it, because registration dates survive on dropped domains: they come from registration
history rather than live WHOIS. Attrition by suffix within registration cohort:
| TLD     | Pooled | 2021  | 2022  | 2023  | 2024  | 2025  |
| ------- | ------ | ----- | ----- | ----- | ----- | ----- |
| .de     | 26.0%  | 1.1%  | 3.3%  | 3.8%  | 5.5%  | 9.0%  |
| .com.cn | 7.2%   | 24.1% | 42.1% | 42.9% | 74.7% | 8.8%  |
| .com.br | 38.7%  | 41.8% | 66.3% | 65.3% | 56.1% | 26.9% |
| .co.uk  | 44.7%  | 50.3% | 70.0% | 62.3% | 46.4% | 17.5% |
| .shop   | 55.0%  | 82.1% | 84.2% | 82.3% | 81.5% | 41.8% |
| .ru     | 57.8%  | 68.5% | 75.5% | 72.2% | 70.4% | 39.3% |
| .org    | 60.2%  | 68.6% | 68.4% | 62.8% | 59.1% | 31.8% |
| .com    | 63.0%  | 77.9% | 78.0% | 72.1% | 61.6% | 31.6% |
| .net    | 67.6%  | 72.0% | 76.2% | 72.0% | 59.8% | 30.8% |
| .online | 69.3%  | 93.1% | 94.7% | 94.1% | 92.3% | 46.9% |
| .site   | 70.2%  | 94.5% | 95.4% | 96.2% | 94.0% | 52.2% |
| .info   | 70.5%  | 88.0% | 89.9% | 86.4% | 81.4% | 39.3% |
| .top    | 75.2%  | 95.5% | 95.4% | 93.5% | 90.9% | 59.2% |
| .xyz    | 39.6%  | 95.4% | 95.4% | 92.1% | 92.8% | 10.9% |

Share of lookalikes no longer registered, by suffix and registration cohort. Darker means more lapsed. The pooled column hides
how differently suffixes behave.
The effect survives the control and is far larger than the pooled column suggests. Among names registered
in 2021, 1.1% of .de lookalikes have lapsed against 95.5% of .top: an almost ninety-fold spread between age-
matched cohorts. Lookalikes are kept far more often under suffixes with more registration friction (price,
documentation, local-presence requirements), though this comparison cannot isolate friction as the cause.
The control earns its keep immediately. .xyz reads 39.6% pooled and 95.4% cohort-matched. Its pooled
figure is low only because its registrations skew recent. Rank suffixes by raw attrition and .xyz looks like one of
the most persistent in the study; it is among the least.
Two disclosures. The 2026 cohort is low everywhere, as it must be, so the table stops at 2025. And 62,295 entries
in the corpus are not registrable domains at all: .pages.dev and .workers.dev are free hosting-platform
subdomains with no registration to lapse, so they are excluded from the suffix and cohort tables. All 62,295 sit in
the 2.3% with no usable WHOIS answer, since there is no registration record to query.
We also closed a hypothesis worth testing. Freenom's .tk/.cf/.ml/.ga/.gq family could plausibly have
manufactured the whole attrition story: Freenom paused new registrations in March 2023 and announced its exit
from the domain name business on 12 February 2024. The family is 0.55% of the corpus and churns at 30.5%
against 56.9% everywhere else. It persists better than average. The attrition story is a .com story: 1,950,349 of the
3.4 million lapsed names.

Part V: Against prior work
|     | Squatspotting (2025) | This study (2026) |
| --- | -------------------- | ----------------- |
Corpus 2,305,556 resolving lookalikes of 721 domains 5,995,643 ever-registered
Discovery active DNS census (Rapid7 Sonar) + CT logs + registration records
brute force
| Non-resolving names | excluded | kept |
| ------------------- | -------- | ---- |
Hybrid techniques over 75% of resolving lookalikes most active per technique (consistent)
| ED2 family | 315,207 | 77.4% reattributed to combo |
| ---------- | ------- | --------------------------- |
Malicious ~0.16% Safe Browsing; 0.24% with graph 0.210% directly observed; 2.65% with
|                       | inference      | inferred entries |
| --------------------- | -------------- | ---------------- |
| Malicious skews to    | combosquatting | combo + TLD only |
| Private / unreachable | 16.25%         | 0.285%           |
addresses
| GoDaddy NS dark share*    | 87.2% | 86.6% |
| ------------------------- | ----- | ----- |
| Cloudflare NS dark share* | 62.6% | 63.0% |
*Related but not identical measures; see §4.15.
Three of these deserve a sentence.
The malicious rates are the same order of magnitude, but not directly comparable. Squatspotting's direct
Safe Browsing rate is 0.16%, and its 0.24% headline adds graph-inferred names, all within resolving domains. Our
0.210% counts direct feed observations across every registered lookalike, resolving or not. Different populations,
evidence tiers and observation periods make the closeness encouraging, not confirmation of a shared underlying
rate.
The private-address class is almost absent here (0.285% against 16.25%), most likely because of the discovery
method rather than the population.
The combosquatting claim refines rather than replicates. Their conclusion holds only for the cross-suffix form
in our data; plain combosquatting on the brand's own suffix is below base rate.
Part VI: What this means operationally
Triage brand-affix.tld ahead of brand-affix.com. Combosquatting on a foreign suffix is the only
technique above base rate; the same affix on the brand's own suffix is below it. The suffix is part of the
signal.
Registrant and registrar data still separate defence from attack, at 27×, even with 87.6% of WHOIS
redacted. It works on the minority that still publishes, and that minority is disproportionately where
corporate portfolios sit.

Stop treating "resolving" as "live". 3.7 times more lookalikes resolve than serve anything. If your alert
volume is driven by resolution, most of it is parking.
Treat pivot-derived verdicts as leads, not findings. The gap between the two readings is 12.6×, and it is
entirely definitional.
Watch mail configuration, not just web pages. 2,022,151 lookalikes have had an MX record at some
point; 955,840 carry one today. A lookalike provisioned to receive mail needs no web page to cause a loss,
and a current-state snapshot misses more than half of the ones that ever had it.
Buying your typos is not enough on its own. At 6,468 lookalikes per brand, defensive registration
cannot cover the space. Detection and prioritisation can; start by checking the typosquats of your own
brand.
Registrar is one of the strongest predictors you can get before a domain resolves even once. The
spread across registrars is about 140-fold, from 3.89% feed-listed down to 0.027%. It costs one WHOIS
lookup.
The Chinese second-level suffixes deserve their own rule. .com.cn at 24.91× and .hl.cn at 21.63×
have roughly double the lift of the next suffix, .click at 11.13×.
Registry friction appears to matter, and it is visible in the data. Lookalikes under .fr, .co.uk, .ch,
.de, .ca and .com.au are seven to twelve times cleaner than the corpus average, and far more likely to
be real businesses. Weight them down, allowing for thinner feed coverage.
A domain you cannot crawl deserves more suspicion than one you can, by roughly 3×. That is the
opposite of treating an unreachable host as low priority.
For brands that want these signals on new names as they appear, WhoisFreaks Brand Protection checks newly
registered domains once a day for lookalikes of your brand and alerts you by email and Telegram.
Part VII: The measurement caveat that matters most
Measured against the threat feeds, the page classes that mean we could not see the page are strongly enriched in
malicious domains:

Lift against the crawled base rate (0.231%). The three classes where the crawler could not see the page carry roughly three times
the malicious rate.
Page class Lift vs crawled base
fetch failed 3.71×
soft 404 3.21×
blocked / WAF challenge 3.07×
parking 0.62×
real content 0.61×
Malicious domains are roughly three times more likely than average to be unreachable, challenge-protected or
soft-404ing at crawl time. Three mechanisms are plausible (takedown before the crawl reached them, deliberate
evasion of an identified crawler, and hostile sites clustering on WAF-fronted hosting), and our data cannot
separate them. The second has precedent: Agten et al. found typosquatters using IP blacklists and geolocation to
block their research crawlers in 2013.
The consequence: every page-content statistic in this report is computed over a population from which
feed-listed domains have been preferentially removed, by roughly a factor of three. Single-pass crawls in
comparable studies are likely to share the bias, though its size will differ.

The same effect appears inside our own clustering, as §4.12 showed: evidence richness measures data availability,
not threat. Anyone crawling lookalike domains and reporting what they found is, to a quantifiable degree,
reporting on the benign tail.
Limitations
1. Threat feeds miss activity they never saw, and can contain listing errors. A low listed rate may mean
under-observed rather than benign, so threat figures here measure what the feeds recorded, not the total
of abuse.
2. The crawl is biased against hostile domains by roughly 3× (Part VII).
3. 87.6% of the corpus has no usable registrant identity. Privacy redaction stands at 902,444 of 2,452,366
registered domains (36.8%). Registrant-based statements cover a minority, biased toward registrars that
still publish.
4. Common-word brands cannot be fully separated by string analysis. The brand map classes 72 labels
as common words (booking, chess, genius, marca, medium and agora among them), and their
2,428,282 lookalikes, 40.5% of the corpus, are included in every headline figure. Without them the corpus
is 3,567,361 domains across 855 brands, 4,172 per brand, 84.7% combosquatting, with a feed-listed base
rate of 0.262%: the headline findings hold. For Booking, the feed listings concentrate in names whose affix
no other brand uses (§4.5).
5. The homoglyph count is a floor: the confusables map covers the Cyrillic and Greek core only.
6. Cluster membership moves about 20% with threshold choice, though cluster identification is stable.
Sizes should be read as ranges.
7. Cluster counts are not operator counts (§4.11).
8. The crawl is a single snapshot; some names resolved during the DNS census and returned NXDOMAIN
days later.
9. Sound-squat and homoglyph counts are not comparable to prior work, which used different
generation methods.
10. The corpus is the top 1,000 brands. Szurdi et al. showed the long tail is squatted heavily; nothing here
speaks to it.
Data and reproducibility
Collection dates, taken from timestamps recorded inside the collected data where the data carries them and from
file creation dates otherwise. Stages that took several days to collect show a range:
Stage Collected (UTC) Records
Tranco list pinned (sha256 c50ebe9b…) 2026-09-08 / 09 1,000,000
Homophone dictionary (CMUdict 1.1.3) 2026-09-09 3,344 pairs
Typosquat discovery sweep 2026-09-10 to 09-25 6,395,573
DNS, live (bulk) 2026-09-28 to 10-02 2,227,287 with records
WHOIS, live 2026-09-28 to 09-29 2,452,366 registered

| Stage                        | Collected (UTC)     | Records    |
| ---------------------------- | ------------------- | ---------- |
| Subdomains                   | 2026-09-29 to 10-02 | 5,995,643  |
| WHOIS, historical            | 2026-09-30          | 5,992,033  |
| DNS, historical              | 2026-10-02          | 5,995,643  |
| IP reputation                | 2026-10-07          | 541,333    |
| HTTP crawl                   | 2026-10-08 to 10-10 | 1,927,502  |
| Threat feed dumps downloaded | 2026-10-12          | 22.1M rows |
| Feed matching                | 2026-10-12          | 5,995,643  |
The live DNS, hosting and crawl passes also covered six of the Tranco target sites themselves (google.com,
linkedin.com, openai.com, reuters.com, trendyol.com and youtube.com). They are not lookalikes and are excluded
from every corpus count; their effect on the hosting shares is below rounding.
The WHOIS and DNS history databases refresh monthly, which is visible in the data: snapshot boundaries fall on
the first of the month.
Download the data
A companion dataset accompanies this article, containing the statistics in full and the raw per-domain datasets as
a 100,000-domain sample drawn uniformly at random from the corpus, with one shared domain set across
every file, so a single name can be followed from its technique attribution through DNS, WHOIS, subdomains,
hosting, its crawled page, its cluster and its threat-feed status.
Download the WhoisFreaks Lookalike Domain Census 2026 dataset
The archive includes a manifest with SHA-256 for every file, a collection-dates document for every stage, and the
discovery script. The cluster file lists every sampled domain that was eligible for clustering, including singletons
and two-member groups; the published clusters are the groups of three or more.
The sample is self-weighting, because the draw is uniform. Rates computed from it estimate the corpus rates
within sampling error (a relative error of roughly 1/√count, about ±7% for the 215 feed-observed domains), so
wide for the rarest classes and tight for the common ones. The archive's README prints the sample's
composition against the corpus so you can verify that for yourself before relying on it.
Two things it is not. It is not a substitute for the full corpus: every figure in this article is computed over all
5,995,643 domains, so where the two differ, this article is right and the sample is noise. And the per-domain files
carry 215 feed-observed domains out of 100,000: enough to see the phenomenon, nowhere near enough to
characterise a campaign.
How to cite
WhoisFreaks Research (2026). WhoisFreaks Lookalike Domain Census 2026: 5,995,643 lookalike domains of the
Tranco top 1,000. WhoisFreaks.
https://whoisfreaks.com/resources/case-study/typosquatting-and-the-top-1-000-brands-a-2026-census

References
J. Szurdi, B. Kocso, G. Cseh, J. Spring, M. Felegyhazi, C. Kanich. The Long "Taile" of Typosquatting Domain
Names. 23rd USENIX Security Symposium, 2014.
https://www.usenix.org/conference/usenixsecurity14/technical-sessions/presentation/szurdi
P. Agten, W. Joosen, F. Piessens, N. Nikiforakis. Seven Months' Worth of Mistakes: A Longitudinal Study of
Typosquatting Abuse. NDSS 2015. doi:10.14722/ndss.2015.23058. https://www.ndss-
symposium.org/ndss2015/ndss-2015-programme/seven-months-worth-mistakes-longitudinal-study-
typosquatting-abuse/
P. Kintis, N. Miramirkhani, C. Lever, Y. Chen, R. Romero-Gómez, N. Pitropakis, N. Nikiforakis, M.
Antonakakis. Hiding in Plain Sight: A Longitudinal Study of Combosquatting Abuse. ACM CCS 2017.
doi:10.1145/3133956.3134002. https://arxiv.org/abs/1708.08519
J. Zirngibl, S. Deusch, P. Sattler, J. Aulbach, G. Carle, M. Jonker. Domain Parking: Largely Present, Rarely
Considered! TMA 2022. https://tma.ifip.org/2022/wp-content/uploads/sites/11/2022/06/tma2022-
paper26.pdf
J. Zirngibl. The prevalence of domain parking. APNIC Blog, 8 November 2023.
https://blog.apnic.net/2023/11/08/the-prevalence-of-domain-parking/
W.-S. Wung, C. Kranig, E. Pauley, P. Barford, M. Crovella, J. Sommers. Squatspotting: Towards the Systematic
Measurement of Typosquatting Techniques. IFIP Networking 2025.
https://www.cs.bu.edu/faculty/crovella/paper-archive/wung-ifip-networking25-dns.pdf
V. Le Pochat, T. Van Goethem, S. Tajalizadehkhoob, M. Korczyński, W. Joosen. Tranco: A Research-Oriented
Top Sites Ranking Hardened Against Manipulation. NDSS 2019. https://www.ndss-symposium.org/ndss-
paper/tranco-a-research-oriented-top-sites-ranking-hardened-against-manipulation/
WhoisFreaks Lookalike Domain Census 2026. All measurements from WhoisFreaks WHOIS, DNS, subdomain, IP
reputation and threat-feed data. Corpus of 5,995,643 domains derived from the Tranco top 1,000, collected 10
September to 12 October 2026.

<!-- CONVERSION_METADATA: {"source": "https://github.com/jacobdjwilson/awesome-annual-security-reports", "date": "2026-12-18", "model": "gemini-3.8-flash"} -->
