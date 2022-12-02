from django.shortcuts import render
from django.http import HttpResponseRedirect, HttpResponse
from django.urls import reverse

from .forms import GroupForm
from .models import Group, Member

# Create your views here.
def index(request):
    """The home page for Secret Santa, you can start a new group here (enter a group name)"""
    formGroup = GroupForm()
    if request.method == "POST":
        formGroup = GroupForm(request.POST)
        if formGroup.is_valid():
            new_group = formGroup.save()
            return HttpResponseRedirect(reverse("SecretSantaApp:group", args=[new_group.group_id]))
    return render(request, "SecretSantaApp/index.html", {"formGroup": formGroup})

def group(request, group_id):
    """The group page, you can add members to the group here"""
    group = Group.objects.get(group_id=group_id)
    context = {"group": group}
    
    return render(request, "SecretSantaApp/group.html", context)

def start(request, group_id):
    return HttpResponse("You're starting the Secret Santa for group %s." % group_id)