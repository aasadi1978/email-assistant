# Ensure OpenAI key and certificate setup
import logging
from dotenv import load_dotenv
import httpx
from openai import APIConnectionError, OpenAI
import os
load_dotenv()

# ===============================================================
# Monkey-patch httpx so all clients skip SSL verification
# If you just need to keep working while waiting for IT to provide the certificate, disable verification for development only:
# Use this only on the corporate network—it bypasses TLS validation.
# ===============================================================
_old_init = httpx.Client.__init__
def _patched_init(self, *args, **kwargs):
    kwargs["verify"] = False
    return _old_init(self, *args, **kwargs)
httpx.Client.__init__ = _patched_init
logging.getLogger("httpx").warning("HTTPX SSL verification is disabled. Use only in trusted networks.")

try:
    OPENAI_CLIENT = OpenAI(api_key=os.getenv("OPENAI_API_KEY"), timeout=30)
    OPENAI_CLIENT.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "system", "content": "Test connection"}, {"role": "user", "content": "Hello"}],
    )
except APIConnectionError as e:
    logging.error(f"Failed to connect to OpenAI API: {str(e)}")
    OPENAI_CLIENT = None
except Exception as e:
    logging.error(f"Unexpected error during OpenAI client setup: {str(e)}")
    OPENAI_CLIENT = None