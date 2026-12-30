<p><a href="../README.md">← Never Asked</a></p>

# Example: worked by hand

**26 findings. 7 of them were never built. Rating: 3 out of 10.**

[The picture](#1-the-picture) · [Everything found](#2-everything-found) · [The questions](#3-the-questions) · [Thrown out](#4-what-the-doubt-pass-threw-out) · [The report](#5-the-report) · [A request](#6-a-request-it-wrote-for-later)

> [!NOTE]
> This one was worked out by hand while the skill was being written, to show what it finds when an app has real users. For what the skill wrote by itself, see [a real run, unedited](real-run.md). The steps were followed one by one. The code was read but not run or changed. The shakiest claims were checked with small stand-in scripts and harmless input.

This is what the skill's steps produce on [we45/Vulnerable-Flask-App](https://github.com/we45/Vulnerable-Flask-App) (commit `b6a4f97`), a small customer-records app made insecure on purpose for training.

Nobody was there to answer the opening questions, so it assumed real users and a full inspection.

## 1. The picture

> A small web service that keeps customer records and card numbers. People sign in to look up customers. Its front page says "Vulnerable App", so it may be for training. If so, tell me, and most of this matters less.
>
> **Strong**
>
> 1. Small enough to read in one sitting.
>
> 2. Cleans uploaded file names before saving.
>
> 3. `fetch_customer()` checks that sign-in tokens are real, so there is code to copy.
>
> **Weak**
>
> Customer details are open to anyone, and sign-up has never worked.

```mermaid
flowchart LR
  visitor([Anyone]) --> signup["Sign up<br/>1 critical"]
  visitor --> signin["Sign in<br/>2 critical, 4 high"]
  visitor --> upload["File uploads<br/>1 critical"]
  signin --> lookup["Customer lookup<br/>1 critical"]
  signin --> search["Customer search<br/>1 critical"]
  signup --> db[("Database file<br/>3 high")]
  signin --> db
  lookup --> db
  search --> db
  upload --> disk[(Files folder)]
  classDef critical fill:#FFC46B,stroke:#14120B,stroke-width:3px,color:#14120B
  class signup,signin,upload,lookup,search critical
```

> **Every piece**
>
> | Group | Pieces | State |
> |---|---|---|
> | Screens or commands | Home, document upload, YAML upload, result | Work from reading, not run |
> | Ways in | 11 addresses in `app.py` | Both sign-up addresses fail |
> | Parts | One file, `app.py`, 339 lines | Two near-copies of customer lookup |
> | Data | `user` and `customer` tables, `Files` folder | Lost on every update |
> | Outside services | Google Fonts | Not checked |
> | Background work | None found | |
> | Settings and keys | 1 setting, 3 secrets | All 3 secrets are in the code |
> | Languages and packages | Python 2.7, 28 packages | Python is out of support |
> | Build | `Dockerfile` | Not tried |
> | Version control | Git on GitHub | 50 branches of security fixes never merged, no version tags |
> | Tests and automatic checks | 1 security scan | Asks for a retired build machine |
> | Release | None found | |
> | Documents | README, 3 lines | Does not say how to run it |

## 2. Everything found

> **26 findings. 7 of them were never built.** Say "more on 3" for the detail.
>
> **Critical**
>
> 1. Anyone can read every customer's details and card number, without an account. `get_customer()`
>
> 2. Every new copy starts with the user "admin" and password "admin123". `setup_users()`
>
> 3. Anyone can run commands on your server by uploading a file. `yaml_hammer()`
>
> 4. Sign-up has never worked. `reg_customer()`, `reg_user()`
>
> 5. The secret that protects sign-ins is the word "secret". `app.py`, line 26
>
> 6. The search box lets people run their own database queries. `search_customer()`
>
> **High**
>
> 7. Every update wipes your customers. `Dockerfile` (never built: storage and backups)
>
> 8. Passwords are written to the log. `login()`
>
> 9. Someone can try passwords forever. `login()` (never built)
>
> 10. People who forget their password can never get back in. (never built)
>
> 11. Full card numbers are stored, and nothing uses them. `Customer`
>
> 12. Two people cannot have the same password. `User`
>
> 13. An expired sign-in crashes instead of asking people to sign in again. `verify_jwt()`
>
> 14. Python 2.7 stopped getting security fixes in 2020. `Dockerfile`
>
> **Medium**
>
> 15. Nobody can delete an account or a customer. (never built)
>
> 16. You are not told when something breaks. (never built)
>
> 17. Main journeys have no tests, and the automatic security check asks for a build machine GitHub has retired. (never built)
>
> 18. The README does not say how to run it. (never built)
>
> 19. Almost every failure is reported as "not found".
>
> 20. Looking up a missing customer crashes, and so does opening the upload address directly.
>
> 21. A database file with customer records is in the repository. `app/test.db`
>
> 22. 50 automatic security fixes for old packages wait in branches nobody merged. The first is from 2021.
>
> **Low**
>
> 23 to 26. Unused packages and a script, a second secret nothing uses, a left-over heading, and a left-over form.
>
> **Do first:** number 1.

## 3. The questions

The first round:

> **1. Anyone can read every customer's card number, without an account.** `get_customer()` in `app/app.py` accepts made-up sign-in tokens. Changing the number in the address shows the next customer.
>
> 1. Check the token, show people only their own record, and stop returning card numbers (Recommended). Good: closes all of it. Cost: anything that reads the card number must change.
>
> 2. Staff only. Good: simple. Cost: customers cannot see their own details.
>
> 3. Remove it. Good: less code. Cost: `fetch_customer()` still needs fixing.

> **2. Every new copy starts with "admin" and "admin123".** `setup_users()` creates it, and it is the first thing an attacker tries.
>
> 1. Ask for a password during setup (Recommended). Good: nothing to leak. Cost: one more setup step.
>
> 2. Make a random one and show it once. Good: no extra step. Cost: easy to lose.

> **3. Anyone can run commands on your server by uploading a file.** `yaml_hammer()` opens files in a mode that can run code, with no sign-in.
>
> 1. Open files in safe mode and require sign-in (Recommended). Good: ordinary files still work. Cost: special ones are refused.
>
> 2. Remove the page. Good: safest. Cost: the feature is gone.
>
> 3. This is on purpose, for training. Then keep it off the internet.

> **4. Sign-up has never worked.** The save step fails every time. If it did not, sign-in would still fail, because sign-up scrambles the password and sign-in looks for the plain one.
>
> 1. Repair both (Recommended). Good: sign-up works and passwords are stored safely. Cost: existing passwords must be reset.
>
> 2. Remove sign-up. Good: less to protect. Cost: you add every account yourself.

Number 4 came from following the journey from start to finish. Each line looks fine by itself.

From later rounds, something never built:

> **7. Every update wipes your customers.** The data is a file inside the app's container (`Dockerfile`), so a new version replaces it with the sample copy.
>
> 1. Separate storage and a daily backup (Recommended). Good: small change, almost free. Cost: you look after the backups.
>
> 2. Hosted database. Good: backups usually included. Cost: more work and a monthly bill.
>
> 3. The data is meant to be thrown away. Good: no work. Cost: nothing lasts.

And a choice nobody made:

> **11. You store full card numbers, but nothing charges a card.** What are they for?
>
> 1. Nothing any more, delete them (Recommended). Good: they cannot leak. Cost: you cannot get them back.
>
> 2. Payments later. Delete them and use a payment provider then. Good: safe. Cost: customers enter their card again.
>
> 3. We need them today. Good: nothing changes. Cost: the most risk, and strict card industry rules.

## 4. What the doubt pass threw out

1. **"The page-not-found screen can run code."** It looked like the search fault. In a small copy, the web framework made the address harmless first.

2. **"The package lxml is unused."** Nothing imports it directly, but another package needs it.

## 5. The report

This is the last thing you see, and what is saved as `report.md`.

> # Report: Vulnerable-Flask-App
>
> 30 December 2026, commit `b6a4f97`. Stage: assumed real users.
>
> ## In short
>
> A small web service for customer records. **Do not put real customers in it yet:** anyone can read them all without an account (1).
>
> ## What you have
>
> 4 screens, 11 ways in, 2 tables, 1 outside service, 3 secrets, 28 packages, 1 security scan. No release steps found. The full list is in `map.md`.
>
> ## What you were missing
>
> 1. A safe place for the data, and backups (7).
>
> 2. A limit on password attempts (9).
>
> 3. A way to reset a password (10).
>
> 4. A way to delete an account (15).
>
> 5. Any sign that something broke (16).
>
> 6. Tests of the main journeys (17).
>
> 7. Steps to run it (18).
>
> ## What was done
>
> Nothing yet. This run only looked.
>
> ## What is still open
>
> **Critical:** 1 to 6. **High:** 7 to 14. **Medium:** 15 to 22. **Low:** 23 to 26.
>
> ## Not checked
>
> The screens while running, whether the build works, and where the app is hosted.
>
> ## Rating: 3 out of 10
>
> | Area | Score | Main reason |
> |---|---|---|
> | Security and privacy | 1 | Customer details, uploads and search are open to attack |
> | Money | Not rated | Takes no payments |
> | Features | 4 | Sign-up fails, and there is no password reset |
> | Robustness | 3 | An update wipes the data |
> | Structure | 8 | One wrong rule in the database |
> | Language and packages | 8 | Python 2.7 is out of support |
> | Screens | Not rated | Judged from code only |
> | Wording | 9 | Failures all say "not found" |
> | Speed | 10 | Nothing worth raising at this size |
> | Build and version control | 8 | 50 security fixes never merged |
>
> The average is 6, but an open Critical finding limits it to 3.
>
> **To reach 7:** do 1 to 6. **To reach 9:** do 7 to 14 as well. This is a guide to what was inspected, not a certificate.
>
> ## What to do now
>
> 1. ☐ Fix 1 to 6. **I can do this.** The rating goes from 3 to 7.
>
> 2. ☐ Choose the new admin password. **Only you can do this.** 1 minute.
>
> 3. ☐ Move the data out of the app and back it up (7). **I can do most of it.** You pick where it lives.
>
> 4. ☐ Delete the stored card numbers and stop logging passwords (8, 11). **I can do this after you confirm.** Deleting cannot be undone.
>
> 5. ☐ Run me again to check. 5 High findings are left: 9, 10, 12, 13 and 14.
>
> **Shall I start with step 1?**

## 6. A request it wrote for later

From `requests.md`:

```markdown
## 9. Limit sign-in attempts

Why: someone can try passwords forever.

Add a limit to `login()` in `app/app.py`. After 5 wrong passwords for one
username within 15 minutes, refuse more attempts for 15 minutes. Also limit each
address to 20 attempts in 15 minutes. Show the same message for a wrong name and
a wrong password. Keep the counts somewhere that survives a restart.

Done when: the sixth wrong attempt is refused, a correct password works again
after the wait, and there is a test for each case.
```
