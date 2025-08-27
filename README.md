# Mail SMTP/IMAP Test System

A Python-based email testing utility for Zoho Mail that provides SMTP sending and IMAP reading capabilities.

## Features

- ✅ **SMTP Testing**: Send test emails via Zoho Mail SMTP server
- ⚠️ **IMAP Testing**: Read emails from Zoho Mail (requires IMAP to be enabled)
- 🔒 **Secure Connections**: Uses TLS/SSL encryption
- 📝 **Comprehensive Logging**: Detailed logging for debugging
- 🎯 **Flexible Usage**: Command-line options for specific tests
- 🔐 **Environment Variables**: Secure credential management with .env files

## Test Results

Based on the latest test run:

| Feature          | Status        | Notes                                       |
| ---------------- | ------------- | ------------------------------------------- |
| SMTP Connection  | ✅ **PASSED** | Successfully connected to smtp.zoho.com:587 |
| SMTP Send Email  | ✅ **PASSED** | Test email sent successfully                |
| IMAP Connection  | ✅ **PASSED** | Successfully connected to imap.zoho.com:993 |
| IMAP Read Emails | ✅ **PASSED** | Can read emails from mailbox               |

## Requirements

- Python 3.6+
- python-dotenv (for environment variable management)

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Environment Variables

Create a `.env` file in the project root with your email credentials:

```env
# Zoho Mail Configuration
EMAIL_ADDRESS=your_email@domain.com
EMAIL_PASSWORD=your_password

# SMTP Settings (optional - defaults provided)
SMTP_SERVER=smtp.zoho.com
SMTP_PORT=587

# IMAP Settings (optional - defaults provided)
IMAP_SERVER=imap.zoho.com
IMAP_PORT=993

# Test Settings (optional)
DEFAULT_TEST_RECIPIENT=your_email@domain.com
DEFAULT_EMAIL_COUNT=5
```

**⚠️ Security Note**: Never commit the `.env` file to version control. Add it to your `.gitignore`.

## Usage

### Run Full Test Suite

```bash
python3 email_test.py
```

### Individual Tests

```bash
# Test SMTP connection only
python3 email_test.py smtp

# Test IMAP connection only
python3 email_test.py imap

# Send test email to yourself
python3 email_test.py send

# Send test email to specific address
python3 email_test.py send recipient@example.com

# Read recent emails (default: 5)
python3 email_test.py read

# Read specific number of recent emails
python3 email_test.py read 10
```

## IMAP Setup Required

The IMAP functionality requires enabling IMAP access in your Zoho Mail account:

1. Log into your Zoho Mail account
2. Go to **Settings** → **Mail Accounts** → **IMAP Access**
3. Enable IMAP access for your account
4. Contact your administrator if you don't have permission

## File Structure

```text
email_system/
├── email_test.py      # Main email testing script
├── requirements.txt   # Dependencies
├── .env              # Environment variables (not in git)
└── README.md         # This documentation
```

## Script Components

### ZohoEmailTester Class

- `test_smtp_connection()` - Tests SMTP server connectivity
- `send_test_email()` - Sends a test email via SMTP
- `test_imap_connection()` - Tests IMAP server connectivity
- `read_recent_emails()` - Reads recent emails from mailbox
- `run_full_test()` - Executes complete test suite

### Security Notes

- Credentials are managed via `.env` file (never commit to git)
- Environment variables provide secure credential storage
- TLS/SSL encryption is used for all connections
- Add `.env` to your `.gitignore` file

## Example Output

```text
============================================================
ZOHO MAIL EMAIL TEST SUITE
============================================================
Email: resume.agent@jytech.us
SMTP Server: smtp.zoho.com:587
IMAP Server: imap.zoho.com:993
============================================================
Testing SMTP connection...
✓ SMTP connection successful!
Testing IMAP connection...
✗ IMAP connection failed: IMAP not enabled for account
Sending test email to resume.agent@jytech.us...
✓ Test email sent successfully!
============================================================
TEST RESULTS SUMMARY
============================================================
Smtp Connection: ✓ PASSED
Imap Connection: ✗ FAILED
Send Email: ✓ PASSED
Read Emails: ✗ FAILED

Overall Status: ✗ SOME TESTS FAILED
```

## Troubleshooting

### Common Issues

1. **IMAP Connection Failed**

   - Enable IMAP access in Zoho Mail settings
   - Contact administrator for permission

2. **SMTP Authentication Failed**

   - Verify email address and password
   - Check if account is locked or suspended

3. **Connection Timeout**
   - Check internet connectivity
   - Verify firewall settings allow SMTP/IMAP ports

### Server Details

- **SMTP**: smtp.zoho.com:587 (STARTTLS)
- **IMAP**: imap.zoho.com:993 (SSL/TLS)

## License

This is a testing utility for educational and development purposes.
