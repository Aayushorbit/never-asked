# File layouts

Contents: 1. report.md, 2. map.md, 3. decisions.md, 4. requests.md

Never write a secret's value in any of them. Name the function as well as the file, because line numbers move.

## 1. report.md

One page. Leave out a section only if it is empty.

```markdown
# Report: Corner Shop

15 January 2026, commit `a1b2c3d`. Stage: about to launch.

## In short

A website where people order from one shop. Browsing works well. **Do not take real payments yet:** the browser decides the price (1).

## What you have

9 screens, 14 ways in, 5 tables, 3 outside services, 1 nightly job, 6 tests. The full list is in `map.md`.

## What you were missing

1. A way to reset a password (6).

2. Backups (7).

3. Any sign that a payment failed (9).

## What was done

1. Prices now come from the server (1). A test that changes the price is refused.

2. Sign-in stops after 5 wrong passwords (3). Tested.

## What is still open

**High:** 6, 7, 9. **Medium:** 10 to 14. **Low:** 15 to 18.

**On purpose:** 8, guests can order without an account.

## Not checked

The `legacy/` folder. Your billing settings, which I cannot see.

## Rating: 7 out of 10 (was 3)

| Area | Score | Main reason |
|---|---|---|
| Security and privacy | 8 | No way to reset a password |
| Robustness | 5 | No backups |

**To reach 9:** do 6, 7 and 9. This is a guide to what was inspected, not a certificate.

## What to do now

1. ☐ Turn on daily backups (7). **Only you can do this**, in your database settings. 5 minutes.

2. ☐ Add password reset (6). **I can do this.**

3. ☐ Email you when a payment fails (9). **I can do this**, once you give me an address.

**Shall I start with step 2 while you do step 1?**
```

Give a time only for steps the user does, and only if you can judge it.

## 2. map.md

Use Mermaid for the chart, because GitHub draws it. At most about 20 boxes, plain names, arrows for the journeys. After step 3, mark boxes with Critical or High findings in words as well as colour.

````markdown
# Map: Corner Shop

Kind: website with accounts and payments. Inspected at commit `a1b2c3d` on 2026-01-15. Rating: 3 out of 10.

```mermaid
flowchart LR
  user([Customer]) --> login[Sign in]
  user --> shop[Browse shop]
  shop --> pay["Checkout<br/>1 critical"]
  pay --> stripe[(Stripe)]
  login --> db[(Database)]
  pay --> db
  classDef critical stroke:#c0392b,stroke-width:3px
  class pay critical
```

## Pieces

| Group | Pieces | State |
|---|---|---|
| Screens or commands | Home, Shop, Basket, Checkout, Orders | Orders half built |
| Ways in | 14 endpoints, listed below | 2 unused |
| Parts | `cart`, `prices`, `auth`, `mail` | Work |
| Data | users, orders, products, sessions | sessions never cleaned |
| Outside services | Stripe, Resend | Work |
| Background work | Nightly stock update | Not checked |
| Settings and keys | 7 settings, 3 of them secret | 1 secret in code |
| Languages and packages | TypeScript, 41 packages | 2 out of support |
| Build | `npm run build` | Works from a clean copy |
| Version control | Git on GitHub, 1 branch | 3 files not committed |
| Tests and automatic checks | 6 tests | Checkout has none |
| Release | Vercel, on every push | No way back noted |
| Documents | README | Setup steps out of date |

## Areas

| Area | Inspected | Found |
|---|---|---|
| 1. Security and privacy | Yes | 1 critical, 2 high |
| 7. Screens | From code only | 2 medium |
| 9. Speed | Yes | Nothing worth raising |

## Findings

1. Critical. The browser decides the price. `src/checkout.ts`, `createOrder()`

Not read: `legacy/`, 40 files.
````

Name every piece. If a group has more than about 15, give the number in the table and list the names below it.

## 3. decisions.md

```markdown
# Decisions

Stage: about to launch (2026-01-15)

## Rules for this project

1. Closed accounts keep invoices for the tax records. Everything else goes within 30 days.

## Answers

| No. | Date | Finding | Where | Level | Answer | Reason |
|---|---|---|---|---|---|---|
| 1 | 2026-01-15 | Browser decides the price | src/checkout.ts, `createOrder()` | Critical | Done | |
| 6 | 2026-01-15 | No password reset | Never built | High | Approved | By email link |
| 7 | 2026-01-15 | No backups | Never built | High | Later | After launch |
| 8 | 2026-01-15 | Guests can order | src/checkout.ts | Medium | On purpose | Fewer steps to buy |
```

Answers are Approved, Done, Later or On purpose. Write the answer to every choice under "Rules" too, in the user's own words where you can. It is often written down nowhere else.

## 4. requests.md

Each request can be pasted into any AI coding tool, now or months from now. Say what to build, the rules, the files to use and how to tell it is done. Delete it once the work is done.

```markdown
## 6. Let people reset a forgotten password

Why: people who forget their password cannot get back in.

Add a password reset. Email a link that works once and expires after 30 minutes.
Show the same message whether or not the email has an account. Allow 5 requests
an hour for each address. Send it with `src/mail.ts`, and follow the style of
`src/auth/login.ts`.

Done when: a new link works once, a used or expired link is refused with a clear
message, and each case has a test.
```
