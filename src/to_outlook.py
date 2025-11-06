import logging
import win32com.client as win32


def push_to_outlook(subject: str, body: str, to: str = "", cc: str = "", bcc: str = "", send=False):
    """
    This module pushes the drafted email to Outlook as a new email draft.
    """

    try:
        outlook = win32.Dispatch("Outlook.Application")
        mail = outlook.CreateItem(0)  # 0 = Mail item
        mail.Subject = subject
        mail.To = to
        mail.CC = cc
        mail.BCC = bcc
        mail.BodyFormat = 2  # 2 = HTML format
        mail.HTMLBody = body
        mail.Display()  # opens the email draft window
    
        if send:
            mail.Send()
            logging.info("Email sent successfully via Outlook.")

    except Exception as e:
        logging.error(f"Error pushing email to Outlook: {e}")