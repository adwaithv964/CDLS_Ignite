import os
import sys
from pathlib import Path

# Ensure the Django backend root directory is importable on Vercel
BASE_DIR = Path(__file__).resolve().parent.parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'cdls_ignite_backend.settings')

from cdls_ignite_backend.wsgi import application

app = application
