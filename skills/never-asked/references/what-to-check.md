# What to check

Problems to look for in the code that exists, under the ten areas in SKILL.md. For things that were never built, use missing-pieces.md. Skip what does not fit the project. "Not a problem" lines are there to stop false alarms.

Contents:

1. Security and privacy
2. Money
3. Features
4. Robustness
5. Structure
6. Language and packages
7. Screens
8. Wording
9. Speed
10. Build and version control

## 1. Security and privacy

**Who can see and do what.** A very common serious mistake is a permission check that exists only on the screen. The button is hidden, but the server still says yes.

- Endpoints that take an ID and return or change a record without checking it belongs to the caller. Trace user A asking for user B's record.
- Admin actions that trust a value the caller can set, such as a query parameter, a request body field or an unsigned cookie.
- Tokens that are read but not verified.
- Two endpoints that do the same job with different checks. The weaker one wins.
- Supabase: tables with row level security off, policies that allow everyone, database functions anyone can call, the service role key in browser code.
- Firebase: rules that allow read or write to everyone, or to anyone signed in when it should be the owner only.
- Storage buckets that anyone can list or read.

Not a problem: a Supabase anon or publishable key in browser code, if row level security is on and the policies are right. It is meant to be public.

**Secrets and keys.**

- Passwords, private keys, signing secrets, service account files and paid API keys in code, config, committed `.env` files, mobile app bundles or browser code.
- The same things in places people forget: git history, the built site or app file, build logs, sample files and notebooks. A key deleted last month is still in the history.
- Secrets that reach the browser through a public prefix, such as `NEXT_PUBLIC_`, `VITE_` or `EXPO_PUBLIC_`.
- Signing secrets that are short or guessable. Anyone who guesses one can sign in as anybody.
- Database files with real data committed to the repository.
- Default accounts created on startup.

Not a problem: a Firebase key in a web or mobile app, if it is restricted to Firebase services and security rules are in place. It **is** a problem if that key can also call the Gemini API or another paid API. The code often cannot show this, so ask the user to check the key's allowed APIs in the Google Cloud console.

**Sign-in.**

- No limit on attempts at sign-in, sign-up, password reset or one-time codes.
- Passwords stored as plain text or with a fast hash such as MD5 or SHA-1.
- Reset links that do not expire or can be reused. Sessions that never end, or cannot be ended.

Not a problem: missing limits in the code, if the sign-in provider or the hosting layer sets them. Look there first.

**Input from outside.**

- Text put straight into a database query, shell command, template, file path or HTML.
- Files loaded with something that can run code, such as `pickle`, or `yaml.load` without a safe loader.
- Uploads with no limit on size or type, or saved under the name the user gave.
- Addresses supplied by the user that the server then fetches.
- Text from users or web pages passed to an AI model that can take actions.
- Checks that run only in the browser.

**Privacy.**

- Passwords, tokens, card numbers, messages or locations written to logs.
- Personal data sent to analytics or AI services that the privacy policy does not mention.
- More data returned than the screen needs.
- No way to delete an account and its data. App stores and many laws ask for one.
- Card numbers stored by the project itself. A payment provider should hold them.

You are not a lawyer. Raise legal points as things to check, not as conclusions.

## 2. Money

**Bills.** Developers have woken up to bills of tens of thousands for calls they did not make. Budget alerts can arrive hours late and do not stop spending.

- AI, SMS, email, maps or file-processing calls that anyone can trigger without signing in, or without a limit per person.
- Paid calls made straight from the browser or app instead of through a server.
- Loops, retries or scheduled jobs that call a paid service with no upper limit.
- A database listener or query that reads a whole collection each time.
- No spending cap that the user knows of. The code cannot show this, so ask.

**Payments.**

- Price, plan, quantity or discount taken from the browser and trusted by the server.
- Paid features switched on by the success page instead of a confirmed message from the payment provider.
- Payment messages (webhooks) that are not checked for a valid signature, or that do harm if the same one arrives twice.
- Refunds, failed renewals and cancellations. Often nothing happens at all.
- App store purchases unlocked on the device without checking them on a server.

## 3. Features

- A main journey that cannot work from start to finish. Trace it. Do not trust the function names.
- TODO and FIXME notes. Read each one, because some are old and done.
- Buttons, links and forms that go nowhere.
- Functions that return made-up data.
- Features in the README, pricing page or store listing that are not in the code.
- Half a feature: you can add but not edit, upload but not delete, sign up but not close the account.
- Security or privacy claims the code does not support, such as "we never store your photos".
- Placeholder text, test accounts and sample data still in place.

## 4. Robustness

**When things go wrong.** AI-written code tends to handle the case where everything works and little else.

- Errors caught and ignored, or only logged, while the user sees success.
- Calls to outside services with no time limit.
- A value used before it is checked for being empty.
- Expired sign-ins that crash the request instead of asking the person to sign in again.
- Double clicks that create two orders. Two people changing the same record at once.
- No way for the owner to find out that something broke.

**Losing data.**

- Deletes with no undo, no confirmation, or that take related records with them.
- Backups: none, never tested, or kept in the same place as the data. The code rarely shows this, so ask.
- Development and live systems sharing one database or one set of credentials.
- Credentials with more power than the job needs, where a mistake or an AI agent could reach them.
- Several writes that belong together but are not in one transaction.
- Migrations that drop or rewrite columns.

