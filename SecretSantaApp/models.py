import os
from pathlib import Path
import smtplib
from django.db import models
import random
import string
from django.core.exceptions import ValidationError

from .validators import validate_id_length
# Create your models here.


class Member():
    pass


min_id_length = 4
max_id_length = 12


class Group(models.Model):
    """A group of people that will be participating in a Secret Santa"""
    id_length = models.IntegerField(default=min_id_length)
    name = models.CharField(max_length=200, help_text="Enter a group name")
    budget = models.IntegerField(default=0)
    group_id = models.SlugField(
        max_length=10, primary_key=True, verbose_name='Group ID')
    date_created = models.DateTimeField(auto_now=True, editable=True)
    date_modified = models.DateTimeField(auto_now=True, editable=True)
    data_start = models.DateTimeField(null=True, blank=True)
    data_end = models.DateTimeField(null=True, blank=True,
                                    help_text="Enter the date and time when the Secret Santa gifts have to be ready")
    game_started = models.BooleanField(default=False)
    all_emails_sent = models.BooleanField(default=False)

    def add_member(self, member_name, member_email, member_wishlist):
        """Add a member to the group"""
        member = Member(group=self, name=member_name,
                        email=member_email, wishlist=member_wishlist)
        member.save()

    def members(self):
        """Return a list of members in the group"""
        return Member.objects.filter(group=self)

    def member_count(self):
        """Return the number of members in the group"""
        return len(self.members())

    def members_targets(self):
        """Return a list of members and their targets"""
        members = self.members()
        targets = []
        for member in members:
            targets.append((member, member.target_member))
        return targets

    def generate_rand(self, id, id_current_length):
        """Generate a random string of length id_current_length - len(id)"""
        for i in range(len(id), id_current_length):
            id += random.choice(string.ascii_letters)
        return id

    def generate_group_id(self):
        """A function used to generate unique group_id"""
        validate_id_length(self.id_length)
        if len(self.name) < self.id_length - 1:
            id = self.name
        else:
            id = self.name[0:self.id_length - 1]
        for i in range(9):
            id = self.generate_rand(id, self.id_length)
            if (Group.objects.filter(group_id=id).exists()):
                continue
            else:
                self.group_id = id
                return
        else:
            self.id_length += 1
            return (self.generate_group_id())

    def draw_members(self):
        """Draw members for the group"""
        members = list(self.members())
        random.shuffle(members)
        for i in range(len(members)):
            members[i].target_member = members[(i + 1) % len(members)]
            members[i].save()
        self.game_started = True
        self.save()

    def start(self):
        """Start the game"""
        if self.game_started:
            raise ValidationError("The game has already started")
        self.draw_members()
        self.game_started = True
        self.send_emails()
        self.save()

    def get_email_credentials(self, file):
        """Get email credentials from a file"""
        with open(file, 'r') as f:
            lines = f.readlines()
            return (lines[0].strip(), lines[1].strip())

    def send_emails(self):
        """Send emails to all members"""
        email_server = smtplib.SMTP('smtp.gmail.com', 587)
        email_server.starttls()
        dir = "/SecretSantaApp/email_credentials/"
        file = "gmail1.txt"
        file_dir = os.getcwd() + dir + file
        server_email, server_email_password = self.get_email_credentials(
            file_dir)
        email_server.login(server_email, server_email_password)
        for member in self.members():
            try:
                member.send_email(email_server, server_email)
            except:
                raise ValidationError(
                    "An error occured while sending emails. Please try again")
        for member in self.members():
            if(member.email_sent):
                continue
            else:
                raise ValidationError(
                    "An error occured while sending emails. Please try again")
        self.all_emails_sent = True
        self.save()
        email_server.quit()

    def __str__(self):
        """Return a string representation of the model"""
        return self.name + " (" + self.group_id + ")"

    def save(self, *args, **kwargs):
        """Generate group_id and save the model"""
        if not self.group_id:
            self.generate_group_id()
        self.id_length = len(self.group_id)
        super(Group, self).save(*args, **kwargs)


class Member(models.Model):
    """A member of a group that will be participating in a Secret Santa"""
    name = models.CharField(max_length=200, help_text="Enter a member name")
    email = models.EmailField(max_length=200, help_text="Enter a member email")
    group = models.ForeignKey(Group, on_delete=models.CASCADE)
    date_created = models.DateTimeField(auto_now=True)
    date_modified = models.DateTimeField(auto_now=True)
    target_member = models.ForeignKey(
        'self', on_delete=models.CASCADE, null=True, blank=True)
    wishlist = models.TextField(
        null=True, blank=True, help_text="Enter a wishlist for the member")
    email_sent = models.BooleanField(default=False)

    def send_email(self, email_server, server_email):
        """Send an email to the member with secret santa information"""
        email_address = self.email
        subject = "Secret Santa Information"
        message = "Hello " + self.name + ",\n\n" + "You have been assigned " + self.target_member.name + \
            " as your Secret Santa. " + "Their wishlist is:\n" + \
            self.target_member.wishlist + "\n\n" + "Happy Holidays!"
        message = 'Subject: {}\n\n{}'.format(subject, message)
        try:
            email_server.sendmail(server_email, email_address, message)
        except:
            raise ValidationError("Email could not be sent")
        self.email_sent = True
        self.save()

    def __str__(self):
        """Return a string representation of the model"""
        return self.name
