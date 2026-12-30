<p><a href="../README.md">← Never Asked</a></p>

# What this skill is based on

What developers struggle with, and what each point changed in the skill. Notes from December 2026.

> [!NOTE]
> Many of these numbers come from companies that sell related services, or from projects that were not picked at random. Read them as signs, not as measurements of all software.

| What we found | What the skill does about it |
|---|---|
| **Code that looks right and is not.** In Stack Overflow's 2026 survey, "plausible but wrong code" was the top reason AI got in the way, and 48% trust AI tools when they can check the result. [1] | Shows the file and line for each finding, and proves each fix. |
| **Knowledge that lives only in someone's head.** 63% in the same survey struggle with incomplete information, and 61% said knowledge is trapped in people's heads. [1] | Raises choices nobody made, and writes the answers down as rules for the project. |
| **Too many warnings.** Cloudflare's first AI reviewer gave "a flood of vague suggestions". After tuning it for signal, it averages about 1.2 findings per review, and they say telling a model what not to do is where the real value is. [2] | Has a whole pass for proving findings wrong, and a list of what to drop. |
| **Checking is the new bottleneck.** Google Cloud's CTO office writes that the bottleneck "moved from the code to the people reviewing it". Google's DORA team calls the time spent checking AI output a "verification tax". [3] [4] | Turns a long review into short questions with a recommended answer. |
| **Permission checks only on the screen.** One firm's 35 audits, 24 of them on mostly AI-built apps, found missing or broken permission checks in 18, no limit on sign-in or paid calls in 19, and no automated tests in 23. [5] | Puts these first, and follows each journey to the server. |
| **Open databases.** Of 359 apps using Supabase in one scanner's 2026 data, 39.3% had a finding about table rules or exposed data. [6] | Has specific checks for Supabase and Firebase rules. |
| **Surprise bills.** A developer reported a charge of more than €54,000 in 13 hours through a browser key that could also call a paid AI service. Alerts came hours late. [7] | Has a money area, and asks about hard spending caps. |
| **Lost data.** In April 2026 an AI coding agent (Cursor, running Claude Opus 4.6) deleted the PocketOS live database in seconds. The backups were stored with the data, so they went too. The key it used was sitting in an unrelated file. [8] | Never uses keys it finds, never connects to live systems, and asks where backups are kept. |
| **Problems that stay.** A study of 302,600 AI-written commits found that 22.7% of the issues they introduced were still there in the latest version. [9] | Remembers what was put off and raises it again. |
| **Seeing the whole system.** Nvidia's Jensen Huang said in September 2026 that with AI "we're going to be better systems thinkers", while losing some finer skills. [10] | Starts with a map and the journeys, then looks at single lines. |

Reddit could not be opened directly while this was written. Complaints from Reddit and Hacker News came second-hand through Snyk's summary of user stories [11], which lists wants such as spending caps, separate test and live databases, tools that explain the code, and memory between sessions.

## Sources

1. [Tales from the 2026 Developer Survey results, Stack Overflow](https://stackoverflow.blog/2026/10/06/tales-from-the-2026-developer-survey-results/)
2. [AI code review at Cloudflare](https://blog.cloudflare.com/ai-code-review)
3. [When AI writes the code, who reviews it? Google Cloud](https://cloud.google.com/transform/when-ai-writes-the-code-who-reviews-it-cto-google-cloud)
4. [Balancing AI tensions, DORA](https://dora.dev/insights/balancing-ai-tensions/)
5. [What 24 audits found, Entalogics](https://entalogics.com/blog/vibe-coded-app-security-what-24-audits-found)
6. [2026 security study, Vibe App Scanner](https://vibeappscanner.com/blog/vibe-coded-app-security-report-2026)
7. [Unexpected €54k billing spike, Google AI Developers Forum](https://discuss.ai.google.dev/t/unexpected-54k-billing-spike-in-13-hours-firebase-browser-key-without-api-restrictions-used-for-gemini-requests/140262)
8. [Five lessons from the PocketOS deletion, Mondoo](https://mondoo.com/blog/5-lessons-from-9-seconds-ai-agent-deleted-production-database)
9. [Debt Behind the AI Boom, arXiv 2603.28592](https://arxiv.org/abs/2603.28592)
10. [Jensen Huang on AI agents and engineers, The New Stack](https://thenewstack.io/huang-ai-agents-engineers/)
11. [What users want when vibe coding, Snyk](https://snyk.io/articles/what-users-want-when-vibe-coding/)

The advice on Firebase and Gemini keys follows [Google's own page on Firebase API keys](https://firebase.google.com/docs/projects/api-keys).
