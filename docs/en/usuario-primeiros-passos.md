# First steps (if you have never used a database)

> 📘 **Read on the website:** [First steps (if you have never used a database)](https://lima-ricardo.github.io/TinoDB-beta/docs/en/usuario-primeiros-passos.html) · [🇧🇷 Português](../pt/usuario-primeiros-passos.md)

*Explained from scratch, without jargon: what TinoDB is, how to install it on Windows and how to sign in for the first time. Follow the steps in order, one at a time.*

## First of all: what is this?

Think of TinoDB as a **very well-organized cabinet for information**. You store data in it (for example, your company's sales list) and then ask for answers: "how much did we sell per customer?", "which product sells the most?".

Some words you will see:

| Word | What it means, in plain English |
|---|---|
| **Database** | The cabinet where the information is stored |
| **Table** | A "spreadsheet" inside the cabinet, with rows and columns |
| **Catalog** | A drawer in the cabinet, holding tables about the same subject (e.g. `vendas`, "sales") |
| **Query** | A question you ask the data |
| **SQL** | The language used to write questions. You do **not** need SQL to get started |
| **Console** | The TinoDB screen, which opens in your browser (Chrome, Edge…) |

## Step 1: download

1. Open the [beta download page](https://github.com/Lima-Ricardo/TinoDB-beta/releases/tag/v2.0.0-beta.2).
2. Click the file ending in **`-windows-x64-instalador.exe`** ("instalador" means installer).
3. Wait for the download to finish (about 32 MB).

## Step 2: install

1. Double-click the downloaded file.
2. A blue window will say **"Windows protected your PC"**. This happens because the program is new and not digitally "signed" yet. Click **More info**, then **Run anyway**.
3. Windows asks whether you allow the program to make changes. Click **Yes**.
4. On the options screen, keep **Install as a service** ticked ("Instalar como serviço"). This makes TinoDB start by itself when the computer starts.
5. Click **Next** until **Finish**.

> [!NOTE]
> Not sure you are allowed to install software on your work computer? Ask your IT team first. TinoDB needs administrator permission to install.

## Step 3: open the TinoDB screen

1. Open your browser (Chrome, Edge or Firefox).
2. In the address bar, type **`localhost:8467`** and press **Enter**.

"localhost" means "this computer": the TinoDB screen is running on your own machine.

![The TinoDB sign-in screen](../../site/src/assets/img/en/login.jpg)

## Step 4: sign in

- **If the sign-in screen appears** (as above): type the username and password that the person responsible for TinoDB at your company gave you, and click **Sign in**.
- **If the main screen opens directly**: the database has no users yet (test mode). That is fine for trying it out.

> [!TIP]
> If your account uses two-step verification (MFA), after the password TinoDB asks for the **6-digit code** from the authenticator app on your phone (Google or Microsoft Authenticator).

## Step 5: look around

You are in. Now:

1. Learn each part of the screen in [Getting to know the console](usuario-interface.md).
2. Bring in your data with [Import a spreadsheet](usuario-importar.md).
3. Ask questions without SQL in [Query without writing SQL](usuario-consultar-sem-sql.md).

## If something goes wrong

| What happened | What to do |
|---|---|
| The browser says "this site can't be reached" | TinoDB is not running. Restart the computer or ask the person responsible to check the service |
| I forgot my password | Ask the administrator (DBA) to set a new one |
| "User locked" | After 5 wrong passwords the account is locked for 15 minutes. Wait, or ask the DBA to unlock it |
| Anything else | See [My account, language and help](usuario-conta-ajuda.md) |

---

← Previous: [From JSON to star schema in 10 minutes](inicio-rapido.md) · [Docs contents](README.md) · Next: [Getting to know the console](usuario-interface.md) →
