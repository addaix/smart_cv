"""pytest setup: collection must work without the optional extras or any credentials.

- ``smart_cv/st_interface.py`` is a Streamlit script (importing it runs the app), so it is
  never collected: run it with ``streamlit run smart_cv/st_interface.py``.
- ``raglab_bak`` creates an OpenAI client when it is imported, which refuses to start
  without a key; a placeholder lets the modules import. No request is made with it.
"""

import os

collect_ignore = ["smart_cv/st_interface.py"]
os.environ.setdefault("OPENAI_API_KEY", "placeholder-not-a-real-key")
