import sys
import os

# Add your project directory to the sys.path
project_home = '/home/DataInvoice/mysite'  # ✅ Change to your real username
if project_home not in sys.path:
    sys.path.insert(0, project_home)

# Set environment variable (optional)
os.environ['FLASK_APP'] = 'appsales.py'

# Import app as application
from appsales import app as application
