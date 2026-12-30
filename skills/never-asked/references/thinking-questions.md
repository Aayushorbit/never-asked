# Thinking questions

These turn silent choices into questions, under the ten areas in SKILL.md. They are starting points, not a script.

Rules:

- **Tie each one to something you saw.** Name the file and what it does today. If you cannot, do not ask it.
- **Say what happens now, then ask what should happen.** People find it easier to react than to imagine.
- **Offer real choices**, each with what it gains and what it costs.
- **Ask one to three per area.** Pick those where the answer would change the code.
- **Skip what is too early.** A learning project does not need a plan for a million users.

## 1. Security and privacy

- Who should be able to see this: the owner, their team, anyone signed in, or everyone?
- If a staff account were stolen tomorrow, what could that person reach?
- Do you need to store this at all? What you do not keep cannot leak.
- How long should it be kept, and who removes it?
- If someone asked for all their data, or asked you to delete it, what would you do today?

## 2. Money

- What does one active user cost you in a month, and who pays when they use ten times more?
- What should happen at the limit: stop, slow down, or keep going and tell you?
- When a payment fails, should people lose access at once or get a few days?
- What do people keep when they stop paying?
- Which free feature could someone misuse to run up your costs?

## 3. Features

- If you could keep only three features, which would they be? What does that say about the others?
- This one looks half built. Finish it, hide it, or remove it?
- What should a new person manage to do in their first two minutes?
- Which feature does nobody use, and how would you know?
- The README promises this and the code does not do it. Which one should change?

## 4. Robustness

- If this service went down for an hour, what should people still be able to do?
- If the database vanished tonight, how much could you lose, and how long to get it back?
- How would you find out something broke: from an alert, or from an angry message?
- If two people edit this at once, whose change should win?
- Which failure would embarrass you most? Is anything watching for it?

## 5. Structure

- What are you most likely to change in the next three months? How many files would that touch today?
- Which part would you be afraid to touch, and why?
- This rule lives in four places. Which one is the real one?
- If a new person joined, where would they get lost first?
- Is this one product or two that share a folder?

## 6. Language and packages

- Why this language or framework, and is that reason still true?
- If this package stopped being maintained, what would you do?
- How tied are you to this provider, and does that matter to you?
- This version stops getting fixes soon. Upgrade now, plan a date, or accept the risk?

## 7. Screens

- What is the one thing you want people to do on this screen? Does the screen make that plain?
- What does someone see on their very first visit, before they have added anything?
- Who is this for, and would they manage it one-handed, in bright sun, or with large text switched on?
- This action cannot be undone. Should people confirm it, or be able to undo it?
- These two screens do the same job in different ways. Which one should win?

## 8. Wording

- How should it sound: like a friend, a colleague, or a bank? Does the text agree with itself?
- When this fails, what does the person need to know to carry on?
- You call this two different things. Which word do your users say?
- Is this promise true today, in every case?
- Which languages do your users read, and what happens to people who do not read this one?

## 9. Speed

- How many users or records do you expect in a year? This starts to slow down at about N.
- Which screen must feel instant, and which can take a few seconds?
- Should this work on a slow phone or a bad connection?
- Is it better to show slightly old data at once, or fresh data after a wait?
- This work runs every time. Would once a day do?

## 10. Build and version control

- If this computer died tonight, what would you lose?
- Could someone else build and release this from the README alone?
- Which exact version are people using right now, and how do you know?
- If today's release is broken, how do you go back, and how long does it take?
- Who else holds the keys, the domain and the store account?
- What must pass before a change reaches real users?
