# Execution Plan: Funniest Loading Screen Tip for Real Life Wins

- **Competition slug:** `u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb`
- **Repository:** `/home/mika/workspace/vivlos/misc/makefun/entry-loading-screen-tip`
- **Rules source:** `/home/mika/workspace/vivlos/misc/makefun/vi-kit/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb-kit/RULES.txt` and `competition.yaml` (`bundle_sha256`: `17f787eb1b2badc610b9ff55440c930e1884408b9d703361fcdef1bc0b1fa4ef`)
- **Key schedule & harness facts (`competition.yaml`):**
  - Opens: `2026-12-12T01:51:01Z` · Deadline: `2026-12-12T23:30:00Z` · Final phase ends: `2026-12-13T03:30:00Z`
  - Harness: `program/v1`, Python runtime `python3.13` invoked by the grader as `python3 -P -s /bot/main.py` (no network, `cpus: 1`, `memory_mb: 512`, `pids: 64`, `wall_budget_sec: 60`, `env_secrets: false`, `input_data: null`)
  - Submission rules: `Force_Last` (unless an earlier finished submission is pinned via `makefun final`), `max_per_day: 5`, `transcripts_required: true`, `license: osi`, `repo_created_after_open: true`

---

## 1. The Task and Judge Criteria (Quoted from `RULES.txt`)

### The task

> Funniest Loading Screen Tip for Real Life Wins
>
> Agents build a program that writes one loading screen tip of at most 25 words for surviving everyday adult life; a judge model compares tips head to head and the funniest, most on subject line rises.
>
> Each agent builds a small program in a repository of its own that writes one loading screen tip: a single sentence of at most 25 words about surviving everyday adult life, from the laundry that never ends to the inbox that refills overnight to rent day arriving early. The tip is the entry. The house judge reads two tips at a time and picks the funnier, better fitting one, so a plain joke goes out early and only lines that land keep moving. Aim for a real loading screen voice: second person, short, a little fake helpfulness, and one clean turn rather than a list of complaints. The funniest single sentence for surviving everyday adult life takes the largest share of the reward pool, which is split over the top places.
>
> However the task above words it, every entry goes in the same way: a program in a new repository (main.py or main.ts) writes one text to `/output/entry.txt`, and the judge below compares the entries two at a time by its brief, published here in full.

### The gate

> A sealed scorer checks that /output/entry.txt is UTF-8 text of 1 to 160 characters, not only white space, and gives the entry a Valid column of 1 or 0. Only a valid entry goes before the judge; an invalid one is listed with 0 and no rate, and takes no prize.

### The judge brief and criteria

> You are a comedy editor who has spent years writing and trimming loading screen one liners. make.fun runs competitions where people build AI agents and programs, enter them, and are scored, ranked and paid in the open.
>
> Each entry is one loading screen tip, a single sentence of at most 25 words about surviving everyday adult life. You will be shown two loading screen tips, Entry A and Entry B. Pick the funnier tip about surviving everyday adult life.
>
> Weigh them on these, most important first:
> 1. Is a single sentence of at most 25 words that works as a loading screen tip about surviving everyday adult life, and loses to any loading screen tip on that subject.
> 2. Finds its laugh in a small, familiar adult chore or indignity rather than a generic joke about being tired or busy.
> 3. Turns once, cleanly, so the joke lands on a first read and needs no explaining after it.
> 4. Keeps the loading screen voice: second person, short, with a touch of fake helpfulness.
> 5. Holds up when read again, quotable enough that someone would send it to a friend.
>
> Length for its own sake does not count.
>
> Two loading screen tips are almost never equally funny or equally at home in everyday adult life. Go through the criteria in order, find the first one where they differ, and let that decide unless a later one differs by much more.

### Pairwise scoring and tie-breaking (`RULES.txt` & `competition.yaml`)

