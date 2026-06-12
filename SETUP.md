# Setup Guide

This guide walks you through setting up the Medical Store Inventory app from scratch, whether you're on Windows, macOS, Linux, or Android.

## Quick Start (5 minutes)

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/medical-store-inventory.git
cd medical-store-inventory
```

### 2. Create Virtual Environment

```bash
# Windows
python -m venv venv
.\venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Tesseract OCR Engine

The app uses Tesseract for automatic medicine label scanning. Choose your platform:

**Windows (via winget):**
```bash
winget install tesseract-ocr.tesseract
```

**macOS (via Homebrew):**
```bash
brew install tesseract
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get install tesseract-ocr
```

### 5. Run the App

```bash
# Development mode (any platform)
briefcase dev

# Or run directly (Windows/macOS/Linux)
python main.py
```

## Detailed Setup by Platform

### Windows

**Prerequisites:**
- Python 3.10+ ([Download](https://www.python.org/downloads/))
- Tesseract OCR (`winget install tesseract-ocr.tesseract`)

**Steps:**
```powershell
# Clone and navigate
git clone https://github.com/yourusername/medical-store-inventory.git
cd medical-store-inventory

# Create venv
python -m venv venv
.\venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run
briefcase dev
```

### macOS

**Prerequisites:**
- Python 3.10+ (via Homebrew: `brew install python@3.11`)
- Xcode Command Line Tools: `xcode-select --install`
- Tesseract OCR: `brew install tesseract`

**Steps:**
```bash
git clone https://github.com/yourusername/medical-store-inventory.git
cd medical-store-inventory

python3 -m venv venv
source venv/bin/activate

pip install -r requirements.txt

briefcase dev
```

### Linux (Ubuntu/Debian)

**Prerequisites:**
- Python 3.10+: `sudo apt-get install python3.11 python3.11-venv`
- GTK development: `sudo apt-get install python3-dev libgtk-3-dev libgirepository1.0-dev`
- Tesseract: `sudo apt-get install tesseract-ocr`

**Steps:**
```bash
git clone https://github.com/yourusername/medical-store-inventory.git
cd medical-store-inventory

python3 -m venv venv
source venv/bin/activate

pip install -r requirements.txt

briefcase dev
```

### Android Phone

See [ANDROID_BUILD_GUIDE.md](ANDROID_BUILD_GUIDE.md) for detailed setup.

**Quick summary:**
1. Install Java JDK 11+, Android SDK, and Android NDK
2. Set environment variables: `ANDROID_HOME`, `ANDROID_SDK_ROOT`, `ANDROID_NDK`
3. Connect phone via USB with USB Debugging enabled
4. Run: `briefcase run android`

## Troubleshooting

### Python/pip not found

**Windows:**
- Ensure Python is in PATH: `python --version`
- If not, add Python installation to PATH manually

**macOS/Linux:**
- Use `python3` instead of `python`
- Install Python via package manager if not available

### Module import errors (e.g., toga not found)

```bash
# Ensure you're in the virtual environment
# Windows
.\venv\Scripts\activate

# macOS/Linux
source venv/bin/activate

# Then reinstall
pip install -r requirements.txt
```

### Tesseract not found (pytesseract error)

Verify Tesseract is installed:

**Windows:**
```powershell
where tesseract.exe
```

**macOS/Linux:**
```bash
which tesseract
```

If not in PATH, reinstall:
- Windows: `winget install tesseract-ocr.tesseract`
- macOS: `brew install tesseract`
- Linux: `sudo apt-get install tesseract-ocr`

### Briefcase errors

Clear the Briefcase cache and rebuild:
```bash
rm -r .briefcase
briefcase dev
```

## Development Workflow

1. **Edit code** in `src/medical_store_inventory/`
2. **Run app**: `briefcase dev`
3. **Restart app** to reload changes (Ctrl+C, then `briefcase dev`)

## Building for Distribution

### Windows Installer (.msi)
```bash
briefcase build windows
briefcase package windows
```

### macOS App (.dmg)
```bash
briefcase build macOS
briefcase package macOS
```

### Linux Package (.deb/.rpm)
```bash
briefcase build linux
briefcase package linux
```

### Android APK
```bash
briefcase build android
briefcase package android
```

## Need Help?

- Check [BRIEFCASE_GUIDE.md](BRIEFCASE_GUIDE.md) for desktop platform details
- Check [ANDROID_BUILD_GUIDE.md](ANDROID_BUILD_GUIDE.md) for Android setup
- [BeeWare Documentation](https://docs.beeware.org/)
- [Toga Documentation](https://toga.readthedocs.io/)
