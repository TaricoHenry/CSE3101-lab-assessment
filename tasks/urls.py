# set up the mapping of dunction to url
# and of course a human readable name that we can call like task_list instead of a lame url


# srtd import
from django.urls import path

# grab the views that we defined
from . import views

# set up mapping django pcks the first mathch
urlpatterns = [
    
    
    # empty is home
    path("", views.task_list, name="task_list"),
    
    # new is the create action
    path("new/", views.task_create, name="task_create"),
    
    # id is the num in the addy to pass in as the primary key for query
    path("<int:pk>/", views.task_detail, name="task_detail"),
    
    
    # use the same primary key id for edit ops
    path("<int:pk>/edit/", views.task_update, name="task_update"),
    
    
    # pass the confirm pf and submit to the same final view
    path("<int:pk>/delete/", views.task_delete, name="task_delete"),
]
