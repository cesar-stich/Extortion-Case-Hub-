<p align="center"><a href="README.md">Guide</a> · <a href="11-safety-privacy-and-misuse.md">Safety</a> · <b>Install, test, remove</b> · <a href="13-credits-and-licenses.md">Credits</a> · <a href="14-faq-and-glossary.md">FAQ</a></p>

# Install it, test it, remove it

Everything here uses what a UGREEN AI NAS already offers. The Skill creates no services, no schedules and no accounts.

## What you need

* A UGREEN AI NAS with its assistant (“Uliya”, the Smart Task Agent) and the Skills area.
* About 15 MB of space for the test case, and a shared folder.
* A person who can click **Allow once** or **Deny** when the NAS asks.

## 1. Install the Skill

The delivered package is [`release/extorsion-case-1.0.8.zip`](../release/extorsion-case-1.0.8.zip) (SHA-256 `d15fd238…c6b7f4`, listed in full in [`release/README.md`](../release/README.md)). In the real-NAS test it was installed from SkillHub under the name **`extorsion-case`**.

* **The name must match.** The first SkillHub version (1.0.2) failed to install on the NAS with error 10604, “the skill name does not match”. The name in `SKILL.md` and the name of the package must be identical: `extorsion-case`.
* Package rules (same as the hackathon format): a ZIP of at most 10 MB, a required `SKILL.md`, optional `references/*.md`, **no scripts, binaries or separate manifests**. This package is 45 KB.
* Check the package locally before installing, if you wish: `node tools/uliya-skill-kit/scripts/check-skill.mjs <unpacked folder>` (read-only, no network). The delivered package returns `static-pass` with 0 errors and 0 warnings. This is a static check only.

## 2. Prepare the folders

Standard NAS features (the Skill does not create or change them):

1. Create a shared folder **`Extorsion`** with two things inside: the case folder and a folder named **`Informes`** (reports go only there).
2. Inside the case folder, create **one subfolder per person**. Each person should be able to open only their own subfolder.
3. Put a **route file** in the case folder: the stops of the route, in order, one per line.
4. Ask each person to turn on phone backup of the folders where voice notes, chat images and screenshots are stored, pointing to their subfolder, so the evidence is copied **before** a frightened person deletes it. (How to export a full chat with media: from the chat app, into their subfolder.)
5. Optional: add the case folder to the Photos app’s folder scope if you want a photo album.

More detail: [`setup-and-roles.md`](../release/extorsion-case-1.0.8/references/setup-and-roles.md).

## 3. Try it on the synthetic case

Use the exact build that was run on the real NAS: [`datos-prueba/nas-day-english/Caso-Linea47.zip`](../datos-prueba/nas-day-english/Caso-Linea47.zip). It has English voice notes because the test NAS’s transcriber lists no Spanish (if yours does list Spanish, the original set in [`datos-prueba/paquetes/`](../datos-prueba/paquetes/) has Spanish voice notes).

1. Extract it into `/volume1/Extorsion/` (so you get `/volume1/Extorsion/Caso-Linea47/`) and create `/volume1/Extorsion/Informes`.
2. **Do not** copy the answer sheet to the NAS. Keep `EXPECTED-RESULTS.md` and `RESPUESTAS-ESPERADAS.md` on your own computer.
3. For each person’s folder, ask the assistant:

   ```text
   Use the skill extorsion-case. Driver report for the folder /volume1/Extorsion/Caso-Linea47/B-Carlos-Huaman, 1 November 2026 to today. The audio is in English. There are no cameras.
   ```

   Repeat for `A-Julio-Ramos`, `C-Pedro-Salas`, `D-Luis-Quispe`, `E-Marco-Torres` and `G-Victor-Palacios-Gerencia`. Each takes about 18 to 35 minutes. When the NAS asks whether to save the card in `/volume1/Extorsion/Informes`, read it, then choose **Allow once** or **Deny**.
4. Then ask for the company report:

   ```text
   Use the skill extorsion-case. Company report for the whole line, with pseudonyms, from the driver cards saved in /volume1/Extorsion/Informes.
   ```

   It takes about 15 to 17 minutes.
5. Compare the result with [`EXPECTED-RESULTS.md`](../datos-prueba/nas-day-english/EXPECTED-RESULTS.md) and with [results: expected vs obtained](07-results-expected-vs-obtained.md). Expect the cross-check to work and some details to be wrong (see [limits](10-limits-failures-and-fixes.md)).

A person should always **read the card before approving the save**: in our test some earlier attempts saved the wrong content.

## 4. Remove it

1. **Remove the Skill:** in the NAS assistant’s Skills list (“Habilidades” in the Spanish interface; the exact menu may differ by version), remove `extorsion-case`. Nothing else was installed.
2. **Remove the data you created:** delete the cards in `Extorsion/Informes`, and the test folder `Extorsion/Caso-Linea47` if you used the synthetic case. The Skill writes only into `Informes`, only after approval, and never changes originals.
3. **Nothing else to undo:** no apps were installed, no settings, models or permissions were changed by the Skill, and no account or schedule was created.

## Troubleshooting

| Problem | Likely cause | What to do |
|---|---|---|
| Install error 10604 | The skill name does not match the package | Use the name `extorsion-case` in both places |
| The assistant asks you to pick a file | It lost the path | Give the full path starting with `/volume1/` |
| A card has the wrong content | A saving attempt went wrong | **Deny** the save and ask again for that one person |
| Voice notes come back garbled or in the wrong language | The transcriber does not offer the language | State the language in the request; use the English-audio build on a NAS without Spanish |
| It stops after listing the files | A folder with no files | Check the path; an empty folder is reported as “zero files” and the Skill stops |

<p align="right"><a href="13-credits-and-licenses.md">Next: credits and licences →</a></p>
