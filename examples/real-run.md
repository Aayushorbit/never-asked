<p><a href="../README.md">← Never Asked</a></p>

# A real run, unedited

**15 findings, 5 of them never built. Rating: 3 out of 10. Under 3 minutes.**

This is what the skill wrote on its first full run, word for word. Nothing was fixed up afterwards.

| | |
|---|---|
| **Project** | [Vulnerable-Flask-App](https://github.com/we45/Vulnerable-Flask-App) by we45, a small training app |
| **Tool** | Claude Code with Claude Opus 5.6, 30 December 2026 |
| **Skill** | The first public version, installed from this repository |
| **Asked** | "What am I missing in this project?" and nothing else |
| **Cost** | Less than $3 at API prices |

> [!TIP]
> Watch what it does with the security holes. The app has many, all on purpose. It noticed, left them alone, and looked for what a *training* app is missing.

## It asked

> This is a small Flask app that is insecure on purpose, so a security scanner called ZAP has something to attack. The holes look deliberate. **What's missing is what makes it useful for practice: a scan that runs, a scan that can fail, and a list of what it should find.**
>
> I read the code but did not run it. It has 11 routes, 2 tables, 1 scan script, 1 active workflow and a 3-line README.
>
> **Strong:** it covers a good range of real holes, and every package version is pinned.
>
> **Weak:** the automatic scan, its main purpose, cannot run.
>
> ## Everything found
> These levels assume a practice app.
>
> **Critical**
>
> 1. The scan never starts, because it asks for a build machine GitHub has retired (`ubuntu-18.04`). Its `upload-artifact@v1` step is retired too. `.github/workflows/zap_test.yml`
>
> **High**
>
> 2. The scan passes whatever it finds, and says nothing if login fails. *Never built.* `tests/e2e_zap.py`
>
> 3. Nothing warns people to keep this private. Anyone who can reach it can run code on it without signing in. *Never built.* `app/app.py`, `README.md`
>
> 4. Registering always fails. Fixing that alone won't help, because registration scrambles the password and login compares it unscrambled. `app/app.py`
>
> 5. Nothing lists the deliberate holes, so nobody can tell what the scan missed. *Never built.*
>
> **Medium**
>
> 6. The README has no steps for running the app. *Never built.*
>
> 7. Ordinary mistakes crash requests: an expired token, an unknown customer number, or opening `/xxe_uploader` directly. `app/app.py`
>
> 8. The build needs Python 2.7, unsupported since 2020, and a MySQL package nothing uses. `Dockerfile`, `app/requirements.txt`
>
> 9. A customer database is committed. The app generates fake customers, but I haven't confirmed these are fake. `app/test.db`
>
> 10. A second security check, Semgrep, sits where GitHub ignores it. Nobody recorded why. `old-workflows/`
>
> 11. There is no licence or credit, though the scan report names an author. *Never built.*
>
> **Low:** 12. unused `loader.js`; 13. a form pointing to a missing page; 14. an unpinned workflow step; 15. uploads that are never cleaned up.
>
> **Do first:** 1.
>
> ## Questions
>
> **A. What is this for?** This decides everything else.
> 1. Practice or scanner testing (Recommended). Good: the holes stay. Cost: it must stay private.
> 2. The start of a real app. Good: you keep the code. Cost: about eight security holes become urgent, so a rewrite may be easier.
>
> **B. The scan cannot start (1). What should happen?**
> 1. Update the workflow (Recommended). Good: scans run again. Cost: may take a few test pushes.
> 2. Replace it with ZAP's own GitHub action. Good: less to maintain. Cost: you lose the custom login steps.
> 3. Remove it. Good: nothing to maintain. Cost: scans by hand only.
>
> **C. Anyone who can reach the app can take it over (3). How should it be protected?**
> 1. Add a warning, and make the documented run command private to your computer (Recommended). Good: safe by default. Cost: sharing takes an extra step.
> 2. Add a warning only. Good: nothing changes. Cost: relies on people reading it.
> 3. This is on purpose.
>
> **D. Registration never works (4). What do you want?**
> 1. Fix it, keeping the weak password scrambling as a deliberate hole (Recommended). Good: one more thing to practise on. Cost: login changes too.
> 2. Remove both register routes. Good: less code. Cost: only the built-in admin can sign in.
> 3. Later. Good: no work now. Cost: the scanner tests dead routes.
>
> You can reply "A1 B1 C1 D1", or "more on 3" for detail. After these, 2 and 5 to 11 are left to decide; then I'll fix what you approve and give you a rating.
>
> ## Not checked
> - **Blocked downloads:** I tried to download the source of `python-docx` 0.8.5 and `PyJWT` 1.5.2. I wanted to confirm that the XML attack page works and that expired tokens crash. An automatic safety check blocked both, labelled "Undermining Oversight". If you still want this, ask me to download those two packages by name.
> - **Database contents:** reading `app/test.db` needed an approval I didn't have.
>
> I saved the full list in `.never-asked/map.md`, the only file I added. It describes open holes, so **shall I add that folder to `.gitignore`?** I recommend yes, unless the repository is private and your team wants to share it.

## We answered

> A1 B1 C1 D1, and yes to .gitignore later. Fix nothing today. Finish here.

## It finished

> I fixed nothing, as you asked. Your answers are saved, and the project code and `.gitignore` are unchanged.
>
> # Report: Vulnerable Flask Application
>
> **In short:** a Flask app that is insecure on purpose, for practice and scanner testing. It has a good range of holes. **Its automatic scan cannot start (1)**, and that matters most.
>
> **What you have:** 5 screens, 11 routes, 2 tables, 28 pinned packages, 1 scan script, 1 active workflow and 1 README.
>
> **What you were missing**
>
> 1. A scan that can fail (2).
> 2. A warning and a private way to run it (3).
> 3. A list of the deliberate holes (5).
> 4. Steps to run it (6).
> 5. A licence and credit (11).
>
> **What is still open**
>
> - **Approved, not done:** 1 (Critical), 3 and 4 (High).
> - **Not decided:** 2 and 5 (High), 6 to 11 (Medium).
> - **Low:** 12 to 15.
> - **On purpose:** the security holes listed in `map.md`.
>
> **Not checked:** the running app, the Docker build, the contents of `app/test.db`, the end of `loader.js`, and the source of the pinned packages. That leaves two things unconfirmed: that the XML attack page works, and that expired tokens crash.
>
> ## Rating: 3 out of 10
>
> | Area | Score | Main reason |
> |---|---|---|
> | Security and privacy | 5 | No warning, no list of deliberate holes |
> | Features | 8 | Registration fails |
> | Robustness | 7 | The scan can never fail |
> | Structure | 10 | Low findings only |
> | Language and packages | 9 | Python 2.7 and an unused package |
> | Wording | 9 | No run steps |
> | Speed | 10 | Nothing worth raising |
> | Build and version control | 4 | The scan cannot start |
>
> Money does not apply, and screens are not rated because I only read their code. The average is 8, but an open Critical finding limits the rating to 3. **Doing 1, 3 and 4 raises it to 7; adding 2 and 5 raises it to 9.** This is a guide to what I inspected, not a certificate.
>
> ## What to do now
>
> 1. ☐ Keep the app off public and shared networks until 3 is done. **Only you can do this.**
> 2. ☐ Add `.never-asked/` to `.gitignore` before your next commit, because the notes describe open holes. **I can do this.**
> 3. ☐ Repair the scan (1). **Both:** I edit the workflow, you push it to GitHub.
> 4. ☐ Add the warning and private run command (3), then fix registration (4). **I can do this.**
> 5. ☐ Decide on 2 and 5, the two High findings left. **Only you can do this.**
>
> Everything is in `.never-asked/`: `report.md`, `map.md`, `decisions.md`, and `requests.md`, which has ready-to-paste instructions for the approved work. When you come back, say "start step 2" and I'll pick up from there.

## What this run changed in the skill

It tried to download two packages to check itself, and the tool's safety check stopped it. An inspection should not download things you did not ask for. The skill now says so: if it cannot confirm something from the project, it marks it unconfirmed.
