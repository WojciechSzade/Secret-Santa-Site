from django.shortcuts import render
from django.http import HttpResponseRedirect, HttpResponse
from django.urls import reverse
from django.views import View
from django.contrib.auth import authenticate, login, logout

from .models import Group, Member, User
from .forms import GroupForm, MemberForm, UserForm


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
            return HttpResponseRedirect(reverse("SecretSantaApp:register", args=[new_group.group_id]))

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
    #write based on the commented function below
    template_name = "SecretSantaApp/group.html"
    def get(self, request, group_id):
        if not request.user.is_authenticated:
            return render(request, "SecretSantaApp/error.html", {"error_code": 403, "error_message": "You need to be logged in to view this page"})
        if request.user.username != group_id:
            return render(request, "SecretSantaApp/error.html", {"error_code": 403, "error_message": "You can only view your own group"})
        group = Group.objects.get(group_id=group_id)
        context = {"group": group}
        return render(request, self.template_name, context)




# def group(request, group_id):
#     """The group page, you can add members to the group here"""
#     if not request.user.is_authenticated:
#         return render(request, "SecretSantaApp/error.html", {"error_code": 403, "error_message": "You need to be logged in to view this page"})
#     if request.user.username != group_id:
#         return render(request, "SecretSantaApp/error.html", {"error_code": 403, "error_message": "You can only view your own group"})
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
            return render(request, "SecretSantaApp/joined.html", {"group": group, "member": new_member})
        return render(request, "SecretSantaApp/join.html", {"group" : group, "memberForm" : self.form_class})

class register(View):
    """The register page -> seen after creating a group. Used to link a group to it's creator user."""
    form_class = UserForm
    template_name = "SecretSantaApp/register.html"
    def get(self, request, group_id):
        self.group = Group.objects.get(group_id=group_id)
        if self.group is None:
            return render(request, "SecretSantaApp/error.html", {"error_code": 404, "error_message": "Group not found"})
        if self.group.creator_user is not None:
            return render(request, "SecretSantaApp/error.html", {"group": self.group, "error_code": 403, "error_message": "This group already has a creator user"})
        form = self.form_class()
        return render(request, self.template_name, {"group": self.group, "userForm": form})
    def post(self, request, group_id):
        self.group = Group.objects.get(group_id=group_id)
        form = self.form_class(request.POST)
        if form.is_valid():
            username = self.group.group_id
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            user = User.objects.create_user(username=username, email=email, password=password)
            user.save()
            self.group.creator_user = user
            self.group.save()
            login(request, user)
            return HttpResponseRedirect(reverse("SecretSantaApp:group", args=(self.group.group_id,)))
        return render(request, "SecretSantaApp/register.html", {"group": self.group, "userForm": self.form_class})

    


# def register(request, group_id):
#     """The register page -> seen after creating a group. Used to link a group to it's creator user."""
#     group = Group.objects.get(group_id=group_id)
#     if group is None:
#         return render(request, "SecretSantaApp/error.html", {"error_code": 404, "error_message": "Group not found"})
#     if group.creator_user is not None:
#         return render(request, "SecretSantaApp/error.html", {"group": group, "error_code": 403, "error_message": "This group already has a creator user"})
#     userForm = UserForm()
#     if request.method == "POST":
#         userForm = UserForm(request.POST)
#         if userForm.is_valid():
#             username = group.group_id
#             email = userForm.cleaned_data['email']
#             password = userForm.cleaned_data['password']
#             user = User.objects.create_user(username, email, password)
#             group.creator_user = user
#             group.save()
#             login(request, user)
#             return HttpResponseRedirect(reverse("SecretSantaApp:group", args=[group.group_id]))
#     return render(request, "SecretSantaApp/register.html", {"group" : group, "userForm" : userForm})


class login_view(View):
    """The login page, you can login here"""
    #write based on the function below
    #THERE IS NO FORM BELOW
    def get(self, request):
        return render(request, "SecretSantaApp/login.html")
    def post(self, request):
        email = request.POST["email"]
        password = request.POST["password"]
        user = User.objects.get(email=email)
        if user is None:
            return render(request, "SecretSantaApp/login.html", {"message": "Invalid credentials"})
        if type(user) is list:
            if len(user) > 1:
                return HttpResponse("Not implemented yet")
        group = Group.objects.get(creator_user=user)
        if group is None:
            return render(request, "SecretSantaApp/login.html", {"message": "No group found for this user"})
        user_log = authenticate(request, username=group.group_id, password=password)
        if user_log is not None:
            login(request, user_log)
            return HttpResponseRedirect(reverse("SecretSantaApp:group", args=[group.group_id]))
        else:
            return render(request, "SecretSantaApp/login.html", {"message": "Invalid credentials"})

# def login_view(request):
#     """The login page, you can login here"""
#     if request.method == "POST":
#         email = request.POST["email"]
#         password = request.POST["password"]
#         user = User.objects.get(email=email)
#         if user is None:
#             return render(request, "SecretSantaApp/login.html", {"message": "Invalid credentials"})
#         if type(user) is list:
#             if len(user) > 1:
#                 return HttpResponse("Not implemented yet") # TODO handle multiple users with same email -> let them select group
#         group = Group.objects.get(creator_user=user)
#         if group is None:
#             return render(request, "SecretSantaApp/login.html", {"message": "No group found for this user"})
#         user_log = authenticate(request, username=group.group_id, password=password)
#         if user_log is not None:
#             login(request, user_log)
#             return HttpResponseRedirect(reverse("SecretSantaApp:group", args=[group.group_id]))
#         else:
#             return render(request, "SecretSantaApp/login.html", {"message": "Invalid credentials"})
#     return render(request, "SecretSantaApp/login.html")