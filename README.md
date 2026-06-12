# Medical Store Inventory

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![BeeWare](https://img.shields.io/badge/built%20with-BeeWare-blue.svg)](https://beeware.org/)
[![Cross-platform](https://img.shields.io/badge/cross--platform-Windows%20%7C%20macOS%20%7C%20Linux%20%7C%20Android-green.svg)](#)

A cross-platform medical store inventory management application built with **BeeWare** and **Toga**.

Automatic medicine package scanning with OCR, secure SQLite inventory tracking, and expiration alerts—all in a modern desktop and mobile app.

## 🎯 Features

- 📸 **In-memory OCR scanning** from medicine package images with `pytesseract`
- 🏷️ **Auto-extract** medicine name, batch number, and expiry date
- 💾 **SQLite database** for secure local inventory storage
- ⏰ **Smart alerts** for items nearing expiration
- 🔄 **Real-time inventory** view with quantities
- 🖥️ **Cross-platform**: Windows, macOS, Linux, Android
- 🎯 **Offline-first**: All data stored locally

## 🚀 Quick Start

### Prerequisites
- **Python 3.10+** ([Download](https://www.python.org/downloads/))
- **Tesseract OCR** (see [Setup Guide](SETUP.md))

### Get Running (5 minutes)
```bash
# Clone repository
git clone https://github.com/yourusername/medical-store-inventory.git
cd medical-store-inventory

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: .\venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the app
briefcase dev
```

👉 **[Complete Setup Guide](SETUP.md)** — Detailed instructions for all platforms

## 💻 Running the App

### Desktop (Windows, macOS, Linux)
```bash
# Development mode (recommended)
briefcase dev

# Or run directly
python main.py
```

### 📱 Android Phone
1. Install Java JDK, Android SDK, and Android NDK
2. Connect phone via USB with USB Debugging enabled
3. Run: `briefcase build android` → `briefcase run android`

👉 **[Android Setup Guide](ANDROID_BUILD_GUIDE.md)** — Detailed Android build instructions

## 📚 Documentation

- [**SETUP.md**](SETUP.md) — Installation & troubleshooting for all platforms
- [**BRIEFCASE_GUIDE.md**](BRIEFCASE_GUIDE.md) — Build & package for desktop
- [**ANDROID_BUILD_GUIDE.md**](ANDROID_BUILD_GUIDE.md) — Build & deploy to Android
- [**CONTRIBUTING.md**](CONTRIBUTING.md) — How to contribute
- [**CODE_OF_CONDUCT.md**](CODE_OF_CONDUCT.md) — Community guidelines

## 📋 Project Structure

```
src/medical_store_inventory/
├── app.py              # Toga GUI application
├── db.py               # SQLite inventory database
├── ocr.py              # Pytesseract image scanning
└── resources/          # App icons & assets
```

## 🔧 Tech Stack

- **BeeWare & Toga** — Cross-platform GUI framework
- **SQLAlchemy** — Database ORM
- **Pytesseract** — OCR text extraction
- **Pillow** — Image processing
- **Briefcase** — App packaging & deployment

## 🤝 Contributing

We welcome contributions! Please read [CONTRIBUTING.md](CONTRIBUTING.md) to get started.

## 📄 License

Licensed under the **MIT License** — see [LICENSE](LICENSE) for details

## 🐛 Issues & Questions

- 🐛 **Found a bug?** [Report it](https://github.com/yourusername/medical-store-inventory/issues/new?template=bug_report.yml)
- ✨ **Have an idea?** [Suggest a feature](https://github.com/yourusername/medical-store-inventory/issues/new?template=feature_request.yml)
- ❓ **Need help?** Check [SETUP.md](SETUP.md) or open a discussion

---

**Made with ❤️ using BeeWare**

