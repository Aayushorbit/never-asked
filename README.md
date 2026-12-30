<p align="center">
  <img src="assets/banner.jpg" alt="Never Asked. AI built what you asked for. This finds what you never asked. A dark corridor whose walls are covered in questions, with a few lit up, such as: what if they forget the password?" width="100%">
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/licence-MIT-FFC46B?labelColor=0B1020" alt="Licence: MIT"></a>
  <img src="https://img.shields.io/badge/for-Claude_Code-FFC46B?labelColor=0B1020" alt="For Claude Code">
  <img src="https://img.shields.io/badge/works_on-any_software_project-FFC46B?labelColor=0B1020" alt="Works on any software project">
</p>

**Reviewers check the code you wrote. Nobody checks the code you never wrote.**

The password reset nobody mentioned. The AI key with no spending limit. The backup that does not exist. You find out when a user does.

Never Asked is a skill for Claude Code. It reads your whole project, works out what is missing, broken or undecided, and asks you about it, worst first. You tap an answer. It does the work, then tells you what to do next.

```
/plugin marketplace add Aayushorbit/never-asked
/plugin install never-asked@never-asked
```

Then open your project and ask: **What am I missing in this project?**

<p align="center">
  <img src="assets/demo.gif" alt="Animated example. Someone asks what they are missing. The skill lists every piece and finds no backups. It follows sign-up from form to database and finds it has never worked. It drops 2 of 28 findings that proved wrong. It asks how to stop updates wiping the customers. It ends with a rating of 3 out of 10 and three steps to do now." width="100%">
</p>

## What it finds

We followed its steps on one small training app, made insecure on purpose. Apart from the usual holes, they turned up things a line-by-line review walks past:

1. **Sign-up had never worked.** Each line looked fine. Only following it from the form to the database showed it.

2. **Every update wiped the customers.** The database lived inside the app.

3. **Two people could not have the same password.** One wrong word in a table.

4. **50 security fixes were waiting** in branches nobody had merged, the first from 2021.

That was 4 of 26 findings, and 7 of the 26 were things nobody had ever built. [Read the full example](examples/practice-app.md).

## What it asks

Every question is short, says what happens and where, and gives each choice one good point and one cost.

> **7. Every update wipes your customers.** The data is a file inside the app's container, so a new version replaces it.
>
> 1. Separate storage and a daily backup **(Recommended)**<br>
>    Good: small change, almost free. Cost: you look after the backups.
>
> 2. Hosted database<br>
>    Good: backups usually included. Cost: more work and a monthly bill.
>
> 3. The data is meant to be thrown away<br>
>    Good: no work. Cost: nothing lasts.

It raises three kinds of finding:

| Kind | Meaning | Example |
|---|---|---|
| **Missing** | Needed, and never built | Nobody can reset a forgotten password. |
| **Problem** | Built, and wrong | Anyone can open another customer's invoice. |
| **Choice** | Works, but nobody decided it | Closing an account keeps the photos forever. |

## Install

In Claude Code, type these two lines:

```
/plugin marketplace add Aayushorbit/never-asked
/plugin install never-asked@never-asked
```

<details>
<summary>Or copy the folder yourself</summary>

```bash
git clone https://github.com/Aayushorbit/never-asked
mkdir -p ~/.claude/skills
cp -r never-asked/skills/never-asked ~/.claude/skills/
```

</details>

## Use

Open your project in Claude Code and ask:

```
What am I missing in this project?
```

These work too: "Is this ready to launch?", "What did I forget to ask for?" and "Rate my project."

It asks who uses the project and how deep to go, then starts. You can stop after any round, and your answers are saved.

**Works on** websites, phone apps, desktop programs, games, APIs, libraries, scripts, extensions, AI agents, devices and infrastructure.

## How it works

