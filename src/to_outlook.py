from collections import defaultdict
import logging
from datetime import datetime, timedelta
import win32com.client as win32
from pydantic import BaseModel, Field

class MessageFilter(BaseModel):

    sender_email: str = Field(default='')
    user_id: int = Field(default=0)
    body: str = Field(default='')
    subject: str = Field(default='')


class OutlookEmailManager:

    def __init__(self):

        self.outlook = win32.Dispatch("Outlook.Application")
        self.namespace = self.outlook.GetNamespace("MAPI")
        self.inbox = self.namespace.GetDefaultFolder(6)  # 6 = Inbox

    
    def push_to_outlook(self, subject: str, body: str, to: str = "", cc: str = "", bcc: str = "", send=False):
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


    def get_messages_from_sender(
            self, sender_email: str= '', 
            user_id: int= 0, 
            max_results: int = 10, 
            days_back: int = 30,
            keywords: str = ''):
        """
        Get recent messages from a specific sender in Outlook.
        """

        try:
            outlook = win32.Dispatch("Outlook.Application").GetNamespace("MAPI")
            inbox = outlook.GetDefaultFolder(6)  # 6 = Inbox
            messages = inbox.Items

            ref_date = datetime.now() - timedelta(days=days_back)

        except Exception as e:
            logging.error(f"Error accessing Outlook inbox: {e}")
            return
        
        DCT_MESSAGES = defaultdict(dict)
        if user_id:

            str_user_id = str(user_id).lower()
            for msg in messages:
                
                try:
                    python_dt = datetime.fromtimestamp(msg.ReceivedTime.timestamp())
                    if ((msg.SenderEmailAddress).lower().endswith(str_user_id) or str_user_id in str(
                        msg.SenderEmailAddress).lower()) and python_dt >= ref_date:

                         DCT_MESSAGES.setdefault(
                            f"{msg.SenderName}-{python_dt.strftime('%Y-%m-%d %H%M%S')}", {}).update(
                                {"subject": msg.Subject,
                                 "sender": msg.SenderName, 
                                  "received": python_dt, 
                                  "user_id": user_id, 
                                  "user_email": msg.SenderEmailAddress,
                                  "msg": msg})
                         
                except Exception:
                    pass

        elif sender_email:

            str_sender_email = sender_email.lower()
            DCT_MESSAGES = defaultdict(dict)
            for msg in messages:
                
                try:
                    python_dt = datetime.fromtimestamp(msg.ReceivedTime.timestamp())
                    if (str_sender_email in str(msg.SenderEmailAddress).lower()) and python_dt >= ref_date:

                        DCT_MESSAGES.setdefault(
                            f"{msg.SenderName}-{python_dt.strftime('%Y-%m-%d %H%M%S')}", {}).update(
                                {"subject": msg.Subject,
                                 "sender": msg.SenderName, 
                                  "received": python_dt, 
                                  "user_id": user_id, 
                                  "user_email": msg.SenderEmailAddress,
                                  "msg": msg})

                except Exception:
                    pass
        
        if keywords:
            DCT_MESSAGES = {
                k: v for k, v in DCT_MESSAGES.items()
                if keywords.lower() in v.get("subject", "").lower() 
                or keywords.lower() in v.get("msg").Body.lower()
            }
            print(f"Found {len(DCT_MESSAGES)} messages from sender '{sender_email or user_id}' in the last {days_back} days.")

        DCT_MESSAGES = sorted(
            [
                (k, v) for k, v in DCT_MESSAGES.items()
                if "received" in v and isinstance(v["received"], datetime)
            ],
            key=lambda x: x[1]["received"],
            reverse=True
        )

        messages_count = len(DCT_MESSAGES)
        print(f"Found {messages_count} messages from sender '{sender_email or user_id}' in the last {days_back} days.")

        for dt_key, msgobj in DCT_MESSAGES[:max_results]:

            body_preview = msgobj.get("msg", {}).Body

            #Clean up body from HTML tags for preview, and empty lines
            body_preview = ''.join(body_preview.splitlines()).strip()

            print(f"{dt_key}:\n-------\n{body_preview}\n")
            print("-" * 50)


if __name__ == "__main__":
    OutlookEmailManager().get_messages_from_sender(user_id=3649533, max_results=20)