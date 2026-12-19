#Some metadata and stuff about the to do app
# allows us to connect the thing/ entry in settings.py to my actual controller code

# standard django import of app config
from django.apps import AppConfig


# keep all default stuff unless I wanna switch it up
class TasksConfig(AppConfig):
    # auto num id
    default_auto_field = 'django.db.models.BigAutoField'
    
    # match folder to every thing in INstalled apps
    name = 'tasks'
