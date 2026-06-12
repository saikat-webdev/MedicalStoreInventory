# Contributing

We'd love your contributions! Whether it's bug fixes, new features, or documentation improvements, all help is welcome.

## Getting Started

1. **Fork the repository** on GitHub
2. **Clone your fork**:
   ```bash
   git clone https://github.com/YOUR_USERNAME/medical-store-inventory.git
   cd medical-store-inventory
   ```

3. **Follow [SETUP.md](SETUP.md)** to install dependencies

4. **Create a feature branch**:
   ```bash
   git checkout -b feature/your-feature-name
   ```

5. **Make your changes** and test thoroughly

6. **Commit with clear messages**:
   ```bash
   git commit -m "Add feature: description of what you added"
   ```

7. **Push and create a Pull Request** on GitHub

## Code Style

- Follow **PEP 8** for Python code
- Use meaningful variable and function names
- Add docstrings to functions and classes
- Keep functions focused and short

### Example:
```python
def extract_batch_number(text: str) -> str:
    """Extract batch number from OCR text."""
    match = re.search(r"Batch[:\-]?\s*([A-Z0-9-]+)", text)
    return match.group(1) if match else ""
```

## Testing

Before submitting a PR:

1. **Test on your platform** (Windows/macOS/Linux)
2. **Test the OCR module** with sample medicine images
3. **Test the database** (add, update, view items)
4. **Test alerts** for expiring items

Run syntax checks:
```bash
python -m py_compile src/medical_store_inventory/*.py
```

## Project Structure

```
src/medical_store_inventory/
├── __init__.py          # Package entry point
├── app.py               # Main Toga GUI application
├── db.py                # SQLite database & ORM models
├── ocr.py               # Pytesseract OCR scanning
└── resources/
    └── medical_store_inventory.svg  # App icon
```

## Key Modules

### `app.py` - GUI
- `MedicalStoreInventoryApp` - Main Toga app class
- `_build_interface()` - UI layout with buttons, inputs, table
- `scan_package_image()` - Trigger OCR scan
- `add_stock_item()` - Save inventory item

### `db.py` - Database
- `InventoryItem` - SQLAlchemy model for inventory
- `add_stock()` - Add or update inventory
- `get_current_inventory()` - Fetch all items
- `get_expiring_items()` - Items expiring within N days

### `ocr.py` - Image Scanning
- `extract_medicine_info_from_bytes()` - Process image in memory
- `parse_ocr_text()` - Extract medicine name, batch, expiry from text

## Feature Ideas

- [ ] Barcode scanning (ZXing/pyzbar)
- [ ] Backup/restore inventory
- [ ] Medicine images gallery
- [ ] Low stock alerts
- [ ] CSV export
- [ ] API backend (REST/GraphQL)
- [ ] Multi-user sync
- [ ] Dark mode
- [ ] Print inventory labels
- [ ] Medicine supplier integration

## Bug Reports

Found a bug? Open an issue on GitHub with:
- **Title**: Concise description
- **Platform**: Windows/macOS/Linux/Android
- **Steps to reproduce**: Clear steps
- **Expected behavior**: What should happen
- **Actual behavior**: What actually happened
- **Screenshot/log**: If applicable

## License

By contributing, you agree your code will be licensed under the MIT License.

## Questions?

- Check existing [GitHub issues](https://github.com/yourusername/medical-store-inventory/issues)
- Open a discussion on GitHub
- Read the [README](README.md) and setup guides

Thanks for contributing! 🙏
