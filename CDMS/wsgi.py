# wsgi.py
import sys
path = '/home/Murali/mysite'
if path not in sys.path:
    sys.path.insert(0, path)

from app_main import app as application
