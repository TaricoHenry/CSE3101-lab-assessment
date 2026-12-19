# main view logic each is for a task from the lab



# set up 404 response and of course call the renderer to throw our data into the pg and need my redirect function
from django.shortcuts import get_object_or_404, redirect, render

# importing my stuff
from .forms import TodoForm
from .models import Todo


# main action class
def task_list(request):
    # obj to access the saved tasks
    all_the_tasks = Todo.objects.order_by("-created_at", "-pk")

    # just loop all tasks using the name of "tasks"
    return render(request, "tasks/task_list.html", {"tasks": all_the_tasks})


# pull details for a task
def task_detail(request, pk):
    # query by id
    the_one_i_picked = get_object_or_404(Todo, pk=pk)

    # return the result
    return render(request, "tasks/task_detail.html", {"task": the_one_i_picked})


# create a task
def task_create(request):
    # sending apost rq
    if request.method == "POST":
        new_form = TodoForm(request.POST)

        #trim and cehck if valid
        if new_form.is_valid():
            # insert new db row
            new_form.save()
            #jump back to list so refesh doesn't resubmit
            # this was such a dumb bug to fix
            return redirect("task_list")
    else:
        # GGET will pull an empty form
        new_form = TodoForm()

    # if its invalid send back the same form so we dont lose the vals we typed
    # using the same pg for edit so pass in Add task as the heading here
    return render(request, "tasks/task_form.html", {
        "form": new_form,
        "heading": "Add task",
    })


# update a task
def task_update(request, pk):
    # pull the task by id for both the GET and POST rq
    task_im_editing = get_object_or_404(Todo, pk=pk)

    if request.method == "POST":
        # pass in the new vals and of course the actual task im editing
        # leave out instance and we end up inserting another row in the DB
        # THis is another dumb behaviour that took a while to figure out
        edit_form = TodoForm(request.POST, instance=task_im_editing)

        #check valid
        if edit_form.is_valid():
            # untick the chk bx and completed goes back to False
            # can change the name and stuff but keep the same id
            edit_form.save()
            
            # read new vals from DB
            return redirect("task_list")
    else:
        # GET so fill the form with the vals we pulled from the DB
        edit_form = TodoForm(instance=task_im_editing)

    # same pg as add just switch up the heading and pass in my edit form
    return render(request, "tasks/task_form.html", {
        "form": edit_form,
        "heading": "Edit task",
    })


# same func for the confirm pg and the actual delete
def task_delete(request, pk):
    # query the task before we attempt anything or return 404
    task_to_go = get_object_or_404(Todo, pk=pk)

    # click delete and we get a GET rq
    # Confirm deletion sends a POST. (considered using a delete rq but that isn;t necessary)
    # double check token before allowing the POST RQ
    if request.method == "POST":
        # dump row with the id passed in
        task_to_go.delete()
        # go to the list view as the detail view is 404 as we deleted the row in the DB
        return redirect("task_list")

    # just show the confirm pg here havent deleted anything as yet
    return render(request, "tasks/task_confirm_delete.html", {"task": task_to_go})
