"""
setting for the web app. tell jango to connect to the db how to get the tsk pgs and time zone stuff nothing fancy
"""

import os
from pathlib import Path

# jump to manage py
BASE_DIR = Path(__file__).resolve().parent.parent


# pull secret from env
SECRET_KEY = os.environ["DJANGO_SECRET_KEY"]

# keep debugs this was needed as we were building
DEBUG = True

# need this so we can do local host
ALLOWED_HOSTS = []


# std apps for jango
INSTALLED_APPS = [
    # admin django stuff
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    
    #use and session
    'django.contrib.sessions',
    'django.contrib.messages',
    
    # find the static files
    'django.contrib.staticfiles',
    
    # define my to do so jango can find it
    'tasks',
]

# check every rq and response
MIDDLEWARE = [
    # run std secruity settings
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    
    # verify token on post
    'django.middleware.csrf.CsrfViewMiddleware',
    
    # of course allow user and message to be visible on pg
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    
    # prevent other sites and stuff from hijacking this session
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# set root url lookup
ROOT_URLCONF = 'todo_project.urls'

# mathc the views so we get the nice UI
TEMPLATES = [
    {
        
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        
        # find templates
        'APP_DIRS': True,
        'OPTIONS': {
            
            # add user reqeusts etc
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

# apply wsgi so we can route requests
WSGI_APPLICATION = 'todo_project.wsgi.application'


DATABASES = {
    'default': {
        
        # Use postgres and the admin user we set earlier
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'todo_db',
        'USER': 'todo_user',
        # grab my super secret password
        'PASSWORD': os.environ['TODO_DB_PASSWORD'],
        
        # connect to the DB
        'HOST': '127.0.0.1',
        'PORT': '5433',
    }
}


#std user stuff too short pw too short username etc
# std stuff from stack overflow
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# set english as language
LANGUAGE_CODE = 'en-us'

# use gy time zone
TIME_ZONE = 'America/Guyana'

# allow translate
USE_I18N = True

#alwasy track the time zones. we dont wannt to do any manual time zone conversion stress
USE_TZ = True


# set the base URI and URL for staic stuff
STATIC_URL = 'static/'

# set the auto id for jango to use and set
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
