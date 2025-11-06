# Ensure OpenAI key and certificate setup
import logging
from dotenv import load_dotenv
import httpx
from openai import OpenAI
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


OPENAI_CLIENT = OpenAI(api_key=os.getenv("OPENAI_API_KEY"), timeout=30)