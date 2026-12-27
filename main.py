"""main.py - Application Entry Point for EduPath AI.

Allows launching the Personalized Learning Recommendation System
either directly via `python main.py` or via standard `streamlit run app.py`.
"""

import sys
from pathlib import Path
from streamlit.web import cli as stcli

if __name__ == "__main__":
    app_path = str(Path(__file__).parent / "app.py")
    sys.argv = ["streamlit", "run", app_path]
    sys.exit(stcli.main())
