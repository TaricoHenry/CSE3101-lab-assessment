# setting up the form for a task

# standard form import
from django import forms

#keep rules already defined
from .models import Todo


# using this one form for both edit and add task
class TodoForm(forms.ModelForm):
    
    # tell py jango what model and form to use for what
    class Meta:
        
        # my already set up required title, notes and check bx
        model = Todo
        
        # basically defining the order in which to show the fields
        # oof course a super cool trick is that we can call the is_valid() func to see if stuff valid before we commit and save 
        # took a lil while to figure out the lil trick
        fields = ["title", "description", "completed"]
