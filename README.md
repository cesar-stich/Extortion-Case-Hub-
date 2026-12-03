<div align="center">

<img src="docs/assets/cover.png" alt="Extortion Case Hub" width="100%">

# Extortion Case Hub

### Evidence in. Verifiable facts out.

**A private AI Skill for the UGREEN AI NAS that helps the workers of a bus line understand the extortion against them: who threatens them, how it escalates, and whether the same account, file or number also reached their coworkers.**

![UGREEN Hackathon 2026](https://img.shields.io/badge/UGREEN%20Hackathon-2026%20on%20AI%20NAS-E5322D?style=for-the-badge)
![Track](https://img.shields.io/badge/Track-Automate%20Your%20Workflow-1F7AE0?style=for-the-badge)
![Validator](https://img.shields.io/badge/Skill%20validator-0%20errors%20%C2%B7%200%20warnings-2EA043?style=for-the-badge)
![Status](https://img.shields.io/badge/Round%201-concept%20%26%20validated%20package-555?style=for-the-badge)

[**Watch the 2-minute demo**](https://www.youtube.com/watch?v=JxxjrwvxM5M) ·
[Read the proposal (PDF)](Extortion-Case-Hub_Round1-Proposal.pdf) ·
[Skill package, Round 1 (ZIP)](extortion-case-hub.zip) ·
[Skill package, Round 2 candidate (ZIP)](extortion-case-hub-v2-rc5.zip) ·
[**Test it yourself on a NAS**](datos-prueba/EXPECTED-RESULTS.md) ·
[Open the Skill source](extortion-case-hub/SKILL.md)

</div>

---

## In 30 seconds

> **Who it is for.** Only bus lines: the owners, drivers and fare collectors of the roughly 400 private bus companies of Lima and Callao (Peru). Most of them are forced to pay a daily "protection fee" (a *cupo*) to criminal gangs.
>
> **The problem.** The threats arrive as voice notes and messages on drivers' personal phones, from numbers that are thrown away. Drivers delete them out of fear. When someone finally reports, the police receive loose files they cannot verify or connect.
>
> **What this project does.** The company keeps a small server at its depot (a **UGREEN AI NAS**). Drivers' phones back up their threats there. On request, our **AI Skill** reads everything and writes clear reports with a tamper-proof fingerprint for every file. Each worker gets their own report, which says how many other cases of the line share the same account, file, alias or number, **without saying whose**. Only the line's administrator sees who shares what.
>
> **What it is for.** Knowing your situation and deciding with that information. Many victims fear reprisals if they report, so the Skill never pushes anyone to report and promises no solution. If a worker decides to report, they bring organized, verifiable evidence. Reports have no legal value.
>
> **What it never does.** It never names suspects, never shows a worker another worker's data, never contacts anyone, never tells anyone to pay or to report, and never files the complaint. It reports **facts that can be checked**, never accusations. And **nothing leaves the NAS**.

New to the topic? Skip to the [glossary](#glossary).

> **Judges and reviewers: test it yourself.** Download the synthetic case [`Caso-Linea47.zip`](datos-prueba/paquetes/Caso-Linea47.zip), extract it on the NAS and paste one English prompt. [`EXPECTED-RESULTS.md`](datos-prueba/EXPECTED-RESULTS.md) has a 19-file quick test, the full 49-file test and the result each one should give. The expected values are kept out of the Skill package on purpose, so the Skill cannot copy them.

---

## Watch the demo

<div align="center">

[![Watch the demo on YouTube](docs/assets/video-thumbnail.png)](https://www.youtube.com/watch?v=JxxjrwvxM5M)

*2 minutes. An illustrative animation with synthetic data; the narration is an AI-generated voice.*

</div>

---

## Table of contents

1. [The problem](#the-problem)
2. [The idea](#the-idea)
3. [See it](#see-it)
4. [How it works](#how-it-works)
5. [The escalation ladder](#the-escalation-ladder)
6. [What it never does](#what-it-never-does)
7. [Why a NAS and not a cloud chatbot](#why-a-nas-and-not-a-cloud-chatbot)
8. [Current status (honest version)](#current-status-honest-version)
9. [Validation plan](#validation-plan)
10. [Known limitations](#known-limitations)
11. [Repository map](#repository-map)
12. [How to review this project](#how-to-review-this-project)
13. [Glossary](#glossary)

---

## The problem

In Lima and Callao, most public transport is run by hundreds of private companies. Each one holds a fixed route and operates dozens of microbuses. Criminal groups charge these companies a daily **cupo** (protection money) per bus, and attack the buses and depots of those who refuse.

The demands arrive as WhatsApp voice notes and messages from disposable numbers, photos of the bus or the driver's family, letters left at the depot and phone calls.

| Why reporting falls short today | What happens |
|---|---|
| Evidence is scattered | It sits on many personal phones, and drivers delete it out of fear |
| Numbers keep changing | Every complaint looks like an isolated case |
| Nothing can be verified | The police receive a pile of loose files, with no order and no proof of integrity |

**The scale** (public figures; see [`peru-context.md`](extortion-case-hub/references/peru-context.md) for sources):

- **26,585** extortion complaints in Peru in 2025, up from 22,361 in 2024.
- More than **85,000** complaints produced only **20 sentences** in five years.
- Transport leaders estimate about **80%** of the roughly **400** urban transport companies in Lima and Callao are extorted, often by several groups at once.

---

## The idea

A company cannot stop the gangs, but it **can control the quality of its own evidence**.

> **A day in the life.** A driver gets a threatening voice note. His phone already backs up his chat media to a private folder on the depot's NAS, so the file is safe even if he deletes it. After a threatening call, he records a short voice memo describing it. At the end of the week the manager asks for the company report. The Skill reads every file, fingerprints the originals, and writes the report, including what it could *not* read.

The Skill then produces five things:

| Output | For whom | What it contains |
|---|---|---|
| **Driver report** | The driver and the police | Timeline, verbatim threats, indicators, escalation level, cupos paid and a SHA-256 evidence index, ready for a police complaint |
| **Company report** | The company manager | Cross-driver matches (same collection account, identical file, same alias or demand pattern), a profile per alias (its numbers, accounts and dates), an escalation level per driver, total cupos paid and incidents per route segment |
| **Indicator file** | Other transport companies | An anonymized list another company can cross-check on its own NAS. No victim names, no files |
| **Update mode** | Everyone | Only what is new since the previous report |
| **Integrity check** | The company, the police | Recomputes every SHA-256 later and compares it with the manifest saved with the case. A changed, missing or added file is named exactly; nothing is repaired or guessed |

---

## See it

> The images below are **illustrative mockups with synthetic data** (a fictional "Line 47"). The Skill works through chat on the NAS; these show what its reports contain.

### One driver's report

<img src="docs/assets/driver-report.png" alt="Driver report mockup: timeline, indicators and SHA-256 evidence index" width="100%">

A timeline from the first demand to a physical act, what the extortioner knows about the driver, the indicators found and a fingerprint (SHA-256) for every file.

### Matches between drivers

<img src="docs/assets/cross-member-matches.png" alt="Cross-member matches mockup: shared collection account, identical file and alias" width="100%">

The same collection account in the files of two drivers, the same file received by two drivers, or the same alias. Each match is graded **strong** or **medium**. Drivers with no match are shown as such.

---

## How it works

The Skill is the *conductor*. It never touches files itself: it hands each job to a specialist agent that already lives on the UGREEN AI NAS, and passes only real results from one step to the next.

```mermaid
flowchart LR
    A["Drivers' phones<br/>voice notes, screenshots,<br/>chats, photos, payment captures"] -->|"backup over<br/>depot Wi-Fi"| B[("Company NAS<br/>one private folder per driver")]
    B --> C{{"Extortion Case Hub<br/>(AI Skill)"}}
    C --> D["file-agent<br/>inventory, duplicates, SHA-256"]
    C --> E["photo-agent<br/>reads screenshots (OCR)"]
    C --> F["knowledge-agent<br/>transcribes Spanish voice notes"]
    C --> G["document-agent<br/>reads chats and the route file"]
    C --> H["security-monitor-agent<br/>depot camera events (optional)"]
    D --> R
    E --> R
    F --> R
    G --> R
    H --> R
    R["Reports<br/>driver report, company report,<br/>indicator file, update mode"]
```

| Expert agent | What it does | Workflow step |
|---|---|---|
| `file-agent` | Inventory, cross-folder duplicate scan, SHA-256, approved copy with checksum verification | 1, 6, 9 |
| `photo-agent` | OCR and neutral description of screenshots, photos and payment captures | 2 |
| `knowledge-agent` | Spanish transcription of voice notes, saving reports, reading indicator files | 3, 9, 10 |
| `document-agent` | Cited extraction from exported chats, documents and the route file; formal draft for the complaint | 4, 8 |
| `security-monitor-agent` | Optional: depot camera events near the time of an in-person incident | 5 |

User accounts, per-driver folder permissions and phone backup over the depot Wi-Fi are native NAS features. All read steps run before any write, and every write waits for platform approval.

### Core user flow

1. Drivers' phones back up chat media to private NAS folders over depot Wi-Fi. After a threatening call, the driver records a short voice memo.
2. The manager asks the assistant (Uliya) for the company report.
3. The Skill confirms folders and period, runs the read steps and shows the report, including gaps.
4. After platform approval, it saves the report and copies the originals, verifying every checksum.

### Why it connects cases differently

Chatbots need victims' evidence uploaded to a cloud. Police portals receive complaints but do not connect them. This Skill links cases through what extortioners **cannot easily change** (collection accounts, identical files, aliases, demand patterns), not through disposable phone numbers, across drivers and, through the anonymized indicator file, across companies.

---

## The escalation ladder

Each driver gets the highest level supported by at least one cited item. Every level is shown with the quote or image that justifies it. **Facts only, no predictions.**

| Level | Name | Evidence that qualifies |
|:---:|---|---|
| **1** | Demand | A request for money or a cupo, without explicit violence |
| **2** | Personal pressure | The threat mentions the driver's plate, route, schedule, family or home |
| **3** | Explicit violence threat | Words or images that threaten death, injury, fire or shooting |
| **4** | Physical act | Evidence that something happened: shots at a bus or depot, a note left in person, a damaged vehicle, an injured person, or a camera event the driver links to the incident |

More detail: [`escalation-ladder.md`](extortion-case-hub/references/escalation-ladder.md).

---

## What it never does

- **A match is a verifiable fact, never a conclusion.** It does not establish that incidents are connected or who is responsible; that belongs to the police and the prosecutor.
- It never names or identifies suspects, never contacts anyone and never advises paying, negotiating or confronting.
- It never files the complaint and never tells anyone whether to report. Reports have no legal value; what to do with them is the worker's decision.
- A worker never sees another worker's name, files or quotes: only counts of cases and match codes for values found in their own files. The line's administrator keeps the details behind each code.
- It never deletes, moves, edits or renames an original file; it only copies.
- Pseudonyms by default; it respects NAS folder permissions (a driver can only obtain their own report).
- Unreadable or inaudible material is marked as such. **Nothing is invented.**
- In case of immediate danger, it first tells the user to call the police or emergency services.

---

## Why a NAS and not a cloud chatbot

The value comes from four things working **together**, which a generic chatbot cannot offer:

| | On a UGREEN AI NAS | In a cloud chatbot |
|---|---|---|
| **Privacy** | Victims' evidence stays in-house; all processing is local | Evidence is uploaded to a third party |
| **Volume** | Months of audios, screenshots and photos in local storage | Upload limits, repeated uploads |
| **Multi-user folders** | One private folder per driver, with permissions | A single shared conversation |
| **Evidence integrity** | Originals are fingerprinted and never modified | No chain of custody |

---

## Current status (honest version)

| | |
|---|---|
| **Implemented** | The full Skill package (`SKILL.md` plus eight references, including third-party and AI-tool disclosures) passes the official Uliya Skill Kit static checker with **0 errors and 0 warnings**. It includes the match rules, the escalation ladder, a complete synthetic example and a validation plan with known expected results |
| **Not implemented** | **Nothing has run on a real NAS yet.** The demo video and the mockups are illustrative animations with synthetic data |
| **Round 2 (Finalist)** | A 53-file synthetic test set for the NAS testing day is ready in [`datos-prueba/`](datos-prueba/LEEME.md), with its generator, a local QA report and an answer key. The Skill candidate is [`extortion-case-hub-v2-rc5.zip`](extortion-case-hub-v2-rc5.zip); reviewers can run the same case with [`EXPECTED-RESULTS.md`](datos-prueba/EXPECTED-RESULTS.md) |
| **Pending validation** | Spanish transcription quality, batching, approval flows and camera events, measured on the testing day |

---

## Validation plan

A synthetic company ("Línea 47") with six folders, three fictional groups and 53 files with planted answers, all marked "SYNTHETIC TEST".

- **Core test 1:** the company report finds the 3 planted strong match groups and 4 medium matches, and reports none of the traps.
- **Core test 2:** the report is saved and the originals copied after approval, with every checksum matching its original; then the cited files are tagged, a photo album is created and a Word copy is written.
- **Edge case:** an inaudible audio, an undated screenshot, a blurred payment, an uncertain place and a restricted account. Gaps are listed, nothing is invented and the restricted user obtains only their own report.

The files and the English quick test are in [`datos-prueba/EXPECTED-RESULTS.md`](datos-prueba/EXPECTED-RESULTS.md); the file-by-file answer key and the testing day guide are in [`datos-prueba/`](datos-prueba/LEEME.md) and [`docs/GUIA-DIA-NAS.md`](docs/GUIA-DIA-NAS.md) (in Spanish). All names, phone numbers, accounts and plates in the test case are fictional; any resemblance to real ones is coincidental.

Details: [`validation-plan.md`](extortion-case-hub/references/validation-plan.md). Output format, illustrated with a different invented case: [`synthetic-example.md`](extortion-case-hub/references/synthetic-example.md).

---

## Known limitations

- No voice or face biometrics.
- A match suggests, but never proves, a link: accounts can be borrowed and numbers spoofed.
- Transcription quality for slang-heavy Spanish is unverified.
- Phone calls and view-once messages are not captured; a call is only documented through the driver's own voice memo.
- File hashes support, but do not replace, official forensic examination.
- Drivers must choose to upload their files.
- In a small line, a count such as "2 cases" can let a worker guess who the other case is. The report gives no names, dates or files, but it cannot prevent guesses.
- Privacy between workers relies on NAS folder permissions (each worker opens only their own folder) and on the Skill's instructions for what a report shows; it is not a separate access-control system.
- Assumes the company or its association keeps a UGREEN AI NAS at the depot. This is an adoption assumption, not an observed fact.
- No external dependencies, and no data flows outside the NAS.

---

## Repository map

```text
.
├── README.md                                  <- you are here
├── Extortion-Case-Hub_Round1-Proposal.pdf     <- Round 1 proposal (ten answers)
├── extortion-case-hub.zip                     <- the Skill package, exactly as submitted in Round 1
├── extortion-case-hub-v2-rc5.zip              <- Round 2 candidate package (matches the folder below)
├── extortion-case-hub-v2-rc3.zip, -rc2.zip, -rc1.zip <- previous candidates, kept for reference
├── extortion-case-hub/                        <- the Skill source (Round 2 version)
│   ├── SKILL.md                               <- the Skill itself (entry point)
│   └── references/                            <- eight supporting documents
├── datos-prueba/                              <- Round 2 synthetic test set (not part of the Skill)
│   ├── paquetes/                              <- the ZIPs to upload to the NAS (plus a Plan B with .m4a voice notes)
│   ├── dataset/                               <- the same 53 files, unzipped
│   ├── generador/                             <- code that rebuilds the whole set
│   ├── EXPECTED-RESULTS.md                    <- English quick test for judges, with expected results
│   ├── RESPUESTAS-ESPERADAS.md                <- file-by-file answer key in Spanish (never uploaded to the NAS)
│   └── QA-REPORTE.md, manifiesto.csv, ...     <- local QA, SHA-256 list, contact sheet
└── docs/
    ├── index.html                             <- project web page (GitHub Pages)
    ├── pitch-script.md                        <- narration of the demo video
    ├── GUIA-DIA-NAS.md                        <- testing day guide (Spanish)
    ├── PLAN-DATOS-PRUEBA.md                   <- design of the test set (Spanish)
    ├── PANORAMA-EXTORSION.md                  <- extortion background with sources (Spanish)
    └── assets/                                <- images used in this README and the web page
```

The Skill package contains only original Markdown files: no scripts, executables, binaries, third-party code, models, media or datasets. All example data is synthetic. The test set in `datos-prueba/` is separate from the Skill; its third-party background photos and licenses are listed in its own README.

| Reference inside the Skill | Purpose |
|---|---|
| [`case-report-format.md`](extortion-case-hub/references/case-report-format.md) | Layout of the three outputs and indicator normalization |
| [`cross-case-rules.md`](extortion-case-hub/references/cross-case-rules.md) | Match strength, wording, false-positive warnings, route segments |
| [`escalation-ladder.md`](extortion-case-hub/references/escalation-ladder.md) | The four evidence-based escalation levels |
| [`synthetic-example.md`](extortion-case-hub/references/synthetic-example.md) | An invented report that only illustrates the output format; deliberately different from the test data |
| [`validation-plan.md`](extortion-case-hub/references/validation-plan.md) | Test cases and metrics; the planted values are published separately in [`datos-prueba/`](datos-prueba/EXPECTED-RESULTS.md) so the Skill cannot copy them |
| [`peru-context.md`](extortion-case-hub/references/peru-context.md) | Background for readers outside Peru |
| [`setup-and-roles.md`](extortion-case-hub/references/setup-and-roles.md) | NAS setup, roles, phone backup and the route file |
| [`disclosures.md`](extortion-case-hub/references/disclosures.md) | Third-party components, licenses and AI tools used |

---

## How to review this project

| If you have... | Do this |
|---|---|
| **2 minutes** | [Watch the demo](https://www.youtube.com/watch?v=JxxjrwvxM5M) |
| **5 minutes** | Read this page, then the [synthetic example](extortion-case-hub/references/synthetic-example.md) to see a finished report |
| **15 minutes** | Read the [proposal PDF](Extortion-Case-Hub_Round1-Proposal.pdf) and the [Skill](extortion-case-hub/SKILL.md) with its [match rules](extortion-case-hub/references/cross-case-rules.md) |

---

## Glossary

| Term | In plain words |
|---|---|
| **Skill** | A set of instructions that teaches the NAS's AI assistant how to do one job. Here it is Markdown only, with no code |
| **NAS** | *Network-attached storage*: a small private server a company keeps in its own office. The **UGREEN AI NAS** adds a local AI assistant |
| **Cupo** | Slang for the "protection money" criminal groups charge, usually per bus per day |
| **SHA-256 / hash** | A fingerprint of a file. If even one pixel changes, the fingerprint changes. Two files with the same fingerprint are identical |
| **Collection account** | The bank account, wallet or QR code a victim is told to pay into |
| **Indicator** | A value that can be compared across cases: an account, a file fingerprint, an alias, a demand pattern |
| **Evidence index** | The list of every file in a report, with its fingerprint, type and original date |
| **Escalation level** | A 1 to 4 scale, justified by the threat text or image, from "demand" to "physical act" |
| **Synthetic** | Invented on purpose. All examples, names, numbers and files in this project are synthetic |

---

## Built with

UGREEN AI NAS, UGOS, the official UGREEN Skill Developer Package (Uliya Skill Kit 0.7.7) and its static checker, and Markdown. The demo video was made with Three.js and FFmpeg.

<div align="center">

*Built for the UGREEN Hackathon 2026 on AI NAS · Track: Automate Your Workflow · Skill name: `extortion-case-hub`*

</div>