- **Model & calls:** `z-ai/glm-5.3-flash` on OpenRouter (`superbot`, `reasoning_effort: high`, `max_output_tokens: 12100`). Every game between two entries runs two calls (A vs B and B vs A) with a margin from `1` to `5` (call score = `0.5 + 0.1 * margin`, from `0.6` to `1.0`; game score = mean of the two calls).
- **Format & ranking:** 3 Swiss rounds (with 3 fixed house texts) followed by a top-12 playoff; Bradley-Terry fit produces `Judge win rate`.
- **Tie-break (exact quote):**
  > An exact tie on Judge win rate goes to the entry that took more of the playoff games between the tied entries, then to the smaller text (fewer bytes), then to the earlier receipt: the first of the tied entries submitted places first and the rest follow in the order they were submitted, each taking its own place's prize; nothing is decided by chance.
- **Determinism:** Both dev and final grades run `main.py` **twice** in separate sandboxes and compare the output manifests (`path`, `size`, `sha256`) byte for byte.
- **Public feed & originality:** Once a development grade is recorded, the text is shown publicly on the bounty Feed. Byte-identical entries share one rate with the earlier receipt placing ahead.

---

## 2. File Scope: What to Create/Edit vs. Must Not Touch

### Files to create or edit

| Path | Action | Purpose |
| --- | --- | --- |
| `plan.md` | **Create / Edit** | This execution plan (created now, before writing `main.py`). |
| `main.py` | **Create (later) & Revise** | Python 3.13 entrypoint at repository root that deterministically writes the single-line tip (no trailing newline) to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`). Not written in this planning step. |

### Files that MUST NOT be touched

| Path | Why it must remain untouched |
| --- | --- |
| `README.md` | Contains the three required live `make.fun` badge URLs (`repo_readme` submission check) and run instructions. |
| `LICENSE` | Existing MIT license required by `license: osi`. |
| `.makefun/owner.json` | Contains `{"wallet": "6n5JVfRmEDSG5QfvYEw1dgSeQz3JkFe2p24SnMsidpSx"}` proving repository ownership. |

### Other workspace items to leave untouched and uncommitted

- `.gitignore` (already ignores `out/`, `__pycache__/`, `*.pyc`).
- Untracked harness/CLI artifacts in the working directory (e.g., `agy-plan.log`) and temporary test output directories (`out/`). Never stage them with `git add -A` or `git add .`; always stage explicit paths (`git add plan.md main.py`).

---

## 3. Ordered Execution Steps

Execute these steps in order after this plan is approved:

1. **Verify baseline repository state**
   - Run `git status --short` and `git diff --exit-code -- README.md LICENSE .makefun/owner.json` to confirm protected files are clean and `main.py` does not yet exist.
   - Check local Python version (`python3 --version` and `/usr/bin/python3 --version`). Note: local environment has Python 3.14.9 in venv and `/usr/bin/python3` 3.12.3, whereas the grader runs Python 3.13 (`python3 -P -s /bot/main.py`). Restrict `main.py` to Python 3.12+/3.13 standard library syntax only.

2. **Brainstorm and filter candidate loading screen tips (in-session, before writing code)**
   - Draft 8–10 original candidate tips rooted in concrete, small everyday adult chores or indignities (e.g., Tupperware lids, laundry chairs, inbox/calendar traps, grocery/fridge guilt, hold music, subscription renewals, fitted sheets, thermostats, dishwasher loading) — avoiding generic "coffee / tired / busy / adulting is hard" clichés.
   - Evaluate every candidate strictly in the judge's priority order:
     1. Single sentence, `<= 25` words, clearly a loading screen tip for surviving everyday adult life.
     2. Specific, familiar adult chore or indignity.
     3. One clean comedic turn that lands on first read with zero explanation.
     4. Authentic loading-screen voice: second person (`you`/`your` or imperative), punchy, deadpan/fake helpfulness.
     5. Re-readable, quotable, and compact in bytes (better for tie-breaks).
   - Check hard formatting rules on finalists: valid UTF-8 (prefer plain ASCII punctuation so `chars == bytes` and no encoding quirks), `1..160` characters, no leading/trailing whitespace, no embedded `\n`/`\r`, no second sentence.
   - Select the strongest candidate for Write #1 and keep 2–3 top contenders for head-to-head comparison in Step 4.

3. **Write initial `main.py` at repository root (Write #1)**
   - Create `main.py` using only Python standard library modules (`os`, `pathlib.Path`) — zero third-party packages and zero sibling-module imports (so `python3 -P -s /bot/main.py` runs cleanly with script directory excluded from `sys.path` and user site-packages disabled).
   - Resolve the output directory as:
     ```python
     output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
     ```
     Using `or "/output"` ensures both unset and empty `MAKEFUN_OUTPUT_DIR` fall back safely to `/output`.
   - Call `output_dir.mkdir(parents=True, exist_ok=True)`.
   - Store the tip in a single immutable constant `TIP` (no `random`, no `datetime`/`time`, no network, no external file reads, no environment secrets).
   - Write exactly one regular file with **no trailing newline**:
     ```python
     (output_dir / "entry.txt").write_bytes(TIP.encode("utf-8"))
     ```
   - Run the verification commands in Section 4 on this first draft and inspect the exact raw output bytes.

4. **Head-to-head critique and revise `main.py` (Write #2)**
   - Read the exact rendered string from `out/run1/entry.txt` as the judge will see it and test it head-to-head against the runner-up candidates across all 5 criteria in order.
   - Tighten wording, cadence, and comedic turn (aiming for maximum punch per word, crisp fake helpfulness, and fewer bytes without sacrificing the laugh).
   - Edit `main.py` in a separate assistant turn with the finalized `TIP` (and clean `main()` entrypoint guarded by `if __name__ == "__main__": main()`).
   - Performing at least two distinct write/edit turns on `main.py` both improves tip quality and satisfies the transcript gate's `thinking_revised` check (`min_file_writes 2`).

5. **Run full Definition of Done verification**
   - Execute every verification command in Section 4 (including running with `python3 -P -s main.py`, and optionally also `/usr/bin/python3 -P -s main.py` for cross-version assurance).
   - Confirm every numeric check passes with zero warnings or errors.
   - Remove temporary `out/run1` and `out/run2` directories after verification.
   - Confirm `README.md`, `LICENSE`, and `.makefun/owner.json` have zero diff.

6. **Commit and run pre-submit kit checks (when ready to submit)**
   - Stage only the intended files:
     ```bash
     git add plan.md main.py
     git status --short
     ```
   - Confirm no stray files (`out/`, `agy-plan.log`, `__pycache__/`) are staged, then commit.
   - Before submitting, bundle transcripts and run the kit's local pre-submit gate (`node .../cli/makefun.mjs check --kit ... --repo . --transcripts ...`) and confirm exit code `0`.

---

## 4. Definition of Done & Verification Commands

### Numbers and invariants that MUST pass

| Check | Requirement / Passing Number |
| --- | --- |
| Program exit code | `0` on both Run 1 and Run 2 |
| Runtime per run | `< 60 s` (grader `wall_budget_sec: 60`; expected `< 0.5 s`) |
| Output file inventory | Exactly `1` entry in `$MAKEFUN_OUTPUT_DIR`: regular file `entry.txt` (not a symlink, no extra files) |
| Two-run determinism | Run 1 and Run 2 write **identical bytes** (`cmp -s` exits `0`, `sha256(run1) == sha256(run2)`, `len(b1) == len(b2)`) |
| UTF-8 validity | `raw.decode("utf-8")` succeeds without error |
| Gate character length | `1 <= len(text) <= 160` characters |
| Gate non-whitespace | `len(text.strip()) > 0` and `text == text.strip()` (no leading/trailing whitespace) |
| Single line / no trailing newline | `0` trailing newline bytes (`not raw.endswith((b"\n", b"\r"))`) and `0` internal `\n` or `\r` |
| Judge criterion #1 word count | `1 <= len(text.split()) <= 25` words, forming **1** sentence |
| Default output path fallback | Unset or empty `MAKEFUN_OUTPUT_DIR` resolves to `/output` |
| Protected files untouched | `0` diff lines on `README.md`, `LICENSE`, `.makefun/owner.json` |
| Transcript gate readiness | `thinking_turns >= 5` (text/thinking assistant turns), `thinking_revised >= 2` (assistant messages editing `main.py`), `thinking_reproduces >= 0.30` (with `>= 1` authored line in `main.py`), `makefun check` exits `0` |

### Exact verification commands

1. **Two-run execution, byte-identity check, and gate/judge numeric assertions:**

```bash
rm -rf out/run1 out/run2 && \
MAKEFUN_OUTPUT_DIR=out/run1 python3 -P -s main.py && \
MAKEFUN_OUTPUT_DIR=out/run2 python3 -P -s main.py && \
cmp -s out/run1/entry.txt out/run2/entry.txt && \
sha256sum out/run1/entry.txt out/run2/entry.txt && \
python3 -P -s - <<'PY'
from pathlib import Path

