import logging
from src.system_message import BUSINESS_COMMUNICATOR_SYSTEM_MESSAGE, INTERPRETOR_SYSTEM_MESSAGE
from src.format_email import format_for_outlook
from src.client import OPENAI_CLIENT
import httpx
from openai import APIConnectionError
from pathlib import Path


def draft_bilingual_email() -> str:
    """
    Draft a bilingual (English/French) email using OpenAI API only.
    """
    try:

        draft = ""
        # if Path("drafted_email.html").exists():
        #     if input("Drafted email already exists. Loading the file? y/n: ").lower() == 'y':
        #         with open("drafted_email.html", "r", encoding="utf-8") as f:
        #             styled_message = f.read()

        draft_email = False
        system_reply = ""

        while True:

            if draft_email and draft != "":
                user_role = {"role": "user", "content": f"Draft and email based on {draft}"}
            else:

                if Path("draft.txt").exists():
                    with open("draft.txt", "r", encoding="utf-8") as f:
                        draft = f.read()

                    print(f"Loaded draft from draft.txt.: {draft[:100]} ...")

                user_role = {"role": "user", "content": f"Revise the following email\n\n {draft}"}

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

                with open("draft.txt", "w", encoding="utf-8") as f:
                    f.write(system_reply)

                logging.info("Are you satisfied with the drafted email?")
                revised = input("Type 'y' to send it for drafting email or 'n' to continue revising in draft.txt: ").lower()
                draft_email = revised == 'y'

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