import os
import sys

# --- Section: Serverless Entry Handler ---
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import app
