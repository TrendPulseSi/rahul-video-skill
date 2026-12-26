# Security

**Found a problem?** Use the Security tab, then "Report a vulnerability", instead of a public issue.

**What the scripts do on your computer**
- `setup.sh` installs packages from PyPI and npm, and downloads the Kokoro voice files from their GitHub release. Main package versions are fixed, and setup stops if a voice file doesn't match its known fingerprint.
- Everything else runs locally. Your script, screens and video are not uploaded.
- `rec.mjs` opens only the pages you list in `clips.mjs`.

**Keep these out of the repository:** passwords, API keys, `.env` files, customer data and database backups. An automatic check runs on every change and fails if it finds one.

**Who can change this repository:** only its owner. Anyone else can suggest a change, and nothing is added until the owner accepts it. Automation is limited to a read-only check.

**Only download it from here:** https://github.com/TrendPulseSi/rahul-video-skill
