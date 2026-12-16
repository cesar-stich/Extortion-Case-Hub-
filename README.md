<div align="center">

<img src="docs/assets/cover.png" alt="Extortion Case Hub" width="100%">

# Extortion Case Hub

### Evidence in. Verifiable facts out.

**A private AI Skill for the UGREEN AI NAS that helps the workers of a bus line understand the extortion against them: who threatens them, how it escalates, and whether the same account, file or number also reached their coworkers.**

![UGREEN Hackathon 2026](https://img.shields.io/badge/UGREEN%20Hackathon-2026%20on%20AI%20NAS-E5322D?style=for-the-badge)
![Track](https://img.shields.io/badge/Track-Automate%20Your%20Workflow-1F7AE0?style=for-the-badge)
![Round 2](https://img.shields.io/badge/Round%202%20finalist-tested%20on%20a%20real%20NAS-2EA043?style=for-the-badge)
![Validator](https://img.shields.io/badge/Skill%20checker-0%20errors%20%C2%B7%200%20warnings-2EA043?style=for-the-badge)

[**Start here: the guided tour**](docs/README.md) ·
[**What happened on the real NAS**](nas-validation/README.md) ·
[Concept video (Round 1)](https://www.youtube.com/watch?v=JxxjrwvxM5M) ·
[Delivered Skill, `extorsion-case` 1.0.8](release/README.md) ·
[Test it yourself](docs/12-install-test-remove.md)

</div>

---

## In 30 seconds

> **Who it is for.** The private bus companies of Lima and Callao (Peru): hundreds of them. According to the transport authority (ATU) there are 333 companies, 448 routes and more than 22,000 vehicles, and a guild says that **all** of its companies are extorted. Criminal groups force them to pay a daily "protection fee" (a *cupo*).
>
> **The problem.** The threats arrive as voice notes and messages on drivers' personal phones, from numbers that are thrown away. Drivers delete them out of fear. When someone finally reports, the police receive loose files they cannot verify or connect to the other victims. Officially, about **80 %** of crime victims in Lima and Callao never report.
>
> **What this project does.** The company keeps a small server at its depot (a **UGREEN AI NAS**). Drivers' phones back up their threats there. On request, our **AI Skill** reads everything, one person at a time, and writes a report with a tamper-evident fingerprint for every file. Then it crosses the reports to show which people received *the same* threat, account or file.
>
> **What it never does.** It only produces a **report**. It never investigates, accuses, names suspects, contacts anyone, tells anyone to pay, or files the complaint. A match is a **shared fact, never proof** of who did it. It writes nothing without the person's approval, and the Skill sends nothing outside the NAS.

New to the topic? Skip to the [glossary](docs/14-faq-and-glossary.md).

### And on a real NAS? (12 December 2026)

We ran the delivered Skill, **`extorsion-case` 1.0.8**, on a real UGREEN AI NAS with a synthetic six-person bus line ("Línea 47", 48 evidence files). The answer sheet was never uploaded to the NAS.

| What we measured | Result |
|---|---|
| File fingerprints (SHA-256) | **48 of 48 correct** |
| Total paid by the line | **S/ 5,420 exact** |
| Time for the company report | about **15 to 17 minutes**, from one sentence |
| Strong matches that only exist across folders | **3 of 4 found**: the same account for three people, the same photo for two, the same audio for two |
| Escalation levels | **5 of 6 correct** |
| Writes without approval | **none**: the NAS asked every time, and a denied write saved nothing |
| **What failed** | It **did not analyse videos** (so the identical video of two drivers was missed), assigned **one wrong escalation level**, attached **one alias to the wrong people**, and **could not save the company report** as a file. The driver cards were saved |
| Transcription | The test NAS's transcriber has **no Spanish**, so the voice notes of the test were regenerated in English |

<img src="docs/assets/evidence-wall.jpg" alt="Wall with the 48 synthetic evidence files of the test case, one row per person" width="100%">

<sub>The 48 pieces of evidence of the simulated case, one row per person. Everything is synthetic. [See each person's folder as it looks on the NAS →](docs/04-evidence-gallery.md)</sub>

> **Test it yourself.** Extract [`datos-prueba/nas-day-english/Caso-Linea47.zip`](datos-prueba/nas-day-english/) on a NAS, install the Skill and paste one prompt. [Step-by-step](docs/12-install-test-remove.md) and [expected results](datos-prueba/nas-day-english/EXPECTED-RESULTS.md). The expected values are kept out of the Skill package on purpose, so every result has to come from reading the files.

---

## The guided tour

| | Page | What you will find |
|---|---|---|
| 1 | [The problem](docs/01-the-problem.md) | Extortion of public transport in Lima and Callao, with sourced figures |
| 2 | [What the Skill does, and never does](docs/02-what-the-skill-does.md) | The two reports, the match rules, the escalation ladder, version history |
| 3 | [The simulated case](docs/03-the-simulated-case.md) | "Línea 47": the cast, the route, three weeks day by day, what was planted and why |
| 4 | [The evidence gallery](docs/04-evidence-gallery.md) | All 48 files, person by person, and how the folders look on the NAS |
| 5 | [Which NAS features it uses](docs/05-how-it-uses-the-nas.md) | Each capability, how the Skill uses it, the proof, and what it does **not** use |
| 6 | [The run on the real NAS](docs/06-the-run-on-the-nas.md) | Step by step, with the pictures and the timing |
| 7 | [Results: expected vs obtained](docs/07-results-expected-vs-obtained.md) | Per person, per scenario, and the 22-point company-report checklist |
| 8 | [What the people share](docs/08-what-people-share.md) | The similarities between drivers: account, photo, audio, video, alias, phone |
| 9 | [Promised vs delivered](docs/09-promised-vs-delivered.md) | What the project said it would do, and what the NAS showed |
| 10 | [Limits, failures and fixes](docs/10-limits-failures-and-fixes.md) | What went wrong, why, and what to change |
| 11 | [Safety, privacy and misuse](docs/11-safety-privacy-and-misuse.md) | How harm is limited, and where the limits are |
| 12 | [Install, test, remove](docs/12-install-test-remove.md) | Reproduce it on your own NAS and take it away again |
| 13 | [Credits and licences](docs/13-credits-and-licenses.md) | Every third-party material, its source and licence |
| 14 | [FAQ and glossary](docs/14-faq-and-glossary.md) | Short answers and local terms (*cupo*, *cobrador*, *paradero*) |
| 15 | [**The saved cards**](docs/15-the-saved-cards.md) | The nine files the NAS saved, downloaded and audited against the real evidence |

---

## The problem

In Lima and Callao, most public transport is run by hundreds of private companies. Each one holds a fixed route and operates dozens of vehicles. Criminal groups charge these companies a daily **cupo** (protection money) per vehicle, and attack the vehicles and depots of those who refuse.

| Why reporting falls short today | What happens |
|---|---|
| Evidence is scattered | It sits on many personal phones, and drivers delete it out of fear |
| Numbers keep changing | Every complaint looks like an isolated case |
| Nothing can be verified | The police receive a pile of loose files, with no order and no proof of integrity |

**The scale** (details and sources in [the problem](docs/01-the-problem.md)):

- Officially, about **80 %** of crime victims in Lima and Callao do **not** report (19.8 % do): INEI, October 2026. Half of those in Lima who do not report call it "a waste of time".
- **26,585** extortion complaints in 2025, up from 22,361 in 2024 (head of INEI, via Exitosa).
- About **85,000** complaints between 2020 and 2025 led to **1,470 sentenced people (about 1.7 %)** (analysis reported by Infobae, October 2025).
- **164 attacks, 93 transport workers killed and 124 injured** between 1 January and 27 October 2026 (Public Ministry figures via HBA Noticias and Panamericana).
- **333 companies, 448 routes and more than 22,000 vehicles** (ATU, via *El Peruano*). A transport guild says **100 %** of its companies are extorted (RPP, 2026): a statement by the people affected, not a measurement.

---

## The idea

A company cannot stop the gangs, but it **can control the quality of its own evidence**.

> **A day in the life.** A driver gets a threatening voice note. His phone already backs up its chat media to a private folder on the depot's NAS, so the file is safe even if he deletes it. At the end of the week the manager asks the NAS assistant for the company report. The Skill reads each person's folder, one at a time, seals each file with a fingerprint, and then crosses the cards: *the same account appears in three folders; the same photo reached two drivers.* The manager reads it, decides what to hand to the police, and approves the save.

What the Skill produces, and which version does it:

| Output | For whom | What it contains | In `extorsion-case` 1.0.8? |
|---|---|---|:---:|
| **Driver report** (a *card*) | The driver and the police | Level, cupos paid, accounts, numbers, aliases, verbatim threats and an evidence table with a SHA-256 per file | ✅ tested |
| **Company report** | The company manager | Cross-person matches, an escalation level per person, total cupos paid, places, gaps, pseudonyms | ✅ tested |
| **Indicator file** | Other transport companies | An anonymised list another company can cross-check on its own NAS | design only |
| **Update mode** | Everyone | Only what is new since the previous report | design only |
| **Integrity check** | The company, the police | Recomputes every SHA-256 later and compares it with the manifest saved with the case | design only |

---

## See it

### The case, the route and the three weeks

<img src="docs/assets/diagrams/route-map.svg" alt="Map of the fictional route with 20 stops and the places where incidents were planted" width="100%">

<img src="docs/assets/diagrams/timeline-9-29-nov.png" alt="Timeline of escalation levels per person from 9 to 29 November 2026" width="100%">

### On the NAS

<table>
<tr>
<td width="50%"><img src="docs/assets/nas/files-04-B-top.png" alt="A person's folder on the NAS with photos, a chat, receipts and voice notes as thumbnails"><br><sub>One person's folder in the NAS Files app.</sub></td>
<td width="50%"><img src="docs/assets/nas/uliya-driver-02-checksum-tool.png" alt="The NAS assistant computing one SHA-256 per file with the checksum tool"><br><sub>The NAS's checksum tool computes one SHA-256 per file.</sub></td>
</tr>
<tr>
<td width="50%"><img src="docs/assets/nas/uliya-company-03-account-match.png" alt="Company report: the same account appears in three folders"><br><sub>A strong match: the same account in three folders.</sub></td>
<td width="50%"><img src="docs/assets/nas/uliya-company-07-total-police.png" alt="Company report: total paid and the section of facts for the police"><br><sub>Total paid, facts for the police, and the question that asks to save.</sub></td>
</tr>
</table>

<img src="nas-validation/media/02-company-report.gif" alt="Animation of the company report being built from six driver cards" width="100%">

### What the people share

<img src="docs/assets/diagrams/network-found.svg" alt="Network of what the Skill reported: green ticks for items found, a red cross for the missed video, an amber mark for the alias attached to the wrong people" width="100%">

[Expected vs obtained, with the full checklist →](docs/07-results-expected-vs-obtained.md)

### Design mockups (illustrative)

These two images are **illustrative mockups with synthetic data** of what the reports contain; the real output on the NAS is chat text, shown above.

<table>
<tr>
<td width="50%"><img src="docs/assets/driver-report.png" alt="Driver report mockup: timeline, indicators and SHA-256 evidence index"></td>
<td width="50%"><img src="docs/assets/cross-member-matches.png" alt="Cross-member matches mockup: shared collection account, identical file and alias"></td>
</tr>
</table>

### Concept video (Round 1)

<div align="center">

[![Watch the concept video on YouTube](docs/assets/video-thumbnail.png)](https://www.youtube.com/watch?v=JxxjrwvxM5M)

*2 minutes. An illustrative animation with synthetic data from Round 1; the narration is an AI-generated voice.*

**Final demo video, running on the real NAS:** link pending publication on YouTube. It will be added here.

</div>

---

## How it works

The Skill is the *conductor*. It never touches files itself: it hands each job to an expert that already lives on the UGREEN AI NAS, and passes only real results from one step to the next. In the delivered version it works **one person at a time**, then joins the saved cards.

```mermaid
flowchart LR
    A["People's phones<br/>voice notes, screenshots,<br/>chats, photos, payment captures"] -->|"backup over<br/>depot Wi-Fi"| B[("Company NAS<br/>one private folder per person")]
    B --> C{{"extorsion-case<br/>(AI Skill)"}}
    C --> D["file-agent<br/>list files, SHA-256 with the checksum tool"]
    C --> E["photo-agent<br/>reads screenshots (OCR), describes photos"]
    C --> F["knowledge-agent<br/>transcribes voice notes in a stated language"]
    C --> G["document-agent<br/>reads chats, the PDF minutes and the saved cards"]
    C -.-> H["security-monitor-agent<br/>cameras: only if the company has them"]
    D --> R
    E --> R
    F --> R
    G --> R
    R["Driver card per person (saved after approval)<br/>then one company report"]
```

| NAS expert | What the Skill asks of it | Seen working on the real NAS? |
|---|---|---|
| `file-agent` | List a folder with full paths, find the saved cards, SHA-256 of every file | ✅ 48 of 48 correct |
| `photo-agent` | OCR of screenshots and payment captures, description of photos | ✅ with mixed accuracy |
| `knowledge-agent` | Transcription of one voice note at a time, saving a note | ⚠️ no Spanish on the test NAS; saving was unreliable |
| `document-agent` | Chats, the PDF minutes, the saved cards | ✅ |
| `security-monitor-agent` | Camera events near an in-person incident | ➖ no cameras in the test case |

User accounts, per-person folder permissions and phone backup are native NAS features. The full list of NAS capabilities, with proof and an honest status for each, is in [Which NAS features it uses](docs/05-how-it-uses-the-nas.md).

### Why it connects cases differently

Chatbots need victims' evidence uploaded to a cloud. Police portals receive complaints but do not connect them. This Skill links cases through what extortioners **cannot easily change** (collection accounts, identical files, aliases, demand patterns), not through disposable phone numbers, across people.

---

## Two names, one project

| | `extorsion-case` **1.0.8** | **v2 design** (`extortion-case-hub/`) |
|---|---|---|
| Where | SkillHub; package and unpacked files in [`release/`](release/README.md) | [`extortion-case-hub/`](extortion-case-hub/SKILL.md) (its candidate packages are the `extortion-case-hub-v2-rc*.zip` files; the folder matches `rc4`) |
| What | **Delivered.** One person per request, a card per person, then a company report. Reduced and adapted to what the NAS tested well | **The full design**: six modes and twelve steps, with an indicator file, comparison with another company, a sealed copy of the originals and an integrity re-check |
| Tested on the real NAS | Yes, 11 and 12 December 2026 | Only the parts shared with 1.0.8 |
| Static check | `static-pass`, 0 errors, 0 warnings | `static-pass`, 0 errors, 0 warnings |

`static-pass` is a **local static validation only**; it does not prove that a Skill is installed or works. The real-NAS run is the evidence for that.

---

## The escalation ladder

Each person gets the highest level supported by at least one cited item. Every level is shown with the quote or image that justifies it. **Facts only, no predictions.**

<img src="docs/assets/diagrams/escalation-ladder.svg" alt="Four steps: 1 demand, 2 personal pressure, 3 explicit threat, 4 physical act" width="100%">

| Level | Name | Evidence that qualifies |
|:---:|---|---|
| **1** | Demand | A request for money or a cupo, without explicit violence |
| **2** | Personal pressure | The threat mentions the person's plate, route, schedule, family or home |
| **3** | Explicit violence threat | Words or images that threaten death, injury, fire or shooting |
| **4** | Physical act | Evidence that something happened: shots at a bus or depot, a note left in person, a damaged vehicle, an injured person, or a camera event the person links to the incident |

More detail: [`escalation-ladder.md`](extortion-case-hub/references/escalation-ladder.md).

---

## What it never does

- **A match is a verifiable fact, never a conclusion.** It does not establish that incidents are connected or who is responsible; that belongs to the police and the prosecutor.
- It never names or identifies suspects, never contacts anyone and never advises paying, negotiating or confronting.
- It never files the complaint.
- It never deletes, moves, edits or renames an original file.
- Pseudonyms in the company report; it respects NAS folder permissions (a person can only obtain their own report).
- Unreadable or inaudible material is marked as such. (On the real NAS the card of person E counted a deliberately inaudible voice note as read and listed no gap: that is a failure, see [the saved cards](docs/15-the-saved-cards.md).)
- In case of immediate danger, it first tells the user to call the police or emergency services.

---

## Why a NAS and not a cloud chatbot

| | On a UGREEN AI NAS | In a cloud chatbot |
|---|---|---|
| **Privacy** | Victims' evidence stays in-house; the Skill sends nothing outside | Evidence is uploaded to a third party |
| **Volume** | Months of audios, screenshots and photos in local storage | Upload limits, repeated uploads |
| **Folders and permissions** | One private folder per person, with the NAS permissions the company already set | A single shared conversation |
| **Evidence integrity** | Fingerprints computed by a checksum tool on the files themselves; originals never modified | A model tends to guess hashes (ours did, before we forced the tool) |
| **Writes** | Every write waits for the person's approval | Writes wherever it likes |

---

## Current status (honest version)

| | |
|---|---|
| **Delivered** | `extorsion-case` 1.0.8 on SkillHub; ZIP and unpacked files in [`release/`](release/README.md). Passes the official static checker with 0 errors and 0 warnings |
| **Tested on a real NAS** | 11 and 12 December 2026, with a synthetic six-person bus line. 48 of 48 fingerprints correct; S/ 5,420 exact; 3 of 4 strong matches; 5 of 6 levels; no write without approval. [Results](docs/07-results-expected-vs-obtained.md) |
| **Failed or incomplete** | No video analysis; one wrong escalation level; one alias attached to the wrong people; **the company report could not be saved**; an inaudible voice note was counted as read, with no gap; five of six cards printed a name or a plate; two of the nine saved files were not cards. [The saved cards](docs/15-the-saved-cards.md) · [Limits and fixes](docs/10-limits-failures-and-fixes.md) |
| **Not tested** | Update mode, indicator export, comparison with another company, integrity re-check, sealed copies, tags, album and Word copy, cameras, and the permission split between a member and the administrator (one account was used) |
| **Not available on the test NAS** | Spanish transcription. The voice notes were regenerated in English for the test |
| **Next** | Fix the saving step; compare fingerprints of every file type across cards; treat low-confidence transcriptions as gaps; test with two real accounts; a pilot with a real company, with consent and legal guidance |

---

## Test it yourself

| | |
|---|---|
| **The case** | [`datos-prueba/nas-day-english/Caso-Linea47.zip`](datos-prueba/nas-day-english/): the exact build run on the real NAS (English voice notes). The original Spanish set is in [`datos-prueba/paquetes/`](datos-prueba/paquetes/) |
| **The prompts** | In [install, test, remove](docs/12-install-test-remove.md) |
| **The answers** | [`EXPECTED-RESULTS.md`](datos-prueba/nas-day-english/EXPECTED-RESULTS.md) (English) and the file-by-file key in Spanish. **Never upload them to the NAS** |
| **Our run** | [`nas-validation/`](nas-validation/README.md) and [file by file](nas-validation/PER-FILE-RESULTS.md) |

All names, phone numbers, accounts and plates in the test case are fictional; any resemblance to real ones is coincidental.

---

## Known limitations

- No voice or face biometrics.
- A match suggests, but never proves, a link: accounts can be borrowed and numbers spoofed.
- The model of the NAS sometimes misreads or invents, especially with many files at once; that is why the delivered version works one file and one person at a time.
- Slow: about 18 to 35 minutes per person and 15 to 17 minutes for the company report.
- Phone calls and view-once messages are not captured; a call is only documented through the driver's own voice memo.
- File hashes support, but do not replace, official forensic examination.
- People must choose to back up their files, and a company must keep a UGREEN AI NAS at its depot. That is an adoption assumption, not an observed fact.
- Tested only with synthetic data, on purpose.

---

## Repository map

```text
.
├── README.md                                  <- you are here
├── docs/                                      <- the guided tour: 15 pages, start at docs/README.md
│   ├── assets/                                <- evidence tiles, NAS screenshots, diagrams, charts
│   └── index.html, pitch-script.md, ...       <- project web page, concept-video script, Spanish notes
├── release/                                   <- the delivered Skill, extorsion-case 1.0.8 (ZIP + unpacked)
├── nas-validation/                            <- the real-NAS run: report, per-file results, animations
│   └── outputs/                               <- the nine files the NAS saved in Informes, unedited
├── extortion-case-hub/                        <- the v2 design of the Skill (source)
│   ├── SKILL.md
│   └── references/                            <- eight supporting documents
├── extortion-case-hub.zip                     <- the package submitted in Round 1
├── extortion-case-hub-v2-rc1 ... rc4.zip      <- Round 2 candidates (the folder above matches rc4)
├── Extortion-Case-Hub_Round1-Proposal.pdf     <- Round 1 proposal
├── datos-prueba/                              <- the synthetic test set (not part of the Skill)
│   ├── nas-day-english/                       <- the exact build run on the real NAS, with its answer key
│   ├── paquetes/                              <- the original Spanish set (plus a Plan B with .m4a)
│   ├── dataset/                               <- the same files, unzipped
│   ├── generador/                             <- code that rebuilds the set
│   └── QA-REPORTE.md, manifiesto.csv, ...     <- local QA, SHA-256 list, contact sheet
├── tools/uliya-skill-kit/                     <- the official checker, unmodified (not part of the package)
└── scripts/check-skill.sh                     <- runs the checker on the Skill source
```

The Skill package contains only original Markdown files: no scripts, executables, binaries, third-party code, models, media or datasets. All example data is synthetic. The test set in `datos-prueba/` is separate from the Skill; its third-party background photos and licences are listed in [credits and licences](docs/13-credits-and-licenses.md).

| Reference inside the Skill | Purpose |
|---|---|
| [`case-report-format.md`](extortion-case-hub/references/case-report-format.md) | Layout of the outputs and indicator normalisation |
| [`cross-case-rules.md`](extortion-case-hub/references/cross-case-rules.md) | Match strength, wording, false-positive warnings, route segments |
| [`escalation-ladder.md`](extortion-case-hub/references/escalation-ladder.md) | The four evidence-based escalation levels |
| [`synthetic-example.md`](extortion-case-hub/references/synthetic-example.md) | An invented report that only illustrates the output format; deliberately different from the test data |
| [`validation-plan.md`](extortion-case-hub/references/validation-plan.md) | Test cases; the planted values are published separately in [`datos-prueba/`](datos-prueba/nas-day-english/EXPECTED-RESULTS.md) so the Skill cannot copy them |
| [`peru-context.md`](extortion-case-hub/references/peru-context.md) | Background for readers outside Peru |
| [`setup-and-roles.md`](extortion-case-hub/references/setup-and-roles.md) | NAS setup, roles, phone backup and the route file |
| [`disclosures.md`](extortion-case-hub/references/disclosures.md) | Third-party components, licences and AI tools used |

---

## How to review this project

| If you have... | Do this |
|---|---|
| **2 minutes** | Read [the run on the real NAS](docs/06-the-run-on-the-nas.md) and look at the pictures |
| **5 minutes** | Read this page, then [results: expected vs obtained](docs/07-results-expected-vs-obtained.md) |
| **15 minutes** | Follow the [guided tour](docs/README.md), then read the delivered [`SKILL.md`](release/extorsion-case-1.0.8/SKILL.md) with its [match rules](release/extorsion-case-1.0.8/references/cross-case-rules.md) |
| **An hour and a NAS** | [Install it and run the case yourself](docs/12-install-test-remove.md) |

---

## Glossary

The short glossary, with the local terms (*cupo*, *cobrador*, *paradero*, *Dipincri*, *mula*), is in [FAQ and glossary](docs/14-faq-and-glossary.md).

---

## Built with

UGREEN AI NAS, UGOS and its assistant, the official UGREEN Skill Developer Package (Uliya Skill Kit) and its static checker, and Markdown. The concept video was made with Three.js and FFmpeg. [Full credits](docs/13-credits-and-licenses.md).

<div align="center">

*Built for the UGREEN Hackathon 2026 on AI NAS · Track: Automate Your Workflow · Delivered Skill: `extorsion-case` 1.0.8 · Design: `extortion-case-hub`*

</div>
