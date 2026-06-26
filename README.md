# 🛡 USB Threat Detector
**Real-Time USB Monitoring and Malware Detection System**

A desktop cybersecurity application that automatically detects USB devices,
scans them for malicious files, calculates risk scores, quarantines threats,
and produces professional PDF reports.

---

## ✨ Features
- 🔌 **Automatic USB detection** (insert / remove) with desktop notifications
- 🔍 **Recursive file scanner** — extensions, hidden files, scripts, executables
- 🧬 **Local signature engine** (`signatures/malware_signatures.txt`)
- 🔑 **Hash analyzer** — MD5 + SHA1 + SHA256 for every suspicious file
- 📊 **Risk scoring engine** (0–100) → SAFE / MEDIUM / HIGH / CRITICAL
- 🗄 **Quarantine system** with restore & permanent delete
- 🧪 **VirusTotal v3 lookup** (optional – paste your API key in Settings)
- 📈 **Matplotlib analytics** — threats/day, threat-type pie chart
- 📄 **PDF reports** generated with ReportLab
- 🗃 **SQLite database** logging every device, scan, threat, quarantine entry
- 📝 **Rotating log file** in `logs/app.log`
- 🌙 **Modern dark/light dashboard** (CustomTkinter)

---

## 🖥 Tech Stack
Python 3.12+ · CustomTkinter · SQLite · Watchdog · Psutil · ReportLab · Matplotlib · Requests · Plyer

---

## 🚀 Quick Start (Windows / Linux / macOS)

```bash
git clone <your-repo> USB-Threat-Detector
cd USB-Threat-Detector
python -m venv .venv
.\.venv\Scripts\activate          # Windows
# source .venv/bin/activate       # Linux / macOS
pip install -r requirements.txt
python main.py
```

> Insert a USB drive. The app detects it, scans automatically (if enabled),
> and shows risk on the dashboard.

---

## 📁 Project Structure
```
USB-Threat-Detector/
├── main.py
├── config.py
├── requirements.txt
├── core/
│   ├── usb_detector.py
│   ├── scanner.py
│   ├── signature_engine.py
│   ├── hash_analyzer.py
│   ├── risk_engine.py
│   ├── quarantine.py
│   ├── virustotal.py
│   ├── report_generator.py
│   ├── notifications.py
│   └── logger_setup.py
├── database/
│   ├── database.py
│   └── logs.db          (auto-created)
├── ui/
│   └── dashboard.py
├── signatures/malware_signatures.txt
├── reports/   logs/   quarantine/   assets/
└── docs/      (architecture, DFDs, ER, use case, testing, viva, synopsis, report)
```

---

## ⚙️ Settings
Edit at runtime under **Settings** tab, or change defaults in `config.py`:
| Option | Default |
|---|---|
| Auto-scan USB | ✅ |
| Notifications | ✅ |
| Auto-quarantine HIGH/CRITICAL | ❌ |
| Dark mode | ✅ |
| Report folder | `./reports/` |
| VirusTotal API key | *(empty)* |

---

## 🧯 Risk Scoring
| Factor                  | Weight |
|-------------------------|--------|
| Executable file         | +20 |
| Hidden file             | +15 |
| Suspicious script       | +15 |
| Malware signature match | +40 |
| Unknown executable      | +20 |

**Levels:** 0–20 SAFE · 21–50 MEDIUM · 51–80 HIGH · 81–100 CRITICAL

---

## 📜 License
MIT — for academic / educational use.
