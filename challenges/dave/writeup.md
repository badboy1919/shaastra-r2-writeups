# Judgment Day (osint/dave)

**Flag:** `Shaastra{end.of.the.world.secret}`

**How:**
1. Resume PDF links `github.com/Dave-Synthmort`. Profile has `genesis` repo (former internal codename TECHCOM).
2. Closed PR #1 (branch `local-config`, deleted after "oops" commit) once committed `.env` with `TECHCOM_RELEASE_KEY=sealed:...`. Recoverable via `refs/pull/1/head`.
3. `genesis/vault.py` unseal key hint: date DDMMYYYY "the day it all started" = DOB 29 Aug 1997.
4. `python unseal.py` → flag.

**Commands or Solver:**
```
git clone https://github.com/Dave-Synthmort/genesis
git fetch origin "+refs/pull/1/head:pr1"
git show 7932ddb:.env        # leaked sealed blob
# key = 29081997 (DDMMYYYY of born 29 Aug 1997)
python unseal.py
```

**Fix:** Never commit `.env`; use pre-commit secret scanning (gitleaks).
