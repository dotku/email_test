#!/usr/bin/env python3
"""
SMTP/IMAP Email Test Script for Zoho Mail
Email: resume.agent@jytech.us
"""

import smtplib
import imaplib
import email
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
import ssl
import logging
from datetime import datetime
import sys
import os
from dotenv import load_dotenv

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class ZohoEmailTester:
    def __init__(self, email_address=None, password=None):
        # Load environment variables
        load_dotenv()
        
        # Use provided credentials or fall back to environment variables
        self.email_address = email_address or os.getenv('EMAIL_ADDRESS')
        self.password = password or os.getenv('EMAIL_PASSWORD')
        
        # Validate credentials
        if not self.email_address or not self.password:
            raise ValueError("Email credentials not found. Please set EMAIL_ADDRESS and EMAIL_PASSWORD in .env file or pass them as parameters.")
        
        # Server settings from environment or defaults
        self.smtp_server = os.getenv('SMTP_SERVER', 'smtp.zoho.com')
        self.smtp_port = int(os.getenv('SMTP_PORT', 587))
        self.imap_server = os.getenv('IMAP_SERVER', 'imap.zoho.com')
        self.imap_port = int(os.getenv('IMAP_PORT', 993))
        
        # Test settings
        self.default_recipient = os.getenv('DEFAULT_TEST_RECIPIENT', self.email_address)
        self.default_email_count = int(os.getenv('DEFAULT_EMAIL_COUNT', 5))
        
    def test_smtp_connection(self):
        """Test SMTP connection to Zoho Mail"""
        try:
            logger.info("Testing SMTP connection...")
            
            # Create SMTP connection
            server = smtplib.SMTP(self.smtp_server, self.smtp_port)
            server.starttls()  # Enable TLS encryption
            server.login(self.email_address, self.password)
            
            logger.info("✓ SMTP connection successful!")
            server.quit()
            return True
            
        except Exception as e:
            logger.error(f"✗ SMTP connection failed: {str(e)}")
            return False
    
    def send_test_email(self, to_email=None, subject=None, body=None):
        """Send a test email via SMTP"""
        try:
            # Use default values if not provided
            if to_email is None:
                to_email = self.default_recipient
            if subject is None:
                subject = f"SMTP Test Email - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
            if body is None:
                body = f"""
This is a test email sent via SMTP using Python.

Test Details:
- From: {self.email_address}
- To: {to_email}
- Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
- Server: {self.smtp_server}:{self.smtp_port}

If you receive this email, the SMTP configuration is working correctly!
"""
            
            logger.info(f"Sending test email to {to_email}...")
            
            # Create message
            msg = MIMEMultipart()
            msg['From'] = self.email_address
            msg['To'] = to_email
            msg['Subject'] = subject
            
            # Add body to email
            msg.attach(MIMEText(body, 'plain'))
            
            # Create SMTP session
            server = smtplib.SMTP(self.smtp_server, self.smtp_port)
            server.starttls()  # Enable TLS encryption
            server.login(self.email_address, self.password)
            
            # Send email
            text = msg.as_string()
            server.sendmail(self.email_address, to_email, text)
            server.quit()
            
            logger.info("✓ Test email sent successfully!")
            return True
            
        except Exception as e:
            logger.error(f"✗ Failed to send email: {str(e)}")
            return False
    
    def test_imap_connection(self):
        """Test IMAP connection to Zoho Mail"""
        try:
            logger.info("Testing IMAP connection...")
            
            # Create IMAP connection
            mail = imaplib.IMAP4_SSL(self.imap_server, self.imap_port)
            mail.login(self.email_address, self.password)
            
            # List mailboxes
            status, mailboxes = mail.list()
            if status == 'OK':
                logger.info("✓ IMAP connection successful!")
                logger.info(f"Available mailboxes: {len(mailboxes)}")
                
            mail.logout()
            return True
            
        except Exception as e:
            logger.error(f"✗ IMAP connection failed: {str(e)}")
            return False
    
    def read_recent_emails(self, mailbox='INBOX', count=None):
        """Read recent emails from specified mailbox"""
        if count is None:
            count = self.default_email_count
        try:
            logger.info(f"Reading recent emails from {mailbox}...")
            
            # Connect to IMAP server
            mail = imaplib.IMAP4_SSL(self.imap_server, self.imap_port)
            mail.login(self.email_address, self.password)
            
            # Select mailbox
            mail.select(mailbox)
            
            # Search for all emails
            status, messages = mail.search(None, 'ALL')
            
            if status == 'OK':
                email_ids = messages[0].split()
                recent_emails = email_ids[-count:]  # Get last N emails
                
                logger.info(f"Found {len(email_ids)} total emails, showing last {len(recent_emails)}:")
                
                for i, email_id in enumerate(recent_emails, 1):
                    # Fetch email
                    status, msg_data = mail.fetch(email_id, '(RFC822)')
                    
                    if status == 'OK':
                        # Parse email
                        email_body = msg_data[0][1]
                        email_message = email.message_from_bytes(email_body)
                        
                        # Extract email details
                        subject = email_message['Subject']
                        sender = email_message['From']
                        date = email_message['Date']
                        
                        logger.info(f"  {i}. Subject: {subject}")
                        logger.info(f"     From: {sender}")
                        logger.info(f"     Date: {date}")
                        logger.info("     " + "-" * 50)
            
            mail.logout()
            return True
            
        except Exception as e:
            logger.error(f"✗ Failed to read emails: {str(e)}")
            return False
    
    def run_full_test(self):
        """Run complete SMTP and IMAP test suite"""
        logger.info("=" * 60)
        logger.info("ZOHO MAIL EMAIL TEST SUITE")
        logger.info("=" * 60)
        logger.info(f"Email: {self.email_address}")
        logger.info(f"SMTP Server: {self.smtp_server}:{self.smtp_port}")
        logger.info(f"IMAP Server: {self.imap_server}:{self.imap_port}")
        logger.info("=" * 60)
        
        results = {}
        
        # Test SMTP connection
        results['smtp_connection'] = self.test_smtp_connection()
        
        # Test IMAP connection
        results['imap_connection'] = self.test_imap_connection()
        
        # Send test email (only if SMTP works)
        if results['smtp_connection']:
            results['send_email'] = self.send_test_email()
        else:
            results['send_email'] = False
            
        # Read recent emails (only if IMAP works)
        if results['imap_connection']:
            results['read_emails'] = self.read_recent_emails()
        else:
            results['read_emails'] = False
        
        # Summary
        logger.info("=" * 60)
        logger.info("TEST RESULTS SUMMARY")
        logger.info("=" * 60)
        
        for test_name, result in results.items():
            status = "✓ PASSED" if result else "✗ FAILED"
            logger.info(f"{test_name.replace('_', ' ').title()}: {status}")
        
        all_passed = all(results.values())
        overall_status = "✓ ALL TESTS PASSED" if all_passed else "✗ SOME TESTS FAILED"
        logger.info(f"\nOverall Status: {overall_status}")
        
        return results


def main():
    """Main function to run email tests"""
    try:
        # Create email tester instance (loads from .env)
        tester = ZohoEmailTester()
    except ValueError as e:
        logger.error(f"Configuration error: {e}")
        print("\nPlease ensure your .env file exists with the following variables:")
        print("EMAIL_ADDRESS=your_email@domain.com")
        print("EMAIL_PASSWORD=your_password")
        sys.exit(1)
    
    # Check command line arguments
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "smtp":
            tester.test_smtp_connection()
        elif command == "imap":
            tester.test_imap_connection()
        elif command == "send":
            to_email = sys.argv[2] if len(sys.argv) > 2 else None
            tester.send_test_email(to_email)
        elif command == "read":
            count = int(sys.argv[2]) if len(sys.argv) > 2 else 5
            tester.read_recent_emails(count=count)
        else:
            print("Usage: python email_test.py [smtp|imap|send|read] [additional_params]")
            print("  smtp - Test SMTP connection only")
            print("  imap - Test IMAP connection only") 
            print("  send [email] - Send test email (to specified email or self)")
            print("  read [count] - Read recent emails (default: 5)")
            print("  (no args) - Run full test suite")
    else:
        # Run full test suite
        tester.run_full_test()


if __name__ == "__main__":
    main()
