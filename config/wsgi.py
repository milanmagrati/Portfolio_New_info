"""
WSGI config for config project.

Exposes ``application`` (standard WSGI) and ``app`` (required by Vercel Python).
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

application = get_wsgi_application()
app = application
