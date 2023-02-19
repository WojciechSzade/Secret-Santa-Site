from django.shortcuts import render
from django.http import HttpResponseRedirect, HttpResponse
from django.urls import reverse

from .forms import GroupForm, MemberForm, UserForm
from .models import Group, Member, User

# Create your views here.
def index(request):
    """The home page for Secret Santa, you can start a new group here (enter a group name)"""
    formGroup = GroupForm()
    if request.method == "POST":
        formGroup = GroupForm(request.POST)
        if formGroup.is_valid():
            new_group = formGroup.save()
            # return HttpResponseRedirect(reverse("SecretSantaApp:group", args=[new_group.group_id]))
            return HttpResponseRedirect(reverse("SecretSantaApp:register", args=[new_group.group_id]))
    return render(request, "SecretSantaApp/index.html", {"formGroup": formGroup})

def group(request, group_id):
    """The group page, you can add members to the group here"""
    group = Group.objects.get(group_id=group_id)
    context = {"group": group}
    
    return render(request, "SecretSantaApp/group.html", context)

def start(request, group_id):
    """The group page after starting the game, also start procces being done here."""
    group = Group.objects.get(group_id=group_id)
    if not group.game_started:
        if group.member_count() < 2:
            return render(request, "SecretSantaApp/group.html", {"group": group, "error_message": "You need at least 2 members to start the game"})
        else:
            group.start()
    else:
        return HttpResponse("Game already started")
    return HttpResponse("Game started, you can now view the results:")

def join(request, group_id):
    """The join page, you can join a group here (enter your name)"""
    group = Group.objects.get(group_id=group_id)
    if group is None:
        return render(request, "SecretSantaApp/error.html", {"error_code": 404, "error_message": "Group not found"})
    if group.game_started:
        return render(request, "SecretSantaApp/error.html", {"group": group, "error_code": 403, "error_message": "The game has already started"})
    memberForm = MemberForm()
    if request.method == "POST":
        memberForm = MemberForm(request.POST)
        if memberForm.is_valid():
            new_member = memberForm.save(commit=False)
            new_member.group = group
            new_member.save()
            return render(request, "SecretSantaApp/joined.html", {"group": group, "member": new_member})
    return render(request, "SecretSantaApp/join.html", {"group" : group, "memberForm" : memberForm})

def register(request, group_id):
    """The register page -> seen after creating a group. Used to link a group to it's creator user."""
    group = Group.objects.get(group_id=group_id)
    if group is None:
        return render(request, "SecretSantaApp/error.html", {"error_code": 404, "error_message": "Group not found"})
    if group.creator_user is not None:
        return render(request, "SecretSantaApp/error.html", {"group": group, "error_code": 403, "error_message": "This group already has a creator user"})
    userForm = UserForm()
    if request.method == "POST":
        userForm = UserForm(request.POST)
        if userForm.is_valid():
            username = group.group_id
            email = userForm.cleaned_data['email']
            password = userForm.cleaned_data['password']
            user = User.objects.create_user(username, email, password)
            group.creator_user = user
            group.save()
            return HttpResponseRedirect(reverse("SecretSantaApp:group", args=[group.group_id]))
    return render(request, "SecretSantaApp/register.html", {"group" : group, "userForm" : userForm})