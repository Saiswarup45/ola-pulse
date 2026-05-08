import sys
import os

# Add the codespaces_flask_main directory to the path
current_dir = os.path.dirname(os.path.abspath(__file__))
codespaces_dir = os.path.join(current_dir, 'codespaces_flask_main')
sys.path.insert(0, codespaces_dir)

from app import create_app

app = create_app()
