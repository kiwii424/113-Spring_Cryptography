# Form-interception demo (Critique 1)

Classroom reproduction of the attack idea in "Password Managers: Attacks and Defenses" (USENIX Security 2014). The script opens the NYCU portal login page in a local Puppeteer browser and hooks the form's submit event, so whatever is typed into that form is printed to the local console.

It stores nothing, sends nothing over the network, and contains no credentials.

Run: `pnpm install && pnpm start` (Node.js and pnpm).
