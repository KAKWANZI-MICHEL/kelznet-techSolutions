import os
import sys

# Ensure backend path is on sys.path
BASE_DIR = os.path.dirname(__file__)
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from app import create_app

application = create_app()


