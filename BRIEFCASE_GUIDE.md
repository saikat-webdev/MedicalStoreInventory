# BeeWare Briefcase Development Workflow

## Quick Start

### Run in Development Mode

```bash
cd MedicalStoreInventory
briefcase dev
```

This launches the app directly with any Python code changes automatically reflected (hot reload).

## Project Structure

```
MedicalStoreInventory/
├── pyproject.toml              # Project config with Briefcase settings
├── README.md
├── requirements.txt
├── main.py                     # Legacy launcher (use `briefcase dev` instead)
└── src/
    └── medical_store_inventory/
        ├── __init__.py
        ├── app.py              # Main Toga app class
        ├── db.py               # SQLite inventory database
        ├── ocr.py              # Pytesseract OCR scanning
        └── resources/
            └── medical_store_inventory.svg  # App icon
```

## Briefcase Platform Builds

### Build for Current Platform

```bash
# Windows executable
briefcase build windows

# macOS app bundle
briefcase build macOS

# Linux AppImage
briefcase build linux
```

### Create Packages

```bash
# Windows installer (.msi)
briefcase package windows

# macOS DMG disk image
briefcase package macOS

# Linux packages
briefcase package linux
```

## Development Workflow

1. **Edit code** in `src/medical_store_inventory/`
2. **Run with Briefcase**:
   ```bash
   briefcase dev
   ```
3. **Restart app** to reload changes (Ctrl+C, then `briefcase dev` again)

## Configuration

All Briefcase settings are in `pyproject.toml` under `[tool.briefcase]` and platform-specific sections:
- `[tool.briefcase.app.medical_store_inventory.windows]`
- `[tool.briefcase.app.medical_store_inventory.macOS]`
- `[tool.briefcase.app.medical_store_inventory.linux]`

## Platform Requirements

### Windows
- No additional requirements (WinForms backend included)

### macOS
- Xcode command-line tools: `xcode-select --install`

### Linux
- GTK development files:
  ```bash
  sudo apt-get install python3-dev libgtk-3-dev libgirepository1.0-dev gir1.2-gtk-3.0
  ```

## Testing

Run tests in development mode:

```bash
briefcase dev --test
```

## Troubleshooting

### `pytesseract` errors
Ensure Tesseract-OCR is installed:
```bash
# Windows (already done via winget)
# macOS
brew install tesseract

# Linux
sudo apt-get install tesseract-ocr
```

### Database issues
Delete `inventory.db` to reset:
```bash
rm src/medical_store_inventory/inventory.db
```

## Further Reading

- [BeeWare Documentation](https://docs.beeware.org/)
- [Briefcase CLI Docs](https://briefcase.readthedocs.io/)
- [Toga Widget Reference](https://toga.readthedocs.io/)
