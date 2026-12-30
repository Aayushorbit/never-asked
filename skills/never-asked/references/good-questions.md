# Writing good questions

A good question takes ten seconds to answer, even for someone who has never opened the file. It has four parts: what happens, where, why it matters, and what they can choose. Each choice has one good point and one cost.

## Something missing

> **10. People who forget their password can never get back in.** `src/auth/` has sign-up and sign-in, but no reset. The first one who forgets will have to write to you.
>
> 1. Add a reset link by email (Recommended). Good: works for everyone. Cost: one new page.
>
> 2. Sign in with Google instead. Good: no passwords. Cost: leaves out people without Google.
>
> 3. Later. Good: no work now. Cost: you reset each one by hand.

Why it works: it says who will need it and when.

## A problem

> **1. Anyone who signs in can see every customer's card number.** `get_customer()` in `app/app.py` never checks who is asking. Changing the number in the address is enough.
>
> 1. Show people only their own record (Recommended). Good: closes the hole. Cost: staff need their own page.
>
> 2. Staff only. Good: simple. Cost: customers cannot see their own details.
>
> 3. This is on purpose. Tell me why, and I will not ask again.

Why it works: it starts with the result, not the technical name.

## A choice nobody made

> **14. When someone deletes their account, their photos stay forever.** `deleteAccount()` in `src/account.ts` removes only the profile. Was that intended?
>
> 1. Delete photos after 30 days (Recommended). Good: people can change their mind. Cost: a daily clean-up job.
>
> 2. Delete at once. Good: easy to promise. Cost: no undo.
>
> 3. Keep them. Good: no work. Cost: your privacy policy must say so.

Why it works: it does not pretend there is a bug. It hands a silent choice back to the owner.

## Design or wording

> **19. When sign-up fails, people see "not found".** `reg_customer()` in `app/app.py` says this whatever went wrong. They will think your site is broken.
>
> 1. Say what went wrong and what to do (Recommended). Good: people fix it themselves. Cost: one message per case.
>
> 2. One general message. Good: quick. Cost: people still get stuck.

Why it works: it names who gets stuck, instead of saying the design is poor.

## Something the code cannot show

> **8. Does your AI key have a spending limit?** `src/ai.ts` calls a paid service, and I cannot see your billing from here. If the key leaks, nothing may stop the cost.
>
> 1. Not sure, show me where to check (Recommended). Good: settles it. Cost: two minutes.
>
> 2. Yes, a hard limit.
>
> 3. No, or only an alert.

Why it works: it admits what you do not know, and "not sure" is a fine answer.

## Several findings with one cause

> **12. Nine pages crash when the internet drops.** They all use `fetchData()` in `src/api.ts`, which ignores failed requests.
>
> 1. Show a "Try again" button (Recommended). Good: one change fixes all nine. Cost: people still have to wait.
>
> 2. Show the last saved version. Good: works offline. Cost: more work.

Why it works: one question instead of nine.

## A big choice

When the answer is hard to undo, show the pros and cons first. Keep each cell to a few words.

> **9. Your data is in one file, and two servers cannot share it** (`config.py`). You expect 5,000 users by summer.
>
> | Choice | Pros | Cons |
> |---|---|---|
> | 1. Hosted database now (Recommended) | Room to grow, backups usually included | Monthly bill, a few days' work |
> | 2. Stay with the file | Free, nothing to do | One server only, you make backups |
> | 3. Move later | Decide when you know more | Harder with more data |

Why it works: leaving things alone is a real choice too.

## Too long, too short, right

**Too long.** "While reviewing the authentication module I noticed that the login endpoint does not currently implement any form of rate limiting, which is generally considered a best practice because without it..."

**Too short.** "No rate limit, login.ts."

**Right.** "**9. Someone can try passwords forever.** `login()` in `src/auth/login.ts` has no limit."

## Questions to avoid

| Bad question | What is wrong | Better |
|---|---|---|
| "Your code has an IDOR vulnerability. Fix it?" | Jargon, no place, no result | "Anyone who signs in can see every customer's card number." |
| "Should I improve error handling?" | Too vague to answer | Name the place and what people see today |
| "Do you want your app to be secure?" | Only one possible answer | Ask how, when there are real options |
| "You have no monitoring, analytics or docs. Add them?" | Tied to nobody | Pick the one that matters now, and say who gets hurt |
| "Is this file used?" | You can check | Check, then say "Nothing uses this file. Delete it?" |
| "This could be a problem in some cases." | You have not checked | Go back to step 3, or say what is unconfirmed |

## Tone

1. No drama. "Anyone can read this" is enough.
2. No blame. The user may not have written it.
3. If something is done well and it bears on the answer, say so.