1. **List** every piece: screens, code, data, services, keys, packages, build, tests, release.
2. **Inspect** the whole project, not just the last change.
3. **Doubt** every finding, and drop the ones that do not hold up.
4. **Ask** you, worst first, in plain words.
5. **Build** what you approve, and prove that it works.
6. **Report** on one page: a rating out of 10, and what to do now.

It looks at your project in three ways: it follows what a person does from start to finish, compares it with what a project like yours needs, and goes through ten areas.

| Area | What it asks |
|---|---|
| 1. Security and privacy | Who could see or do what they should not? |
| 2. Money | What could cost you, or let people avoid paying? |
| 3. Features | Does everything it promises work? |
| 4. Robustness | What happens on a bad day? |
| 5. Structure | Can you change one part without breaking another? |
| 6. Language and packages | Do they still suit the job, and still get fixes? |
| 7. Screens | Can a new person use it without help? |
| 8. Wording | Do the words tell people what is true and what to do? |
| 9. Speed | What gets slow or wasteful as it grows? |
| 10. Build and version control | Can you rebuild, release and undo it, from any computer? |

## The report

Every run ends with one page: what you have, what you were missing, what was done, a rating out of 10, and what to do now.

> ### Rating: 3 out of 10
>
> **What you were missing most:** a safe place for the data, and backups.
>
> **To reach 7:** do 1 to 6. **To reach 9:** do 7 to 14 as well.
>
> ### What to do now
>
> 1. ☐ Fix 1 to 6. **I can do this.**
>
> 2. ☐ Choose the new admin password. **Only you can do this.** 1 minute.
>
> 3. ☐ Move the data out of the app and back it up (7). **I can do most of it.**
>
> **Shall I start with step 1?**

The rating follows [fixed rules](skills/never-asked/SKILL.md#the-rating), so the same findings always give the same number. See the [full example](examples/practice-app.md).

<details>
<summary><b>What it saves in your project</b></summary>

<br>

Everything goes in a `.never-asked/` folder:

| File | What is in it |
|---|---|
| `report.md` | The one-page report. Start here. |
| `map.md` | A chart, every piece, every finding, and what was not inspected |
| `decisions.md` | Your answers, so it does not ask twice |
| `requests.md` | Ready-to-paste requests for things to build later |

</details>

> [!WARNING]
> The `.never-asked/` folder can list open security holes. Keep it out of a public repository. The skill offers to add it to `.gitignore`.

## What it does not do

1. **It does not promise that your project is secure.** It says what it checked and what it did not. For money or sensitive data, get a person to review it too.
2. **It does not change your code** until you approve the work.
3. **It does not use keys or passwords it finds,** and does not connect to your live systems.
4. **It is not always right.** If a finding looks wrong, say so and it will show you the lines.

> [!NOTE]
> A full inspection reads a lot of code, so a big project uses a fair amount of your Claude allowance. Choose the quick check to use less.

## Found something you never asked?

Star the repo, so the next person finds it before their users do. And tell us what it caught.

## Contributing

False alarms and missed problems are the most useful reports. [Open an issue](https://github.com/Aayushorbit/never-asked/issues) with the question it asked, or the one it should have asked. Leave out secrets and private code.

## Credits

Created by [Aayushorbit](https://github.com/Aayushorbit).

The example uses [Vulnerable-Flask-App](https://github.com/we45/Vulnerable-Flask-App) by we45, a training app. None of its code is included here. The surveys, articles and incidents behind the design are in [the research notes](docs/research.md).

## Licence

Copyright © 2026 Aayushorbit. Free to use under the [MIT licence](LICENSE).

| | In plain words |
|---|---|
| **You may** | Use, copy, change, share and sell it, at home or at work |
| **You must** | Keep the copyright line and the licence text in every copy, including changed ones |
| **Know that** | It comes with no guarantee, and the author is not responsible if something goes wrong |

This table is a summary. The [LICENSE](LICENSE) file is what counts.

**Giving credit.** If you share or build on this, please also add a line people can see:

> Based on [Never Asked](https://github.com/Aayushorbit/never-asked) by Aayushorbit (MIT)