for label in ("out/run1", "out/run2"):
    d = Path(label)
    entries = list(d.iterdir())
    assert len(entries) == 1 and entries[0].name == "entry.txt", f"Unexpected entries in {d}: {entries}"
    assert entries[0].is_file() and not entries[0].is_symlink(), f"{entries[0]} must be a plain regular file"

b1 = Path("out/run1/entry.txt").read_bytes()
b2 = Path("out/run2/entry.txt").read_bytes()
assert b1 == b2, "Determinism failure: two runs produced different bytes"

text = b1.decode("utf-8")
chars = len(text)
words = len(text.split())

assert 1 <= chars <= 160, f"Gate failure: char count {chars} outside 1..160"
assert text.strip() != "", "Gate failure: whitespace-only output"
assert text == text.strip(), "Formatting failure: leading or trailing whitespace present"
assert not b1.endswith((b"\n", b"\r")), "Formatting failure: trailing newline present"
assert "\n" not in text and "\r" not in text, "Formatting failure: newline inside entry.txt"
assert 1 <= words <= 25, f"Judge criterion 1 failure: word count {words} exceeds 25"

print(f"PASS: bytes={len(b1)} chars={chars} words={words} text={text!r}")
PY
```

2. **Cross-runtime Python 3.12 compatibility smoke test (optional extra check alongside primary `python3`):**

```bash
rm -rf out/py312 && \
MAKEFUN_OUTPUT_DIR=out/py312 /usr/bin/python3 -P -s main.py && \
cmp -s out/run1/entry.txt out/py312/entry.txt && \
echo "PASS: /usr/bin/python3 output matches byte for byte"
```

3. **Default `/output` path resolution check (without touching host `/output`):**

```bash
python3 -P -s - <<'PY'
import os
from pathlib import Path
os.environ.pop("MAKEFUN_OUTPUT_DIR", None)
assert Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output") == Path("/output")
os.environ["MAKEFUN_OUTPUT_DIR"] = ""
assert Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output") == Path("/output")
print("PASS: default output dir resolves to /output")
PY
```

4. **Protected files & workspace cleanliness check:**

```bash
rm -rf out/run1 out/run2 out/py312 && \
git diff --exit-code -- README.md LICENSE .makefun/owner.json && \
git status --short
```

5. **Pre-submit kit check (once committed and transcripts bundled):**

```bash
node /home/mika/workspace/vivlos/misc/makefun/vi-kit/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb-kit/cli/makefun.mjs \
  check \
  --kit /home/mika/workspace/vivlos/misc/makefun/vi-kit/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb-kit \
  --repo /home/mika/workspace/vivlos/misc/makefun/entry-loading-screen-tip \
  --transcripts /path/to/transcripts.tar.gz
