# Medicine Gemba Board

A lightweight internal team dashboard for clinical operations teams. Built with Python (Flask) and React. Runs entirely on your local hospital network — no cloud, no internet required, no Microsoft licenses needed.

## What it does

A real-time board visible to all staff on the network, editable only by admins, with seven blocks:

| Block | Description |
|---|---|
| **Equipment** | Inventory with procurement step flags and progress tracking |
| **FEHR Tasks** | Task list with dates and completion percentages |
| **HR** | Incoming, Outgoing, and Recruitment staff lists |
| **Ongoing Projects** | Active projects and parking lot items |
| **Upcoming Projects** | Project pipeline with owners and due dates |
| **Kudos** | Staff recognition board |
| **Contracts** | Full-width contract tracker with procurement flags |

## Tech stack

- **Backend:** Python 3.8+ / Flask
- **Frontend:** React 18 (via CDN, no build step)
- **Data:** JSON flat file (`data.json`)
- **Excel import:** SheetJS (HR and Equipment blocks)
- **No database required**

## Project structure

```
medicine_board/
├── app.py                  # Flask server — routes, auth, data I/O
├── password.json           # Admin password (auto-created on first run)
├── data.json               # All board data (auto-created on first run)
├── requirements.txt        # Python dependencies (Flask only)
├── run_windows.bat         # One-click startup for Windows
├── run_mac.sh              # Startup script for Mac/Linux
├── static/
│   └── icon.png            # PWA app icon
└── templates/
    └── index.html          # Full React frontend (single file)
```

## Quick start

### Requirements
- Python 3.9 or newer
- Any modern browser (Chrome or Edge recommended)

### Installation

```bash
# 1. Clone or download the repository
git clone https://github.com/pvhernandezlab/medicine-board.git
cd medicine_board

# 2. Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate        # Mac/Linux
venv\Scripts\activate           # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Start the server
python3 app.py                  # Mac/Linux
python app.py                   # Windows
```

### Access the board

- **This computer:** `http://localhost:5001`
- **Other computers on the same network:** `http://<host-ip>:5001`

The host IP is printed in the terminal when the server starts.

## Admin access

The board is read-only for all viewers by default. To edit:

1. Click **Admin Login** in the top-right corner
2. Enter the password (default: `MedicineBoard2026`)
3. Click **Change Password** to set a secure password before deploying

Admin capabilities:
- Add, edit, delete rows in all blocks
- Upload Excel files (HR and Equipment blocks)
- Change the board date
- Copy the team share link

## Excel upload format

### Equipment
| Column A | Column B |
|---|---|
| Item name | Step (optional — defaults to SEPG if blank or unrecognized) |

### HR (Incoming / Outgoing / Recruitment)
| Column A | Column B |
|---|---|
| Name | Credential |

### Contracts
| A | B | C | D | E | F |
|---|---|---|---|---|---|
| Contract Name | Contract # | Pop Start | Pop End | COR | CO |

Dates in Pop Start/End should be in `YYYY-MM-DD` format for best results.

## Deployment (hospital network)

For network-wide access:

1. Copy the project folder to the host computer (e.g., nurse station PC)
2. Run `run_windows.bat` (Windows) — it auto-creates the venv and installs Flask
3. Ask IT to assign a **static IP** to the host computer
4. Share the link `http://<static-ip>:5001` with staff — bookmark it in their browser
5. Optionally install as a desktop app via Chrome/Edge (PWA install button in address bar)

### HTTPS (optional but recommended for sensitive data)

An HTTPS-ready version (`app_https.py`) is included. To enable:

```bash
# Generate self-signed certificate (one time)
openssl req -x509 -newkey rsa:4096 \
  -keyout key.pem -out cert.pem \
  -days 365 -nodes \
  -subj "/CN=Medicine Gemba Board"

# Run HTTPS version
python3 app_https.py
```

Staff will see a one-time browser warning — click Advanced → Proceed. For a fully trusted certificate with no warning, request an internal SSL certificate from IT.

## Repository Structure

This repository contains two versions of the app in separate folders:

```
/
├── mgb_standard/       ← Standard version (recommended)
└── mgb_showall/        ← Show All version
```

### `mgb_standard` — Recommended
The bottom three blocks (Ongoing Projects, Upcoming Projects, Kudos) are **collapsible** — staff click ▼ Show to expand them. HR uses tabs (Incoming / Outgoing / Recruitment shown one at a time). Ongoing Projects uses tabs (Ongoing / Parking Lot shown one at a time).

Best for: teams that want a clean, focused view — the most important blocks (Equipment, FEHR Tasks, HR) are always visible at the top, secondary blocks are one click away.

### `mgb_showall` — Show All
All blocks are **always fully visible** — nothing is hidden or collapsible. HR shows all three tabs stacked vertically. Ongoing Projects shows both tabs simultaneously.

Best for: large display screens (e.g. a 62" breakout room monitor) or teams that prefer seeing everything at once without any clicks.

### Which to use?
Start with `mgb_standard`. If the team requests that all blocks are always visible after the presentation, switch to `mgb_showall`. Both versions share identical data — you can copy `data.json` from one to the other at any time.

| Feature | mgb_standard | mgb_showall |
|---|---|---|
| Bottom blocks | Collapsible ▼ | Always expanded |
| HR display | Tabbed | All tabs stacked |
| Ongoing Projects | Tabbed | Both tabs visible |
| Best for | Daily use | Large screens |

## Security notes

- Data is stored in plain `data.json` — no PHI should be stored 
- Admin session is protected by an encrypted cookie
- The app is only accessible within the local network by design

## Roadmap (Phase 2)

- [ ] HTTPS with IT-issued certificate
- [ ] Audit trail / change history
- [ ] TV display mode for 62" breakout room screen
- [ ] Automated backup of `data.json`

## For questions or issue

Please submit via Issues on GitHub.

