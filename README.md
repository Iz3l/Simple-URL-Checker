# CSC662 - URL Safety Checker

A lightweight and responsive Flask-based web application designed to check the safety of URLs. It analyzes URLs for suspicious patterns, HTTP/HTTPS usage, and cross-references them against a list of known phishing and malicious domains (including specific local/Malaysian brand impersonation domains).

## 🚀 Features

- **Domain Blacklist Matching**: Checks URLs against known dangerous domains categorized under:
  - Generic phishing and credential theft
  - Financial & cryptocurrency scams
  - Fake shopping and discount sites
  - Social media and streaming service impersonations
  - **Local (Malaysian) specific scams** (e.g., Maybank, CIMB, Poslaju, LHDN, Touch 'n Go, Grab)
  - Tech support and fake software update scams
  - Remote/work-from-home employment scams
- **Pattern Recognition**: Detects suspicious terms in URLs (e.g., `login`, `verify`, `secure`, `rewards`, `win`, `urgent`).
- **SSL/HTTPS Verification**: Warns users if a site uses insecure HTTP.
- **URL Length Analysis**: Flags unusually short URLs, which are commonly used for masking redirects.
- **Risk Assessment Levels**:
  - 🔴 **HIGH**: Match with a known blacklisted domain or an abnormally short URL.
  - 🟡 **MEDIUM**: Contains suspicious keywords or social engineering patterns.
  - 🔵 **LOW**: Valid URL but lacks HTTPS security.
  - 🟢 **VERY LOW**: Appears safe based on standard heuristics.

---

## 🛠️ Prerequisites

- **Python 3.x**
- **pip** (Python package installer)

---

## 💻 Installation & Running

### Option A: One-Click Run (Windows)
If you are on Windows, simply double-click the **`START.bat`** file in the root directory. It will:
1. Check your Python installation.
2. Install Flask automatically if it is not already installed.
3. Start the Flask application on port `5050`.

### Option B: Manual Installation
If you prefer running it manually or are on another operating system:

1. **Clone the repository**:
   ```bash
   git clone https://github.com/Iz3l/Simple-URL-Checker.git
   cd Simple-URL-Checker
   ```

2. **Install Flask**:
   ```bash
   pip install flask
   ```

3. **Run the application**:
   ```bash
   python app.py
   ```

4. **Access the Web Interface**:
   Open your browser and navigate to:
   ```
   http://localhost:5050
   ```

---

## 📂 Project Structure

```
Simple-URL-Checker/
│
├── Project Info/
│   ├── backup_project.bat      # Backup script
│   ├── make_folders.bat        # Setup script
│   └── project_info.bat        # System information script
│
├── templates/
│   └── index.html              # Frontend user interface
│
├── .gitignore                  # Git exclusion rules
├── app.py                      # Main Flask application & URL analysis logic
├── README.md                   # Project documentation
└── START.bat                   # One-click Windows runner
```

---

## ⚖️ License
This project is developed as part of the CSC662 course. Feel free to use and adapt it for educational and personal purposes.
