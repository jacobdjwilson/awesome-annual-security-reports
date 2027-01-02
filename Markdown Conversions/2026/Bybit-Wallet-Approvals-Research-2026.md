# Ethereum Wallet Drains: Malicious Authorizations and Group Operations

**Organization:** Bybit  
**Report Title:** Wallet-Approvals-Research  
**Year:** 2026  
**Subtitle:** Bybit's in-depth exploration and analysis of the drainer ecosystem  
**Coverage:** Ethereum | January to October 2026

| Metric | Value |
| --- | --- |
| Drain transactions detected on Ethereum | 1,562 |
| Combined traced value | $14.33M |
| Drainer groups identified | 5 |
| Users protected since mid-June 2026 | 250+ |

## Table of Contents

- [Executive summary](#executive-summary)
  - [Protecting users](#protecting-users)
- [1. Introduction](#1-introduction)
- [2. What is a drainer?](#2-what-is-a-drainer)
  - [2.1 How a drainer steals assets](#21-how-a-drainer-steals-assets)
  - [2.2 How to read a drain transaction](#22-how-to-read-a-drain-transaction)
- [3. Research methodology](#3-research-methodology)
  - [3.1 Identifying the drain pattern](#31-identifying-the-drain-pattern)
  - [3.2 From detection to investigation](#32-from-detection-to-investigation)
- [4. Ethereum analysis results](#4-ethereum-analysis-results)
  - [4.1 Stolen funds and links to exchange withdrawals](#41-stolen-funds-and-links-to-exchange-withdrawals)
  - [4.2 Operational analysis](#42-operational-analysis)
    - [4.2.1 Gas management](#421-gas-management)
    - [4.2.2 Fund movement](#422-fund-movement)
    - [4.2.3 How drain transactions execute](#423-how-drain-transactions-execute)
    - [4.2.4 Contract structures](#424-contract-structures)
- [5. Conclusion](#5-conclusion)
  - [What users can do](#what-users-can-do)
  - [What Bybit is doing](#what-bybit-is-doing)
- [References](#references)
  - [Public research](#public-research)
  - [On-chain evidence](#on-chain-evidence)

---

**AT A GLANCE**

## Executive summary

| Drain transactions detected | Combined traced value | Attributed to exchange withdrawals | Transactions in the expanded dataset |
| --- | --- | --- | --- |
| 1,562 | $14.33M | $2.91M | 10,792 |

An individual drainer case showed how a seemingly routine wallet confirmation can give an attacker permission to move tokens out of a user's wallet. To help protect users' assets from similar attacks, the research built 2 AI-assisted detection programs. These programs tracked USDT approvals and Uniswap Permit2 signatures and identified 1,562 drain transactions on Ethereum from Jan 1 to Oct 31, 2026.

The two detection programs identified $14.33 million in stolen funds. Of that total, $2.91 million was linked to exchange withdrawals by tracing the victim wallets’ upstream funding.

The 1,562 detected drain transactions were expanded into a dataset of 10,792 transactions by tracing related activity, including gas funding transfers and contract deployments. Address-interaction clustering grouped the activity into 5 drainer groups with distinctive fund-movement patterns and contract types, one of which was linked to Inferno addresses documented in Check Point Research's 2025 report. The analysis revealed 3 key findings:

1. **01:** Although the technical side and affiliates work together within drainer groups and affiliates receive the larger share of the stolen funds, gas-funding analysis suggests that the technical side manages the on-chain drain workflow. This includes contract deployment, drain execution, and the distribution of stolen funds.
2. **02:** The analysis found that a publicly documented Inferno-linked address provided gas funding to addresses associated with one of the groups examined.
3. **03:** Some of the reviewed transactions used a contract’s fallback function. Checks that rely solely on function names or code similarity to known malicious contracts may miss similar asset-transfer activity.

### Protecting users

Protecting users' assets remains the primary goal. Since mid-June 2026, Bybit has helped more than 250 users avoid more than $160,000 in at-risk withdrawals. The research findings have been incorporated into the 2 programs to detect new drain transactions in real time and monitor known malicious contracts. If a wallet grants one of these contracts permission to move its tokens, Bybit will fulfill its responsibility to protect users by warning them before they confirm a withdrawal to that wallet.

---

**SECTION 01**

## 1. Introduction

> On-chain theft does not always begin with a transfer. Sometimes, it begins with a click.

When users try to connect a wallet or claim an airdrop on a fake website, what looks like a routine confirmation can hide a request for permission to move their tokens. Users can approve that request without entering a payment amount or sending any tokens themselves. An attacker can use an approval or signature to move the tokens covered by that permission.

Drain attacks are common, and any wallet can be at risk from the moment its owner grants a malicious permission, before any theft is visible on-chain. This research began with the goal of spotting that risk earlier to help protect users' assets. It examines how drainers use these permissions to steal tokens, then follows the related transactions to understand how the groups behind the attacks operate on-chain and where their funding comes from.

## 2. What is a drainer?

A drainer is a black-market service that turns wallet theft into a ready-to-use product. It typically divides the work among different participants who set up phishing sites and deploy smart contracts, forming a pipeline in which the sites trick users into granting token permissions and those permissions are then used to transfer tokens out of their wallets on-chain.

### 2.1 How a drainer steals assets

From the victim's perspective, it looks like a routine website interaction. The page asks the user to connect a wallet, claim an airdrop, or run an AML check. In the example below, the button says "Check your wallet." It opens a wallet prompt asking the user to let another address transfer any amount of their USDT. If they click Confirm based on the button alone, they may grant that permission without realizing it.

![Figure 1a. The AML Checker page labels the action "Check your wallet."]

![Figure 1b. The Ethereum wallet asks the user to let another address transfer any amount of their USDT.]

#### On-chain approval and Permit2

Figure 1b shows the wallet prompt for an on-chain token approval. If the user confirms it, the approval goes on-chain in one transaction. The tokens move in a separate transaction.

From the user's perspective, granting permission can seem as simple as clicking Confirm, whether the request is for a token approval or a Uniswap Permit2 signature. Those two requests lead to different on-chain transactions. The diagram below shows how each path works.

![Diagram comparing the On-chain approval process and the Off-chain Permit2 signature process.]

| On-chain process | On-chain approval | Off-chain Permit2 signature |
| --- | --- | --- |
| **Permission used** | A token Approval transaction from the victim grants the drainer's spender permission to move the tokens. | A usable token allowance to Uniswap Permit2 remains from earlier DEX use. A new Permit2 signature authorizes the drainer to move tokens through Permit2 within the signed limits. |
| **Execution and transaction count** | 2 on-chain transactions:<br>1. **Victim:** signs and submits the token Approval transaction.<br>2. **Drainer caller:** once the Approval is recorded on-chain, calls the spender in a separate drain transaction to transfer the tokens. | 1 drain transaction: The victim signs a Permit2 authorization off-chain. The drainer's caller submits and uses the signature and drains the tokens in the same on-chain transaction.<br><br>This requires the earlier token approval to Permit2 to remain valid. |

### 2.2 How to read a drain transaction

Both attack paths involve addresses that submit the drain transaction, contracts that execute the asset transfers, and destinations that receive the stolen assets.

Public reports commonly describe drainer services as dividing work between a technical side (called the operator in these reports) and affiliates. The technical side maintains the toolkit and execution infrastructure, while affiliates run phishing campaigns. Some services add a separate role for phishing-page operation.

The diagram below shows each role in a single drain transaction. The caller submits the transaction to the spender, and the victim's tokens move to three destinations.

![Diagram illustrating the roles in a single drain transaction: the caller submits the transaction to the spender, and the victim's tokens move to three destinations.]

The following terms describe the on-chain roles involved in drain transactions in this report:

| Role | Meaning in this report |
| --- | --- |
| **Victim** | The address from which assets are transferred |
| **Caller** | The address submitting the drain transaction, defined as `tx.from` |
| **Spender** | The address called by the transaction, defined as `tx.to` |
| **Destination** | An address that receives assets from the victim |
| **Technical side** | The destination receiving the technical share |
| **Page-operation side** | The additional destination receiving the page-operation share in a three-part split |
| **Affiliate side** | The destination receiving the affiliate share |

_Role assignment follows the verified transfer branches in each transaction. A repeated percentage alone is not used to establish address ownership or merge drainer groups._

#### Two-part and three-part splits

The following examples show how these roles appear together in a drain transaction and how the stolen assets are divided among the destinations.

The transaction's **From** field identifies the caller, and **Interacted With (To)** identifies the spender. In these two examples, the **From** address in the **ERC-20 Tokens Transferred** rows is the victim, and each **To** address is a destination.

- **EXAMPLE A — Two-part split (20%/80%)**  
  View transaction · Jan 20, 2026 (UTC+8)  
  The victim's assets are divided between the technical side and affiliate side.
- **EXAMPLE B — Three-part split (5%/15%/80%)**  
  View transaction · Feb 18, 2026 (UTC+8)  
  The victim's assets are divided between the technical side, page-operation side, and affiliate side.

![Figures 2 to 3. Left: two destinations receive the technical and affiliate shares (Example A, two-part split 20%/80%). Right: three destinations receive the technical, page-operation, and affiliate shares (Example B, three-part split 5%/15%/80%). In each example, the transfers occur within the same drain transaction.]

The revenue share varies between services. A 2025 BlockSec study found 20%/80% to be the most common operator-affiliate split in its Ethereum sample. A 2025 Check Point investigation of Inferno Drainer reported an operator share of 15% to 20%. A 2026 Recorded Future investigation of Rublevka Team documented affiliate shares of 75% to 80%. These reports provide market context for the revenue roles used here. A separate, evidence-limited link to publicly attributed Inferno infrastructure is presented in Section 4.2.2.

---

**SECTION 03**

## 3. Research methodology

Preliminary research examined known drain attack transactions and used them as the basis for developing 2 detection programs targeting different functions and tokens. The programs were then refined through repeated screening of the full dataset and manual review of exceptions to identify high-confidence drain transactions.

After the detection criteria were finalized, the programs were applied to Ethereum data from Jan 1 to Oct 31, 2026 to collect transactions that matched the criteria. These transactions form the basis for this research.

Detection starts from the following authorization signals:

- **01 — USDT Approval events:** The program monitors USDT approvals and related transfers, using USDT stablecoin activity as a focused starting point to identify and verify drain transactions and obtain reliable data.
- **02 — Uniswap Permit2 Permit events:** The program detects the on-chain use of off-chain signatures through Permit2 `permit()` calls and the resulting Permit events. These events are matched with ERC-20 `Transfer` logs in the same transaction to identify transactions for further checks.

### 3.1 Identifying the drain pattern

The study developed the following screening standard through several rounds of testing and manual review.

1. **01:** One successful transaction moves assets from a single victim address.
2. **02:** The caller (`tx.from`) and spender (`tx.to`) are different from the victim and every destination address.
3. **03:** 2 or 3 positive-value transfers move assets from the victim to distinct destinations.
4. **04:** The largest transfer represents 65% to 95% of the total amount transferred from the victim.
5. **05:** The transaction contains only the authorization and transfer events expected by the detection path.

These signals are evaluated together. Swaps, NFT activity, unrelated protocol events, and intermediate transfers are filtered out. For Approval candidates, the remaining token balance is also checked as supporting evidence. Transactions matching the pattern are sent for analyst review rather than confirmed automatically.

> **DAILY SCANNING:** The same validated criteria are used to detect new Drain transactions in real time using transaction-level evidence.

### 3.2 From detection to investigation

Confirmed drain transactions provide caller-spender-destination relationships that can be traced across historical activity. This serves two purposes:

- **01 — Finding additional drain transactions:** The study reviewed the transaction history of related addresses to look for other drain transactions.
- **02 — Operational analysis:** Transactions beyond the victim-facing drain reveal contract deployment, ETH funding, gas distribution, address preparation, and other activity supporting the operation. These records help show how the groups prepared for the thefts.

The resulting related-activity dataset provides the basis for the contract, funding, transaction, and fund-flow findings presented in Section 4.

| START | → | TRACE | → | EXPAND | → | RESULT |
| --- | --- | --- | --- | --- | --- | --- |
| Confirmed Drain transaction | → | Caller, spender and destination addresses | → | Related historical activity (preceding 90 days) | → | Related-activity dataset |

---

**SECTION 04**

## 4. Ethereum analysis results

### 4.1 Stolen funds and links to exchange withdrawals

**Detected Drain Activity on Ethereum (1 January–31 October 2026)**

| Metric | Value | Notes |
| --- | --- | --- |
| Detected token Drain transactions | 1,562 | — |
| Stolen funds in detected transactions | $14.33M | — |
| Stolen funds linked to exchange withdrawals | $2.91M | Included in total stolen funds |

**Stolen funds by detection program** *(Amounts cover detected transactions; USD millions, scale 0 to 14):*

- **USDT Approval program:** $12.95M (1,209 victim addresses · 618 spenders)
- **Uniswap Permit2 program:** $1.38M (146 victim addresses · 115 spenders)

_Current detection coverage; this chart does not estimate all Ethereum Drainer losses. Exchange withdrawals identify a funding route and do not imply exchange involvement in the attack._

![Figure 4a. Detected token drain transactions, stolen funds by detection program, and the portion linked to exchange withdrawals.]

From Jan 1 to Oct 31, 2026, the USDT Approval program identified $12.95 million in stolen funds across 1,209 victim addresses and 618 spenders. The Uniswap Permit2 program identified $1.38 million in stolen funds across 146 victim addresses and 115 spenders.

The Upstream Know Your Address (KYA) analysis traced the victim wallets’ funding back one hop and linked $2.91 million of the $14.33 million in stolen funds to exchange withdrawals. These figures cover transactions detected by the two programs. The exchange links identify upstream funding routes and do not imply exchange involvement in the attack.

### 4.2 Operational analysis

> A drain transaction records the loss. The surrounding transactions reveal the operation behind it.

Each confirmed drain transaction became an investigation starting point. Activity involving the related caller (`tx.from`), spender (`tx.to`), and destination addresses during the preceding 90 days was collected into a candidate table.

The resulting dataset contains 10,792 transactions. About 14% are detected token theft transactions. The remaining 86% cover other related activity, including ETH theft outside the scope of the token detection programs, as well as funding, deployment, contract calls, and fund transfers.

5 drainer groups were identified using the caller, spender, and destination relationships observed in confirmed drain transactions. The historical transactions linked to each group were then explored to understand its gas management, fund movement, attack methods, and contract structures.

| Transactions in the resulting dataset | Breakdown |
| --- | --- |
| 10,792 | **14%** Detected token theft transactions / **86%** Other related activity: ETH theft outside the token programs, funding, deployment, contract calls and fund transfers |

#### 5 recurring operating structures

![Figure 5. Main observed operating routes across Drainer Groups 1 to 5, covering caller funding, spender deployment, and destination gas management. The diagram summarizes each group's dominant routes. Shared services are shown as observed funding routes.]

#### 4.2.1 Gas management

Examining gas funding separately for technical and affiliate destinations reveals consistent funding links between technical destinations, callers, and related contracts, while affiliate destinations use broader funding sources without a fixed route. These differences provide evidence about how the groups' on-chain operations are organized.

The table below summarizes each group's observed destination funding, caller funding, and deployment arrangements.

| Drainer group | Technical / development destination gas | Affiliate destination gas | Caller funding | Spender deployment |
| --- | --- | --- | --- | --- |
| **Drainer Group 1** | Core-operation receiver or related infrastructure. By recipient address count, 70% received gas funding from callers or contracts and 30% from other sources. | 38.8% received gas funding from the Inferno Receiver, 15.9% from other destination addresses and 45.3% from diverse other resources | Tornado Cash | Mainly separate deployers: 68% Rabby Payment, 20% Tornado Cash, 12% others; limited caller deployment also appears |
| **Drainer Group 2** | Supplied directly by the caller | Caller-funded distribution contract or affiliate-side funding | Tornado Cash | Separate deployers: 77% Rabby Payment, 13% Tornado Cash, 10% ChangeHero |
| **Drainer Group 3** | Supplied directly by the caller | No consistent funding pattern identified | Relay.link | Caller deploys and calls the spender |
| **Drainer Group 4** | Supplied directly by the caller | No consistent funding pattern identified | NEAR Intents | Caller deploys and calls the spender |
| **Drainer Group 5** | Supplied through contract | No consistent funding pattern identified | Relay.link | Caller funds an intermediate deployer, which creates the spender |

Technical destinations have strong gas-funding links to callers and related contracts. Around 90% of identified gas funders for technical destinations were callers or related contracts (by funder count).

Affiliate destinations received gas partly from this infrastructure and partly from other sources.

_The gas-funding percentages for Drainer Group 1 are based on recipient address counts. The affiliate column lists two observed gas-funding sources._

##### Gas structure across the 5 drainer groups

Gas funding linked technical-side destinations to callers and related contracts. These links suggest that callers, spenders, and technical-side destinations operate together, with the technical side managing the on-chain workflow.

Tornado Cash and Rabby Payment recur in attack preparation. Further tracing of caller funding and spender-deployment funding reveals repeated use of Tornado Cash and Rabby Payment, alongside cross-chain routes through NEAR Intents and Relay.link. In Drainer Groups 1 to 2, Tornado Cash funds callers and also appears among deployer funding sources, while Rabby Payment commonly supplies gas to the separate wallets used to deploy spenders. Drainer Groups 3 to 5 obtain caller funding through Relay.link or NEAR Intents.

#### 4.2.2 Fund movement

Fund movement analysis explores how the 5 drainer groups move funds by examining ETH and token attack activity, gas funding, and contract deployment. It follows fund receipt, distribution, and recovery, identifies which addresses deploy and call the spender, and shows how these roles differ across groups. The table below summarizes the distinctive features of the five identified groups.

![Fund movement across Drainer Groups 1 to 5. The diagram summarizes the main observed routes for deployment, token drain, ETH receipt and settlement, and balance recovery.]

##### Fund movement by group

| Drainer group | Key finding | Observed operation |
| --- | --- | --- |
| **Drainer Group 1** | ETH management links Drainer Group 1 to Inferno Receiver. | Callers use shared ETH facilities for funding, payouts, and balance recovery. Some contracts specify Inferno Receiver as their collection target; the receiver also supplied gas to reviewed technical and affiliate destinations. |
| **Drainer Group 2** | Proxy execution is supported by a separate distribution contract for affiliate destinations. | Proxy spenders execute drain requests through implementation code. A separate distribution contract sends funds to affiliate destinations. Funding for these payouts can include drain proceeds and caller-supplied ETH used to pay gas. |
| **Drainer Group 3** | Short-lived callers consolidate remaining ETH at a shared Main Address. | Callers deploy and call spenders, and trigger ETH settlement from related contracts. Their remaining ETH is sent to the Main Address, the recurring collection address shared across reviewed execution branches. |
| **Drainer Group 4** | The caller also deploys the spender; token proceeds use a fixed 30/70 split. | The same address handles deployment and initiates the drain. The spender sends 30% of token proceeds to technical destinations and 70% to affiliates. The caller also supplies ETH to technical destinations and triggers ETH settlement. |
| **Drainer Group 5** | The caller funds a fresh deployer address for every new spender. | Deployment and drain execution use different addresses. Each caller-funded deployment wallet creates a standardized spender and returns unused ETH. The caller triggers the drain and the settlement of ETH received by the spender. |

> **ADDITIONAL OBSERVATION — Drainer Group 1's links to Inferno.** The Inferno Receiver (`0x000037bb05b2cef17c6469f4bcdb198826ce0000`) identified in Check Point Research's May 2025 report received ETH from a Drainer Group 1 caller and supplied initial gas funding to reviewed technical and affiliate destinations. Reviewed Drainer Group 1 execution code also specifies this address as an ETH collection target.
>
> Between May 2024 and May 2026, 134 Drainer Group 1 destination addresses received ETH directly from the Inferno Receiver before each address submitted its first transaction. The Ethereum transactions reviewed from 1 January to 31 October 2026 included approximately $6.68 million in transfers to these destinations.
>
> Inferno announced its shutdown in November 2023, but the report documented continued activity from early 2024 into 2025.

#### 4.2.3 How drain transactions execute

When a contract receives a call, it normally checks the function selector, the first four bytes of the request, to determine which function to run. If a matching execution path exists, the contract follows it. If no match exists, the contract may use `fallback`, an alternative path for handling the request.

The reviewed drain transactions use both routes:

**Drain through fallback: observed in Drainer Groups 1 and 2.**  
The spender handles the request through `fallback` when no matching selector is found. Depending on how the drainer implements this path, the fallback may process the instructions directly or use another contract's execution code to complete the transfers. Two arrangements were observed:

- **Drainer Group 1: fallback connects to batch execution.** The request contains instructions for multiple operations, such as transferring tokens to different destinations. The fallback connects these instructions to the execution logic configured by the drainer.

> **EXAMPLE**  
> In the reviewed Drainer Group 1 transaction, the caller submits a batch containing two token-transfer instructions. The request's outer selector, `0xcaa5c23f`, does not match a function branch in the spender, so the request enters `fallback`. In this example, the fallback passes the original request unchanged to another contract's execution code through `DELEGATECALL`, allowing the spender to borrow that code and run it in its own execution context. The code then makes two successful `transferFrom` calls to the token contract, using the victim's existing allowance to the spender. The tokens move directly from the victim to two destinations. The execution-code contract provides the logic and does not receive the tokens: the execution path and the asset path are different.

![Diagram showing the Drainer Group 1 fallback execution flow and bytecode dispatch.]

The transaction’s top-level selector is `0xcaa5c23f`. The spender’s runtime dispatcher contains no `PUSH4 0xcaa5c23f → EQ → JUMPI` branch. When none of the explicit selector branches matches, execution follows `PUSH2 0x0233 → JUMP` into the default fallback path. *(View transaction)*

- **Drainer Group 2: proxy fallback forwards to implementation code.** The spender acts as a proxy. Its fallback forwards the request to the implementation containing the execution logic. That code processes the instructions and performs token transfers in the spender's context.

**Drain through a matching selector: observed in Drainer Groups 3 to 5.**  
The request matches a defined function in the spender. That function processes the instructions and executes token transfers and revenue distribution. Different selectors and contract designs can produce similar asset-transfer and splitting behavior.

##### IMPLICATIONS FOR DETECTION

Checks based only on function names may miss suspicious activity. Transaction traces and token transfers help us see what the contract actually did.

| Method | Main difference | Implications for detection |
| --- | --- | --- |
| **Drain through fallback** | Different selectors can reach similar drain logic without matching an explicit function. | Review the transaction's behavior and token transfers for signs of theft. |
| **Drain through a matching selector** | The selector matches a function defined in the spender. | Review token transfers alongside the matched function. |

_These observations come from the transactions reviewed in this study._

#### 4.2.4 Contract structures

| Drainer group | Contract structure | Observed characteristics |
| --- | --- | --- |
| **Drainer Group 1** | Token-shaped and ordinary execution spenders | Use of ordinary execution contracts increased from May, while token-shaped spenders remained in use. |
| **Drainer Group 2** | Proxy + implementation | Custom proxy variants with changeable or fixed/preconfigured implementations. 3 of 31 reviewed spenders switched to a second implementation; one implementation was shared by 3 spenders. |
| **Drainer Group 3** | Token-shaped spenders | All 7 reviewed spenders were token-shaped. Ordinary contracts served as helpers or settlement contracts. |
| **Drainer Group 4** | Token-shaped and ordinary execution spenders | 4 token-shaped spenders reused a common template; 1 ordinary execution spender was also observed. |
| **Drainer Group 5** | Ordinary batch-execution contracts | All 216 observed deployments shared identical deployment code and runtime code. |

- **Token-shaped spender:** These contracts retain familiar token functions alongside custom execution logic.  
  _Make the malicious purpose less apparent._ The interface may resemble an ordinary token contract, while the actual drain request is handled through `fallback` or a custom execution function. A review limited to the token interface may therefore miss the asset-theft behavior.
- **Ordinary execution contract:** These contracts omit the token-style interface and focus on processing execution requests.  
  _Vary the surrounding code while preserving the attack workflow._ In variants using `fallback`, functions, interfaces, and code layouts may change while drain requests continue to reach similar execution logic. This may make checks based only on visible functions or exact bytecode matches less reliable.
- **Proxy + implementation:** The proxy is the spender address receiving the request, while the implementation provides the execution code.  
  _Reuse and update execution logic._ Different spender addresses can share one implementation. In variants that support updates, operators can replace the underlying execution code while keeping the same spender address.

---

**SECTION 05**

## 5. Conclusion

This research began with a single case in which a routine-looking wallet confirmation gave an attacker permission to move a user's tokens. The investigation expanded to 2 authorization paths, USDT Approval and Uniswap Permit2, and identified 1,562 drain transactions on Ethereum from Jan 1 to Oct 31, 2026. A wider review of 10,792 drain and related transactions identified 5 drainer groups and showed how contract deployments, gas funding, and payouts can tie individual thefts to the operations behind them.

### What users can do

1. **01 — Pause on unfamiliar websites.** Before connecting your wallet or clicking any buttons, verify that the website is legitimate through the project's official channels.
2. **02 — Check the URL for phishing reports.** Use a reputable third-party URL checker to see whether the domain has been flagged, then compare it with the address listed in the project's official channels. A URL that has not been flagged is not necessarily legitimate.
3. **03 — Check what clicking Confirm would allow.** In Section 2.1, "Check your wallet" opened a prompt asking the user to let another address spend any amount of their USDT. If that permission goes beyond what you intended to do, cancel the request. When an approval is needed, check who can spend which token and how much.

### What Bybit is doing

| Users helped to avoid at-risk withdrawals since mid-June 2026 | In at-risk withdrawals avoided |
| --- | --- |
| 250+ | $160,000+ |

Bybit now uses both detection programs to identify on-chain drains in real time while monitoring known malicious contracts to identify wallets that have granted those contracts permission to move tokens. If that permission is still active on the destination wallet, the user will receive a pop-up or email reminder explaining the risk. The reminder prompts the user to check the destination address or revoke the permission before sending funds. Since mid-June 2026, these withdrawal checks have helped more than 250 users avoid more than $160,000 in at-risk withdrawals.

These measures mark the beginning of a longer effort. Ongoing monitoring and updates to the detection programs will help more users protect their assets. Bybit is also open to sharing its database of known malicious addresses and invites anyone interested in collaborating on blockchain security to contact Bybit's Security Lab at [bybit_risk_team_ch1@bybit.com](mailto:bybit_risk_team_ch1@bybit.com).

---

**REFERENCES**

## References

### Public research

- BlockSec. _Drainer-as-a-Service: Inside Ethereum's $135M Phishing Economy_. Oct 21, 2025.
- Check Point Research. _Inferno Drainer Reloaded: Deep Dive into the Return of the Most Sophisticated Crypto Drainer_. May 7, 2025.
- Recorded Future (Insikt Group). _Rublevka Team: Anatomy of a Russian Crypto Drainer Operation_. 2026.

### On-chain evidence

- Etherscan. _Example A: Two-part split_. Figure 2, Jan 20, 2026 (UTC+8).
- Etherscan. _Example B: Three-part split_. Figure 3, Feb 18, 2026 (UTC+8).
- Etherscan. _Inferno Receiver contract_. Section 4.2.2.
- Etherscan. _Drainer Group 1 transaction_. Section 4.2.3.

<!-- CONVERSION_METADATA: {"source": "https://github.com/jacobdjwilson/awesome-annual-security-reports", "date": "2027-01-02", "model": "gemini-4-hydrogen"} -->
