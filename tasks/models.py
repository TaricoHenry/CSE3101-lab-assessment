# setting up the actual model or data model 
# essentially the class if you are a spring guy like me this is where it makes the most sense and is super easy to follow

# std import
from django.db import models



# essentially one record in the DB
# we are using the auto id we defined earlier (dont want same things having same ids)
class Todo(models.Model):
    
    # 150 char required title
    title = models.CharField(max_length=150)

    # notes and this is skippable hence the blank == true
    description = models.TextField(blank=True)

    # tick box or flag for completed or not
    completed = models.BooleanField(default=False)

    # std audit log store a created at time stamp
    created_at = models.DateTimeField(auto_now_add=True)

    # reuse this mtd to print in jango shell for debugging 
    # left in here for sanity 
    def __str__(self):

        return self.title
