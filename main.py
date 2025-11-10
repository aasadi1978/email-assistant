import logging
from src.draft_email import draft_bilingual_email
from src.to_outlook import OutlookEmailManager

def main(subject: str = "Draft Email") -> str:
    
    """
    Drafts and sends a bilingual email to Outlook.
    Returns the styled HTML body for verification/logging.
    """
    try:
        message_html = draft_bilingual_email()
        if message_html:
            OutlookEmailManager().push_to_outlook(subject=subject, body=message_html)
        else:
            logging.error("No email body was drafted.")

        
    except Exception as e:
        logging.error(f"Error sending email: {str(e)}")

if __name__ == "__main__":
    main()
