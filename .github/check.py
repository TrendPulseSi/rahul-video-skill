"""Fails if a file looks like it holds a password, key or customer data."""
import pathlib, re, sys

SECRETS = {
    "private key": r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
    "GitHub token": r"\bgh[pousr]_[A-Za-z0-9]{30,}|\bgithub_pat_\w{40,}",
    "Stripe key": r"\b[sr]k_(live|test)_[A-Za-z0-9]{16,}|\bwhsec_[A-Za-z0-9]{16,}",
    "Resend key": r"\bre_[A-Za-z0-9]{8,}_[A-Za-z0-9]{8,}",
    "AWS key": r"\bAKIA[0-9A-Z]{16}\b",
    "Google key": r"\bAIza[0-9A-Za-z_-]{35}\b",
    "AI service key": r"\bsk-[A-Za-z0-9_-]{24,}",
    "password hash": r"\"password_hash\"\s*:",
}
NAMES = re.compile(r"(^\.env)|\.(pem|key|db|sqlite3?)$|backup.*\.json$", re.I)
found = []
for f in pathlib.Path(".").rglob("*"):
    if not f.is_file() or ".git" in f.parts or "node_modules" in f.parts:
        continue
    if NAMES.search(f.name):
        found.append(f"{f}: this kind of file should not be here")
    if f.name == "check.py" or f.stat().st_size > 2_000_000:
        continue
    text = f.read_text(errors="ignore")
    found += [f"{f}: possible {label}" for label, p in SECRETS.items() if re.search(p, text)]
print("\n".join(found) or "Nothing private found.")
sys.exit(bool(found))
