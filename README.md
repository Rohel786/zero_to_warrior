# Zero-to-Warrior: AI Mastery & Anti-Procrastination Study Engine

A strict, self-paced, terminal-backed learning environment designed for AI coding agents (such as Antigravity, Cursor, Windsurf, or Claude Code). It turns any AI assistant from a passive answer-generator into a structured **Staff Engineer Mentor & Timed Exam Proctor**—complete with progressive explanations, post-failure autopsies, idle-time detection, and automated accountability check-ins.

## Why This Exists

Most self-study attempts fail for three predictable reasons:

1. **Passive Illusion of Competence:** Reading AI summaries without writing code or passing timed tests.
2. **Bookend Procrastination:** Starting a timer, drifting away mid-session, and logging fake study hours.
3. **Silent Drop-Offs:** Skipping a day quietly until one missed morning turns into a lost month.

This workspace solves all three using plain Markdown state files (`AGENTS.md`, `SYLLABUS.md`, `PROGRESS.md`) and a zero-dependency Python accountability script (`scripts/notify.py`).

## Workspace Structure

```text
syllabus-agent/               # Root workspace (open THIS folder in your AI IDE)
├── AGENTS.md                 # Auto-loaded teacher rulebook, timers, bell & grading protocols
├── SYLLABUS.md               # Modular 7-Subject, 52-Unit roadmap (swap with any syllabus!)
├── PROGRESS.md               # Persistent state tracker (Active Unit, Resume Point, Streak, Scores)
├── README.md                 # Setup & customization guide
├── .gitignore                # Protects .env credentials and .venv/
├── .env                      # Local secrets (accountability partner phone / optional Gmail SMTP)
├── labs/                     # Sandbox demos, practice drills, and timed pytest exams
├── notes/                    # Your closed-book recall notes (unit_1_1.md, etc.)
└── scripts/
    └── notify.py             # Automated end-of-session consistency check-in script
```

## Quick Start (5-Minute Setup)

### 1. Create Folders & Virtual Environment

Open a terminal inside the project root and run:

```bash
mkdir -p labs notes scripts
python -m venv .venv
```

Activate your virtual environment and install `pytest`:

```bash
# Windows (PowerShell)
.\.venv\Scripts\Activate.ps1
pip install pytest

# macOS / Linux
source .venv/bin/activate
pip install pytest
```

### 2. Configure Accountability Notifications (`.env`)

Create a `.env` file in the root directory (already ignored by `.gitignore`) and add your accountability partner's or mentor's contact details:

```env
# Country code + phone number with no '+' or spaces (e.g., 919876543210)
NOTIFY_PARTNER_WHATSAPP=91XXXXXXXXXX

# Optional Gmail SMTP backup (uncomment send_email() in scripts/notify.py to enable)
# NOTIFY_GMAIL_USER=your_email@gmail.com
# NOTIFY_GMAIL_APP_PASSWORD=xxxx xxxx xxxx xxxx
# NOTIFY_PARTNER_EMAIL=mentor_or_partner@gmail.com
```

*(Note: Ensure the variable names in `scripts/notify.py` match `NOTIFY_PARTNER_WHATSAPP` and `NOTIFY_PARTNER_EMAIL`.)*

Test the notifier once from your terminal:

```bash
python scripts/notify.py --active-mins 45 --idle-mins 0 --unit "Unit 1.1 (Setup Test)" --checkpoints 4 --takeaway "Verified automated study tracker" --streak 1
```

### 3. Configure IDE Permissions & Launch

1. Open the project folder as your workspace root in Antigravity (or your preferred AI IDE).
2. Add **`python`** and **`pytest`** to your agent's terminal **Allow List** so clock checks, test suites, and `notify.py` run smoothly without permission prompts.
3. Open a **new chat** and paste this exact launch prompt:

```text
Run a pre-flight check: read AGENTS.md, SYLLABUS.md, and PROGRESS.md. Reply in 4 short bullets confirming (1) Active Unit, (2) Stage 1 teaching method with the 10-Times Rule, (3) Stage 3 timers & Zero-Ambush rule, and (4) the 4-part Post-Failure Autopsy. Then immediately start Stage 1 (Classroom Mode) for Unit 1.1 from absolute zero.
```

## How Accountability Notifications Work (`scripts/notify.py`)

Whenever you end a session (`PAUSE`), request a `CHECKIN`, or hit your scheduled hard-stop bell, the agent runs `scripts/notify.py` once to send a clean **consistency summary** (verified focus minutes, checkpoints completed, and daily streak—never raw exam failure scores) to your accountability partner or mentor.

