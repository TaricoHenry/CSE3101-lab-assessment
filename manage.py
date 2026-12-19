#!/usr/bin/env python
"""
std file django gives us to run stuff from the terminal
basically the same file i use to start the app and run my DB migrations
"""

# os for env stuff and sys to grab what we typed in the terminal
import os
import sys


def main():
    """pass the cmd over to django"""
    # tell django which settings file to use if we didnt already set it
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'todo_project.settings')
    # pull in the func that runs the cmd
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        # if we get here double check we activated the right conda env
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    # so if i run python manage.py migrate we get ['manage.py', 'migrate'] here
    execute_from_command_line(sys.argv)


# std python stuff so main only runs if we run this file directly
if __name__ == '__main__':
    main()