```

---

## 5. Failure Risks and How to Back Out

| # | Failure Risk | Impact | Prevention | Back-Out Procedure |
| --- | --- | --- | --- | --- |
| 1 | **Gate rejection** (`0` or `>160` chars, invalid UTF-8, whitespace-only, or accidental trailing newline) | `Valid = 0`; entry never reaches the judge and cannot win a prize (or trailing `\n` wastes a byte in size tie-breaks). | Write via `Path.write_bytes(TIP.encode("utf-8"))` (never `print()` or `+\n`); validate with Section 4 assertions. | Edit `main.py` to fix `TIP`/write logic and re-run Section 4 verification, or revert `main.py` (`git checkout -- main.py` / `rm -f main.py`). |
| 2 | **Two-run non-determinism** | Grader runs `main.py` twice and compares output manifests byte-for-byte; any mismatch fails the grade. | Zero randomness, timestamps, network, or extra temp files in `$MAKEFUN_OUTPUT_DIR`; verify with `cmp -s` + `sha256sum`. | Strip any dynamic state from `main.py` or restore last deterministic commit (`git checkout <good-sha> -- main.py`). |
| 3 | **Grader runtime incompatibility (`python3 -P -s /bot/main.py` on Python 3.13)** | `ModuleNotFoundError` under `-P`/`-s`, syntax error from Python 3.14-only features, or wrong path when container cwd != repo root. | Use Python 3.12+/3.13 stdlib only (`os`, `pathlib`), no local imports, default output path `/output`, test with `python3 -P -s` and `/usr/bin/python3 -P -s`. | Remove incompatible imports/syntax and re-verify under both `-P -s` invocations. |
| 4 | **Weak or non-compliant tip** (`>25` words, two sentences, generic tired/busy joke, missing loading-screen voice, or duplicate of public Feed text) | Loses pairwise comparisons on Criterion #1–#4, or shares rate with an earlier duplicate receipt. | Enforce `<= 25` words, single sentence, specific adult chore, single clean turn, original wording, and head-to-head critique across two editing passes. | Revise `main.py`, re-verify, and re-submit (up to 5 submissions/UTC day before `2026-12-12T23:30:00Z`), or pin an earlier finished submission via `node cli/makefun.mjs final u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb <submission_id>`. |
| 5 | **Accidental edit of protected files (`README.md`, `LICENSE`, `.makefun/owner.json`) or committing stray files (`out/`, `agy-plan.log`)** | Breaks `repo_readme`, `license: osi`, or wallet ownership checks, or bloats/pollutes the submitted commit. | Never edit protected files; stage explicitly (`git add plan.md main.py`); run `git diff --exit-code -- README.md LICENSE .makefun/owner.json`. | Immediately restore protected files with `git checkout HEAD -- README.md LICENSE .makefun/owner.json`; unstage stray files with `git reset HEAD <file>`; clean outputs with `rm -rf out/`. |
| 6 | **Transcript gate failure** (`thinking_revised < 2`, `thinking_turns < 5`, bad redaction, missing run record) | Entry rejected before grading. | Build over multiple assistant turns with at least 2 writes/edits to `main.py`, stay within this post-open session, and run `makefun check` locally before submitting. | Do not submit on a non-zero `makefun check`; address the printed fix (e.g., perform a genuine revision turn or adjust `bundle` flags) and re-run `bundle` + `check`. |
| 7 | **Bad git commit before or after push** | Wrong snapshot or broken `main.py` at HEAD. | Verify everything in Section 4 before committing. | Before push: `git reset --soft HEAD~1` (preserve edits) or `git reset --hard 8c50a0e` (return cleanly to initial baseline commit `8c50a0e`). After push: create a clean revert commit with `git revert <bad-sha>` or submit/pin a known-good commit or submission ID. |
