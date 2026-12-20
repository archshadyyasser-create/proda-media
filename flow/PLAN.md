# Google Flow: shared plan for every task (read before using Flow)

Shady, 20 Dec 2026: "نسق مع باقي المهام وجدول الشغل بناءا على الاولويات وتجديد رصيد الحسابات".
Several tasks use the same built-in browser and the same six Flow accounts (Lama daily reel, PRODA Family Night,
hook reels, Dal episodes, AI radar tests). On 20 Dec they collided: one session spent another's credits mid-job and
one session pressed "Sign out of all accounts", which logged every account out. This file is the single plan; every
task that generates in Flow reads it first and writes its claim in `flow/LEDGER.md`.

## Accounts (checked 20 Dec 2026, Riyadh time)
| /u/ | account | refresh | note |
|---|---|---|---|
| 0 | info@proda-sa.com | overnight ("AI credits", time not shown) | check the credits card |
| 1 | arch.shady.yasser@gmail.com | 03:50 | |
| 2 | shady.y.ksa@gmail.com | 13:03 | |
| 3 | sh.yasser@proda-sa.com | overnight ("AI credits") | 5 s Omni Flash 720p cost 15 here on 20 Dec |
| 4 | proda.smedia@gmail.com | 11:56 | |
| 5 | jemyted69@gmail.com | 11:57 | |
50 free credits each per day. Omni Flash 720p = 3 credits/s. Images are free. Free video generation is blocked about 17:00-20:00.
Confirm the account name in the avatar menu before generating: the /u/N order changes when an account signs in again.

## Priority (who gets the credits)
1. A post already in Metricool or with a fixed slot in the next 3 days that still needs a clip (a Lama reel slot, a hook reel, a Dal episode).
2. Work Shady is waiting for (e.g. PRODA Family Night final film).
3. The next Lama idea (`lama/auto/queue.json`, earliest slot first).
4. Tests and experiments (AI radar): images only, video only from leftovers after 1-3 are covered.
Never leave credits on an account whose refresh comes before the next run. Never take credits another task has claimed.

## Daily rhythm
| time (Riyadh) | who | accounts |
|---|---|---|
| 03:52 | one-off jobs Shady is waiting for (Family Night on 21 Dec: 30 credits on /u/1) | /u/1 |
| 04:17 | Lama run A: reel with the nearest slot, then the next idea | /u/1 (what is left), /u/0, /u/3 |
| 12:00-13:00 | hook reels / Dal / other calendar clips (chat sessions) | /u/4, /u/5 (claim first) |
| 13:17 | Lama run B: finish and prep | /u/2, plus whatever is left on /u/4, /u/5 |
| 20:05 | leftovers only (after the 17:00-20:00 block) | any account with >= 12 credits that refreshes before the next run |

## Rules for every session in the browser
- Claim before generating: add a line to `flow/LEDGER.md` (date time, task, account, credits planned), commit and push. If another task's claim on that account is less than 60 minutes old and not marked done, use another account. Mark your line `done` when finished.
- Work in your own tab (`tabs_create` then `navigate`); do not navigate a tab another task opened.
- Avatar menu: open it only to read the credits card (zoom), close with Escape. NEVER click anything in its lower half: "Sign out of all accounts" sits right under "Manage subscription". Never visit accounts.google.com/Logout or SignOutOptions buttons.
- If Flow returns 401 or redirects to /about, stop: the browser was signed out. Do not type passwords; tell Shady in one line which accounts to sign in again.