### Channel 1: WhatsApp Desktop (Default — Zero Cloud API Required)

* **How it works:** Uses the native `whatsapp://send?phone=...&text=...` URI protocol to open a pre-filled chat directly to your partner/mentor and dispatches the `Enter` keystroke via Windows `WScript.Shell` after a 3-second load buffer (pass `--no-auto-send` if you prefer pressing `Enter` manually).
* **Requirements:**
  * **WhatsApp Desktop App must be installed and logged in** on your machine (browser-only WhatsApp Web will not intercept `whatsapp://` deep links reliably).
  * Avoid clicking into other windows during the 3-second launch window while auto-send triggers `Enter`.
  * *macOS / Linux note:* Replace `os.startfile(uri)` and `WScript.Shell` in `notify.py` with `open` (macOS) or `xdg-open` (Linux) and pass `--no-auto-send`.

### Channel 2: Gmail SMTP Email (Optional Silent Backup)

* **How it works:** Sends an automated plain-text email via Python's built-in `smtplib.SMTP_SSL` (`smtp.gmail.com:465`) with zero UI popups, CC'ing your own address for your records.
* **Requirements:**
  * Disabled by default so you only maintain one active channel. To enable it, uncomment the `send_email(...)` call inside `main()` in `scripts/notify.py`.
  * Requires **2-Step Verification** enabled on your Google Account and a 16-character **Google App Password** (standard Gmail passwords will be rejected by SMTP).

## How the Learning Loop Works

Every unit follows a strict 3-stage progression enforced by `AGENTS.md`:

| Stage | Mode | Rules & Gate |
| :--- | :--- | :--- |
| **Stage 1: Classroom** | Untimed, Patient | 4 steps from zero: (1) Everyday Analogy $\rightarrow$ (2) Baby Example $\rightarrow$ (3) Under the Hood $\rightarrow$ (4) Edge Cases & runnable `labs/` demos. Pauses at checkpoints; **10-Times Rule** simplifies concepts repeatedly until every doubt clears. |
| **Stage 2: Practice Gym** | Untimed, Hands-On | 3–4 progressive drills + closed-book notes review (`notes/unit_X_Y.md`). Any mistake triggers a **4-Part Scientific Post-Failure Autopsy**. Unlocks Stage 3 only when you type `TEST ME`. |
| **Stage 3: Exam Hall** | Timed, Ruthless | 5 single-question challenges stamped via system clock (**5 mins** theory/debug, **10 mins** `pytest` coding). **40/50 (80%)** required to pass and unlock the next unit. |

## Daily Chat Commands

Type these keywords anytime during a session:

| Command | What the Agent Does |
| :--- | :--- |
| `TEST ME` | Locks Classroom/Gym mode and starts the timed 5-question Stage 3 Exam. |
| `PAUSE` | Saves your exact `Resume Point`, updates `PROGRESS.md`, and fires `scripts/notify.py` once. |
| `CHECKIN` | Logs verified progress and triggers your accountability notification mid-day. |
| `BREAK` / `BACK` | Pauses Fair-Play idle-time tracking during scheduled rest breaks on long sessions. |
| `FREE DAY UNTIL HH:MM` | Overrides the default weekday 08:30 AM hard-stop bell for extended weekend/holiday sprints. |

## Customizing for Any Other Tech Stack or Syllabus

This engine is completely domain-agnostic. To reuse it for **Frontend (React/TypeScript), Go, DevOps, Cloud, or Data Engineering**:

1. **Replace `SYLLABUS.md`:** Keep the same `Subject X` $\rightarrow$ `Unit X.Y` hierarchy and define clear topic bullets for each unit.
2. **Reset `PROGRESS.md`:** Set `Active Unit` to `Unit 1.1`, `Current Stage` to `Stage 1 (Classroom)`, and `Resume Point` to `Start`.
3. **Adjust `AGENTS.md` (Optional):**
   * Update **Section 2** if your daily study window differs from `07:00 – 08:30`.
   * Update **Section 7 (Just-In-Time Sandbox)** to swap `pytest` for your stack's test runner (e.g., `vitest`, `go test`, or `cargo test`).

## Publishing Your Own Progress Safely

If you fork or push this repository to GitHub:
* Never commit `.env` (already excluded via `.gitignore`).
* Add `PROGRESS.md`, `labs/`, and `notes/` to `.gitignore` if you want to keep your personal exam scores and study streak private while sharing the clean framework.

## License

Free to fork, adapt, and share with anyone building real engineering consistency.