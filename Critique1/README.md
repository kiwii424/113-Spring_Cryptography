# Critique 1: Password Managers: Attacks and Defenses

Group critique (five students) of Silver, Jana, Boneh, Chen and Jackson, "Password Managers: Attacks and Defenses", USENIX Security 2014. The paper shows that permissive autofill lets a network attacker read saved passwords from injected login forms, and proposes forcing user interaction and "secure filling" as defenses.

| File | Content |
|---|---|
| `Cryptography Engineering Critique1.pdf` | Our critique: summary, strengths, weaknesses, reflection, implementation |
| `sec14-paper-silver.pdf` | The paper |
| `Structured_Document_Representation/` | The paper converted to Markdown and JSON layout files for reading |
| [`code/`](code/) | Classroom demo of the paper's form-interception idea |

## Demo

`code/src/nycuPortalPrintCreds.ts` opens the NYCU portal login page in a local Puppeteer browser and adds a submit listener to the login form, so the values typed into that form are printed to the local Node console. It reproduces the paper's point that script running in the page can read form fields before they are submitted.

It is a classroom reproduction of the paper's attack only. It stores nothing, sends nothing over the network, and contains no credentials.

Course: Cryptography Engineering, NYCU, Spring 2025.
