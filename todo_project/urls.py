"""
Setting up the urls essentailly setting up what open which page.
"""
from django.contrib import admin


# import the redirect func
from django.shortcuts import redirect

# mathc on addy and throw the remaing part to other url file
from django.urls import include, path


# setting up my home pg  basically redirect root to the the task page so we dont have to throw 404
def home(request):
    
    #pull by name
    return redirect('task_list')


# run through till we get a match
urlpatterns = [
    # set home or root
    path('', home, name='home'),
    
    # tasks
    path('tasks/', include('tasks.urls')),
    
    # admin page is separate from other pages 
    path('admin/', admin.site.urls),
]
