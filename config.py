"""Global configuration for USB Threat Detector."""
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DB_PATH         = os.path.join(BASE_DIR, "database", "logs.db")
LOG_DIR         = os.path.join(BASE_DIR, "logs")
LOG_FILE        = os.path.join(LOG_DIR, "app.log")
QUARANTINE_DIR  = os.path.join(BASE_DIR, "quarantine")
REPORTS_DIR     = os.path.join(BASE_DIR, "reports")
SIGNATURES_FILE = os.path.join(BASE_DIR, "signatures", "malware_signatures.txt")
ASSETS_DIR      = os.path.join(BASE_DIR, "assets")

# Dangerous file extensions
DANGEROUS_EXTENSIONS = {
    ".exe", ".bat", ".cmd", ".scr", ".ps1",
    ".vbs", ".js", ".jar", ".msi", ".com", ".pif", ".hta"
}
SCRIPT_EXTENSIONS = {".ps1", ".vbs", ".js", ".bat", ".cmd", ".sh", ".py"}

# Risk weights
RISK_WEIGHTS = {
    "executable":         20,
    "hidden":             15,
    "script":             15,
    "signature_match":    40,
    "unknown_executable": 20,
}

# Risk thresholds
RISK_LEVELS = [
    (20,  "SAFE"),
    (50,  "MEDIUM"),
    (80,  "HIGH"),
    (100, "CRITICAL"),
]

# Settings (user-editable in UI)
SETTINGS = {
    "auto_scan":            True,
    "enable_notifications": True,
    "auto_quarantine":      False,
    "dark_mode":            True,
    "report_location":      REPORTS_DIR,
    "virustotal_api_key":   "",   # paste your VT key here
}

APP_NAME    = "USB Threat Detector"
APP_VERSION = "1.0.0"

# Ensure required directories exist
for _d in (LOG_DIR, QUARANTINE_DIR, REPORTS_DIR,
           os.path.dirname(SIGNATURES_FILE),
           os.path.dirname(DB_PATH), ASSETS_DIR):
    os.makedirs(_d, exist_ok=True)
