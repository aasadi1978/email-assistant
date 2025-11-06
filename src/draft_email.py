import logging
from src.system_message import BUSINESS_COMMUNICATOR_SYSTEM_MESSAGE, INTERPRETOR_SYSTEM_MESSAGE
from src.format_email import format_for_outlook
from src.client import OPENAI_CLIENT
import httpx
from openai import APIConnectionError
from pathlib import Path


def draft_bilingual_email(text: str) -> str:
    """
    Draft a bilingual (English/French) email using OpenAI API only.
    """
    try:

        styled_message = ""
        if Path("drafted_email.html").exists():
            if input("Drafted email already exists. Loading the file? y/n: ").lower() == 'y':
                with open("drafted_email.html", "r", encoding="utf-8") as f:
                    styled_message = f.read()

        if not styled_message:

            draft_email = False
            while True:

                if draft_email:
                    user_role = {"role": "user", "content": f"Draft and email based on {text}"}
                else:
                    user_role = {"role": "user", "content": f"Revise the following email\n\n {text}"}

                completion = OPENAI_CLIENT.chat.completions.create(
                    model="gpt-4o",  # or gpt-4o-mini for faster/lower-cost responses
                    messages=[
                        {"role": "system", "content": INTERPRETOR_SYSTEM_MESSAGE.format(language="French") if draft_email \
                         else BUSINESS_COMMUNICATOR_SYSTEM_MESSAGE.format(language="English")},
                        user_role
                    ],
                    temperature=0.7,
                )

                system_reply  = completion.choices[0].message.content.strip()

                if not draft_email:

                    logging.info("\n--- Revised Email ---\n")
                    logging.info(system_reply)
                    logging.info("\n" + "="*80 + "\n")

                    logging.info("Are you satisfied with the drafted email?")
                    revised = input("Type 'y' to send it for drafting email or 'n' to continue revising: ").lower()
                    draft_email = revised == 'y'

                    if not draft_email:
                        text = input("Please provide any additional instructions for the email drafting (or press Enter to skip): ")

                else:
                    with open("drafted_email.html", "w", encoding="utf-8") as f:
                        f.write(system_reply)

                    break

        if system_reply:
            body_html = format_for_outlook(system_reply)

            return body_html

        return ""

    except httpx.HTTPError as e:
        logging.error(f"HTTP error during OpenAI API call: {e}")
    except APIConnectionError as e:
        logging.error(f"API connection error: {e}")
    except Exception as e:
        logging.error(f"Error generating email: {e}")