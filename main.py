from src.email_sample import EMAIL_MESSAGE
from src.draft_email import draft_bilingual_email
from src.to_outlook import push_to_outlook

def main(
        text: str, subject: str = "Draft Email") -> str:
    
    """
    Drafts and sends a bilingual email to Outlook.
    Returns the styled HTML body for verification/logging.
    """
    try:
        message_html = draft_bilingual_email(text)
        if message_html:
            push_to_outlook(subject=subject, body=message_html)

        return message_html

    except Exception as e:
        return f"Error sending email: {str(e)}"

if __name__ == "__main__":
    main(text=EMAIL_MESSAGE)
