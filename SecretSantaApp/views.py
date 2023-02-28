from django.shortcuts import render
from django.http import HttpResponseRedirect, HttpResponse
from django.urls import reverse
from django.views import View

from .forms import GroupForm, MemberForm
from .models import Group, Member

# Create your views here.

class index(View):
    """The home page for Secret Santa, you can start a new group here (enter a group name)"""
    form_class = GroupForm
    template_name = "SecretSantaApp/index.html"
    def get(self, request, *args, **kwargs):
        form = self.form_class()
        return render(request, self.template_name, {"formGroup": form})

    def post(self, request, *args, **kwargs):
        form =  self.form_class(request.POST)
        if form.is_valid():
            new_group = form.save()
            return HttpResponseRedirect(reverse("SecretSantaApp:group", args=[new_group.group_id]))

        return render(request, self.template_name, {"formGroup": form})


# def index(request):
#     """The home page for Secret Santa, you can start a new group here (enter a group name)"""
#     formGroup = GroupForm()
#     if request.method == "POST":
#         formGroup = GroupForm(request.POST)
#         if formGroup.is_valid():
#             new_group = formGroup.save()
#             return HttpResponseRedirect(reverse("SecretSantaApp:group", args=[new_group.group_id]))

#     return render(request, "SecretSantaApp/index.html", {"formGroup": formGroup})


class group(View):
    """The group page, you can add members to the group here"""
    def get(self, request, group_id):
        group = Group.objects.get(group_id=group_id)
        context = {"group": group}
        return render(request, "SecretSantaApp/group.html", context)


# def group(request, group_id):
#     """The group page, you can add members to the group here"""
#     group = Group.objects.get(group_id=group_id)
#     context = {"group": group}
    
#     return render(request, "SecretSantaApp/group.html", context)

class start(View):
    """The group page after starting the game, also start procces being done here."""
    def get(self, request, group_id):
        self.group = Group.objects.get(group_id=group_id)
        if not self.group.game_started:
            if self.group.member_count() < 2:
                return render(request, "SecretSantaApp/group.html", {"group": group, "error_message": "You need at least 2 members to start the game"})
            else:
                self.group.start()
        else:
            return HttpResponse("Game already started")
        return HttpResponse("Game started, you can now view the results:")

# def start(request, group_id):
#     """The group page after starting the game, also start procces being done here."""
#     group = Group.objects.get(group_id=group_id)
#     if not group.game_started:
#         if group.member_count() < 2:
#             return render(request, "SecretSantaApp/group.html", {"group": group, "error_message": "You need at least 2 members to start the game"})
#         else:
#             group.start()
#     else:
#         return HttpResponse("Game already started")
#     return HttpResponse("Game started, you can now view the results:")

class join(View):
    """The join page, you can join a group here (enter your name)"""
    form_class = MemberForm
    template_name = "SecretSantaApp/join.html"
    def get(self, request, group_id):
        self.group = Group.objects.get(group_id=group_id)
        if self.group is None:
            return render(request, "SecretSantaApp/error.html", {"error_code": 404})
        if self.group.game_started:
            return render(request, "SecretSantaApp/error.html", {"group": self.group, "error_code": 403})
        form = self.form_class()
        return render(request, self.template_name, {"group" : self.group, "memberForm" : form})

    def post(self, request, group_id):
        self.group = Group.objects.get(group_id=group_id)
        form = self.form_class(request.POST)
        if form.is_valid():
            new_member = form.save(commit=False)
            new_member.group = self.group
            new_member.save()
            return render(request, "SecretSantaApp/joined.html", {"group": self.group, "member": new_member})
        return render(request, self.template_name, {"group" : self.group, "memberForm" : form})
        

# def join(request, group_id):
#     """The join page, you can join a group here (enter your name)"""
#     group = Group.objects.get(group_id=group_id)
#     if group is None:
#         return render(request, "SecretSantaApp/error.html", {"error_code": 404})
#     if group.game_started:
#         return render(request, "SecretSantaApp/error.html", {"group": group, "error_code": 403})
#     memberForm = MemberForm()
#     if request.method == "POST":
#         memberForm = MemberForm(request.POST)
#         if memberForm.is_valid():
#             new_member = memberForm.save(commit=False)
#             new_member.group = group
#             new_member.save()
#             return render(request, "SecretSantaApp/joined.html", {"group": group, "member": new_member})
#     return render(request, "SecretSantaApp/join.html", {"group" : group, "memberForm" : memberForm})
