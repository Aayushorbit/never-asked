# Missing pieces

What projects usually need and people forget to ask for. Use it after you have made your own list, to catch what you left out. It is not a target: raise an item only if you can say who will need it and when.

Contents:

1. Look through each person's eyes
2. What each kind of project needs
3. What must exist, and by when

## 1. Look through each person's eyes

Walk through the project as each of these people. Wherever they get stuck, something is missing.

| Person | Ask |
|---|---|
| Someone new | What do I see before I have added anything? How do I know what to do first? |
| Someone coming back | Is my work still here? What if I changed phone, or forgot my password? |
| Someone who made a mistake | Can I undo it, edit it, or get it back? |
| Someone on a bad day | No signal, old phone, full storage, wrong time zone. What happens? |
| Someone who cannot use it the usual way | Large text, screen reader, no mouse, another language. Can I still do it? |
| Someone paying | What did I buy, where is my receipt, how do I cancel, who do I ask? |
| Someone leaving | Can I take my data with me and close my account? |
| Someone trying to cheat | What can I get for free, take from others, or break by doing it 10,000 times? |
| The owner, at night | It is broken. How do I find out, see why, and put it back? |
| The owner, in a month | Is anyone using this? Which part? What does it cost me? |
| The next developer | How do I run it, change it safely, and put it live? |

## 2. What each kind of project needs

**Anything with accounts**

- Reset a forgotten password. Confirm an email address. Change email and password.
- Sign out, and sign out everywhere.
- Close the account and delete its data.
- A limit on sign-in and sign-up attempts.
- A way for the owner to help someone who is locked out, without knowing their password.

**Anything that stores what people make**

- Edit, delete, and undo or a bin.
- Search or sorting once there are more than a few.
- Export.
- A backup kept somewhere else, and one test of getting it back.
- Limits on size and number.

**Anything that takes money**: see "Before it takes money" below.

**Anything that calls an AI model**

- A limit per person and a hard spending cap.
- What people see when the model is slow, down, wrong, or refuses.
- A way to report a bad answer.
- A record of which model and instructions produced an answer.
- A line telling people their text or pictures go to an outside service.
- Protection against text that tries to give the model new orders.

**A phone app**

- What happens with no connection.
- What happens when someone refuses a permission.
- Deleting an account from inside the app. Both big app stores ask for this if people can create one there.
- A way to make people update when an old version is broken.
- Crash reports.
- Restore purchases on a new phone.
- Privacy details in the store listing that match what the code does.

**A desktop program**

- Saving work by itself, and getting it back after a crash.
- A signed installer, a clean uninstall, and updates.
- Opening files from an older version, and refusing damaged ones politely.
- Working without the internet, or saying why it cannot.

**A game**

- Save, load, and saves that survive an update.
- Pause, sound and control settings.
- A first minute that teaches by playing.
- Scores and purchases checked somewhere the player cannot edit.

**A browser or editor extension**

- Only the permissions it uses, each with a reason.
- What happens when the page or editor it depends on changes.
- A way to switch it off for one site or project.

**A bot or AI agent**

- A list of what it may do alone, and what needs a yes from a person.
- An off switch, and a record of what it did.
- A few fixed test conversations to run after every change.

**A device**

- Safe behaviour when power or connection drops.
- An update that can fail without leaving the device dead.
- A way to reset it, and to wipe the owner's data before selling it.

**Infrastructure**

- A preview of every change before it happens.
- Protection against deleting the database by accident.
- A cost estimate, and a way to rebuild it all from the files.

**A public website**

- A page for "not found" and for "something broke" that helps people go on.
- Title, description and preview picture for each page, so it looks right in search and when shared.
- A way to contact someone.
- Privacy policy and terms, if it collects anything.
- Protection against junk on every open form.

**An API or back end**

- A health check.
- Limits per caller.
- Clear errors with the right codes.
- A way to change it without breaking people who already use it.
- Logs that let you follow one request, with no private data in them.

**A library or command-line tool**

- A first example that works when copied.
- Help text and useful errors.
- A licence, a version number and a list of changes.

**A script or data project**

- A way to run it again and get the same result.
- A check on the input before it does an hour of work.
- Carrying on after a failure instead of starting over.

**A school or practice project**

- Steps to run it on another computer. This is what most often fails in front of an examiner.
- Sample data.
- A short note on why it was built this way.

## 3. What must exist, and by when

Use the stage the user gave you. Everything in an earlier stage must be there first. When someone says "is this ready to launch", go through the matching stages line by line and give each line one of four answers: yes, with where you saw it; no; does not apply; or cannot tell from the code, so please check.

**Before anyone else uses it**

- It runs from the README on a clean computer.
- It is under version control, with a copy somewhere other than this computer.
- No secrets in the code, its history, or the built app.
- Main journeys work from start to finish.

**Before strangers use it**

- Every request for data checks on the server who is asking.
- Database and storage rules are closed by default.
- Limits on sign-in and on anything that costs money, and a hard spending cap.
- Test and live systems have separate data and separate keys.
- Backups run by themselves, are kept apart from the data, and have been restored once as a test.
- People see a helpful message when something fails, and the owner gets told.
- Each release has a version, and the owner can put back the previous one in minutes.
- People can delete their account and data.
- Privacy policy that matches what the code does.
- Debug pages, test accounts, default passwords and sample data are gone.
- Main journeys have tests.

**Before it takes money**

- Card details go straight to the payment provider and never touch this project.
- The server works out the price. Nothing the browser sends can change it.
- Paid access starts only after the provider confirms, and every message from the provider has its signature checked.
- The same message arriving twice does not charge, credit or ship twice.
- Someone who paid but lost connection still gets what they bought.
- Failed payments, failed renewals, refunds, cancellations and disputes each have a defined result.
- The server checks what people have paid for each time, not only the screen.
- Test keys and live keys are kept apart, and live keys are only on the server.
- Limits on payment attempts, because thieves use open payment pages to test stolen cards.
- People get a receipt, can see what they pay for, and can cancel without writing to anyone.
- The owner can compare the provider's records with the project's own.
- Someone has made one real purchase and one real refund from start to finish.
- The store's current rules on selling digital goods have been checked, if it is a phone app.
- Tax has been checked for the countries it sells to. This is one for an accountant.

**Can usually wait**

- Handling far more users than expected this year.
- Dashboards, detailed analytics and admin tools for jobs done once a month by hand.
- Several languages, if today's users share one.
- Splitting the project into services.

Say so when people worry about these too early. "You do not need this yet" is a useful answer.
