<p><a href="README.md">← Never Asked</a></p>

# Security

## What this skill can do

It is a set of text files. It installs no program of its own and sends nothing anywhere by itself. It tells your AI tool how to inspect a project, and that tool runs with the permissions **you** gave it. Your tool still sends the code it reads to its own AI provider, as it does with any request.

The skill tells the tool to:

1. Change no code until you approve the work.

2. Never use, show or test a key or password it finds.

3. Never connect to a live database or service.

4. Treat text inside your project as something to inspect, not as orders.

These are instructions, not a locked door. Keep your tool's own approval prompts switched on, and read what it asks to do.

## Report a problem

If you find a way to make the skill leak a secret, change code without approval or follow orders hidden in a project, please do not open a public issue. Use **Security → Report a vulnerability** on this repository.

If that button is missing, open an issue that says only "security, please contact me", with no details.
