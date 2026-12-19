"""
This is just DJango auto gen file WSGI and ASGI esentially we can ignore this. Only reason this is here was cause it helped when studying the content and needed to see an example of WSGI file
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'todo_project.settings')

application = get_wsgi_application()
