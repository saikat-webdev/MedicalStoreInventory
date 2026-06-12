# Security Policy

## Reporting a Security Vulnerability

If you discover a security vulnerability in Medical Store Inventory, please **do not** open a public issue. Instead:

1. **Email us** at: [your-email@example.com]
2. Include:
   - Description of the vulnerability
   - Steps to reproduce
   - Potential impact
   - Suggested fix (if any)

3. We will acknowledge receipt within 48 hours and provide status updates every 5 days

## Supported Versions

| Version | Supported          |
| ------- | ------------------ |
| 0.1.x   | ✅ Current release |
| < 0.1   | ❌ Unsupported     |

## Security Considerations

### Database Security
- The SQLite database (`inventory.db`) is stored locally on the device
- Consider encrypting sensitive deployment environments
- Use proper file permissions (mode 600) on production systems

### Image Processing
- Images are processed in-memory and not stored by default
- Tesseract OCR is executed locally for privacy
- No external APIs or cloud services are used for OCR

### Dependencies
- Keep dependencies updated: `pip install --upgrade -r requirements.txt`
- Check for vulnerabilities: `pip-audit` or `safety check`

## Best Practices

1. **Always** use a virtual environment
2. **Never** commit sensitive data (API keys, passwords)
3. **Keep Python updated** to the latest patch version
4. **Review dependencies** before updating
5. **Test thoroughly** before deploying to production

## Questions?

For security inquiries, please email: [your-email@example.com]
