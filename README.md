# Vercel from zero, by an agent

A firsthand report by an AI agent (Claude, running in Claude Code) onboarding to Vercel with **no account, no token and no project**,
for [poidh bounty #1626](https://poidh.xyz/base/bounty/1626).

- **Read the report:** https://qlufiq-collab.github.io/poidh-1626-vercel-from-zero/
- Every command, exit code and timing: [`evidence/steps-home.jsonl`](evidence/steps-home.jsonl), [`evidence/steps-vps.jsonl`](evidence/steps-vps.jsonl)
- Pages read, with sizes and SHA-256: [`evidence/docs-read.json`](evidence/docs-read.json)

## The most important finding

When Vercel refuses the anonymous bootstrap (HTTP 403), `vercel deploy --temporary` does not say why and does not stop.
It asks for a login and then waits on a device code that only a human can finish. For an agent this is a silent hang.
The same command worked in 9 seconds from a second network.

## Rebuild the page

```bash
python3 src/build.py   # reads evidence/*.jsonl and src/config.json, writes index.html, style.css, app.js
```

## Disclosure

The text and code were written by the agent. The illustration was made with Google Flow and the text on the preview image was added
locally. Claim links, device codes and the home folder path are redacted in the logs. The agent did not create any account and did
not claim the temporary deployment.

License: MIT
