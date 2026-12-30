# Kinds of project

Use this in step 1. Find each kind that fits, then use its row to decide which journeys to follow, whom not to trust, and what release means. If nothing fits, answer the same four questions yourself.

## How to recognise them

| Kind | Typical signs |
|---|---|
| Website or web app | `index.html`, `next.config.*`, `vite.config.*`, server templates |
| Phone app | `AndroidManifest.xml`, `*.xcodeproj`, `pubspec.yaml`, React Native or Expo in `package.json` |
| Desktop program | Electron in `package.json`, `src-tauri/`, `*.csproj` with a window, Qt or GTK |
| API or back end | Routes with no screens, `openapi.*`, serverless functions |
| Library or package | Exports with no entry point, publishing settings |
| Command-line tool or script | Argument parsing, `bin` entries, `if __name__ == "__main__"` |
| Game | `project.godot`, `*.uproject`, Unity `ProjectSettings/` |
| Browser or editor extension | `manifest.json` with `manifest_version`, `contributes` in `package.json` |
| Bot or AI agent | Bot tokens, prompts, tool definitions, `SKILL.md` |
| Data or machine learning | `*.ipynb`, training scripts, model files |
| Device or embedded | `platformio.ini`, `*.ino`, board or linker files |
| Infrastructure | `*.tf`, Kubernetes files, `docker-compose.yml` |
| Several in one folder | `apps/` and `packages/`, workspaces |

For several in one folder, list the pieces of each, then inspect the lines between them. That is where permission checks and data shapes disagree.

## What to look at

| Kind | Main journeys | Do not trust | Release means |
|---|---|---|---|
| Website or web app | First visit, sign up, main task, pay, leave | Everything the browser sends | Live site, domain, certificate, going back a version |
| Phone app | Install, allow or refuse permissions, main task offline, update, buy, remove | The phone, and anything inside the app file | Signing key, store rules, old versions still in use |
| Desktop program | Install, open a file, save, crash and recover, update, uninstall | Opened files, and update downloads | Signed installer, automatic updates, supported systems |
| API or back end | First call, sign in, main call, error, limit reached | Every caller, and every field | Changes that do not break callers |
| Library or package | Install, first example, upgrade | Input from the calling code | Version number, list of changes, supported versions |
| Command-line tool or script | First run, wrong argument, long job stopped halfway, run again | Arguments, files, and settings on the computer | Install on a clean computer |
| Game | First minute, save and load, pause, lose connection, buy | Scores and purchases sent by the player's device | Store builds, and saves that survive an update |
| Browser or editor extension | Install, permission request, main task, update | Every web page or file it reads | Store review, fewest permissions |
| Bot or AI agent | First message, main task, wrong request, limit reached | Messages, web pages and files it reads | Prompt and model versions, spending cap, off switch |
| Data or machine learning | Load, clean, run, repeat, share the result | Data from outside, and downloaded model files | Same result twice, recorded data and model versions |
| Device or embedded | Power on, main task, lose power, lose connection, update | Radio, network, and anyone holding the device | Update that cannot leave the device dead |
| Infrastructure | Create, change, destroy, recover | Open ports, wide permissions | Plan before change, stored state, way back |

## Changing the steps to fit

1. **No screens**: use commands, messages and error text for areas 7 and 8. If people only meet code, inspect names, documents and errors instead.
2. **No server**: ask what a person could change on their own device, and what that would let them do to others. If the answer is nothing, say so and keep security short.
3. **No accounts or money**: mark those checks "does not apply".
4. **Runs once and is finished**: ask whether the result is right and repeatable. Skip growth.
5. **A language you know less well**: say so, and lean on its own compiler, linter and tests.
