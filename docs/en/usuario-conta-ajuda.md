# My account, language and help

> 📘 **Read on the website:** [My account, language and help](https://lima-ricardo.github.io/TinoDB-beta/docs/en/usuario-conta-ajuda.html) · [🇧🇷 Português](../pt/usuario-conta-ajuda.md)

*Change your password, turn on two-step verification, switch language and theme, sign out, and what to do when something does not work.*

## Your profile menu

Click the person icon in the top-right corner.

![The profile menu: account, theme, language and sign out](../../site/src/assets/img/en/menu.jpg)

| Option | What it does |
|---|---|
| **My account** | Change your password and turn on two-step verification (MFA) with a QR code |
| **Dark / light theme** | Changes the screen colors; your choice is remembered |
| **Language** | **Português** or **English**; the whole screen changes immediately |
| **Sign out** | Ends the session |

## Change your password

1. **My account**.
2. Type the new password: at least **8 characters**, mixing letters with numbers or symbols.
3. Confirm.

## Two-step verification (MFA)

An extra protection: besides the password, TinoDB asks for a 6-digit code that changes every 30 seconds.

1. Install **Google Authenticator** or **Microsoft Authenticator** on your phone.
2. In **My account**, turn MFA on. A **QR code** appears.
3. In the app, tap **+** and point the camera at the QR code.
4. Type the 6-digit code shown in the app to confirm.

From then on, sign-in asks for the code after the password. In Power BI and other tools, the password goes with the code at the end: `mypassword:123456`.

## Help inside the screen

The **?** button at the top opens the console's **guide**, explaining each part, with a template for reporting problems (without data or passwords).

## When something does not work

1. Write down what you did, what you expected and what appeared (a screenshot helps).
2. Ask the person responsible for TinoDB to run `tino diagnostico` (it creates a report **without** passwords or data).
3. Open an [issue](https://github.com/Lima-Ricardo/TinoDB-beta/issues/new/choose) with that information.

> [!WARNING]
> The issues repository is public. Never paste passwords, customer data or confidential information.

## FAQ

| Question | Answer |
|---|---|
| The data I wrote doesn't show | Queries show the last batch (every 20 s). Wait a few seconds or run `REFRESH` |
| I can't see a catalog | You only see what you are allowed to. Ask the DBA for access |
| The Import button doesn't work | Importing requires permission to model the catalog |
| The result stopped at 5,000 rows | The screen shows up to 5,000. For more, use Power BI, Excel connected to the database, or ask the DBA for a `COPY` |
| I dropped a table by mistake | The DBA can bring it back for 7 days with `UNDROP` |

---

← Previous: [Charts, board and dashboards](usuario-graficos-dashboards.md) · [Docs contents](README.md) · Next: [Native visualization: overview](graficos-visao-geral.md) →