**Tests.**

- Main journeys with no test. Payments, permissions and deleting come first.
- Tests that pass without testing anything: no checks inside, everything faked, or skipped.

## 5. Structure

- Two near-identical functions or components that now behave differently. Find out which one is live.
- The same rule written in several places, such as the price of a plan or who counts as an admin.
- Several ways of doing one job, where that has already caused a bug or a mismatch.
- One file or function that everything depends on and nobody could safely change.
- Screens that talk to the database directly while others go through a shared layer with checks.
- Parts that need each other in a circle.
- Data stored in a shape that cannot answer the questions the product needs.
- Rules in the database that contradict the code, such as a unique constraint on the wrong column.
- Names that lie: a function called `verify` that verifies nothing.
- Unused files, tables and settings. Search for uses by name before you call something unused.

Not a problem: a simple layout in a small project. Do not suggest layers, services or patterns it does not need yet.

## 6. Language and packages

- A language or framework version that no longer gets security fixes.
- Dependencies with known serious holes in a part this project uses. Use the package manager's own audit command if there is one.
- Packages that do not exist or have odd names. AI tools sometimes invent names, and attackers register them.
- Packages nobody maintains, or that are installed and never used.
- Type checking, linting or compiler warnings switched off or silenced in many places.
- Language traps found in the code: unhandled promises, loose comparison, shared mutable defaults, ignored return values, memory freed twice. Raise the ones that cause a real fault here.
- A tool used against its grain, such as a database for files or a page framework fighting its own router.

Not a problem: a language you would not have picked. Suggest a change only when staying causes a harm you can name, and give the cost of moving. A dependency warning in a part the project never uses is Low at most.

## 7. Screens

Read the screen code. If the user agrees, start the app locally and look at it in a small and a large window. If you judged from code alone, say so.

- No state for loading, empty, error or offline. Check all four on each main screen.
- Dead ends: a screen with no way back or no next step.
- No clear main action, or several competing ones.
- A delete button that looks like every other button, or sits right beside a common one.
- The same thing done two ways: different buttons, spacing or colours for one meaning.
- Layout that breaks with long names, large text, a small phone or a right-to-left language.
- Text that is hard to read: contrast under 4.5 to 1 for normal text or 3 to 1 for large text.
- Things to tap that are too small. WCAG 2.2 asks for at least 24 by 24 pixels. Android advises 48 by 48.
- Fields without labels, pictures without a text description, actions that need a mouse, meaning shown by colour alone.
- Too much asked too early, such as sign-up before the person has seen what it does, or permissions before they are needed.

Not a problem: a look you do not like. Say who gets stuck, and where.

## 8. Wording

On screen:

- Errors that do not say what happened or what to do next, such as "Something went wrong".
- Messages that are untrue, such as "Saved" before it is saved, or "Page not found" for a failed sign-up.
- Buttons that do not say what they do: "OK", "Submit", "Yes" on a delete question.
- One thing with two names, such as "folder" here and "album" there.
- Technical words, internal codes or raw errors shown to users.
- Text copied from another screen that no longer fits.
- Spelling mistakes in places people see. Give them as one list, not one question each.
- Prices, limits or dates that differ between screens.
- Text that was never translated, in a project that has translations.

In the code and README:

- Comments that say the opposite of the code.
- README steps that no longer work.
- Error messages in logs that would not help anyone find the fault.

## 9. Speed

- One database call per item in a list, instead of one for the whole list.
- Searching or sorting on a column with no index, on a table that will grow.
- Loading everything to show ten.
- Full-size pictures sent to show small ones.
- The same work repeated: on every screen update, every request, or every start.
- Slow work done while the person waits, when it could run afterwards.
- Checking for changes every few seconds when the service can notify you.
- Large packages loaded for one small function.
- On phones: work that keeps running in the background and drains the battery.
- Things that only grow: logs, temporary files, old versions, sessions.

Not a problem: slow-looking code that runs rarely or on small data. Say at what size it starts to hurt, or measure it.

## 10. Build and version control

Read-only git commands are enough here, such as `status`, `log`, `branch`, `stash list`, `tag` and `remote`.

**Keeping the work safe.**

- No version control, or no copy anywhere but this computer.
- Finished work that was never committed, or is waiting in a forgotten branch or stash.
- A `.gitignore` that lets in secrets, databases, build output or installed packages.
- Large files that make every copy slow.

**Building it.**

- It does not build from a clean copy. Look for files the build needs that are ignored, missing, or tied to one person's folder.
- Setup steps that live only in someone's head. Follow the README on paper, line by line.
- No lock file, so two computers can get different package versions.
- The released build differs from the tested one: debug mode on, test addresses, test keys, warnings switched off.
- Automatic checks that no longer run, for example because they ask for a retired build machine, or that run but stop nothing.

**Releasing it.**

- Nobody can tell which commit is live. No version number, tag or record.
- No way back to the last version that worked, including the database.
- Releases that depend on one person, one computer or one password.
- A signing key with no backup. An Android app that does not use Play App Signing can never be updated if its key is lost.
- Desktop installers that are not signed, so Windows or macOS warns people away.
- Certificates, domains or store accounts that are close to running out, or that belong to someone who left.
- Updates that break data saved by the old version, on phones, desktops and games most of all.

Not a problem: one person working on the main branch, short commit messages, or no automatic release in a small project.
