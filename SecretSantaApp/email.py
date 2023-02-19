from django.core.exceptions import ValidationError
from decouple import config
from django.core.mail import send_mail
from django.core.mail import EmailMessage
from django.core import mail



class Mailing:
    """Class for sending emails to members"""

    def __init__(self, group):
        self.group = group

    def send_emails(self):
        """Send emails to all members"""
        self.messeges = dict()
        self.email_server = mail.get_connection()
        self.email_server.open()
        for member in self.group.members():
            try:
                self.messeges[member] = (self.create_email(member))
            except:
                raise ValidationError(
                    "An error occured while creating emails content. Please try again")
        for message in self.messeges:
            try:
                self.messeges[message].send()
                message.email_sent = True
                message.save()
            except:
                raise ValidationError(
                    "An error occured while sending email to: " + mail.to + ". Please try again")
        # check if all mails have been sent
        for member in self.group.members():
            if (member.email_sent):
                continue
            else:
                raise ValidationError(
                    "An error occured while sending emails. Member: " + member.name + " has not been sent. Please try again")
        self.group.all_emails_sent = True
        self.group.save()
        self.email_server.close()

    def create_email(self, member):
        """Create an email for a member"""
        email_adress = member.email
        subject = "Secret Santa Information"
        message = "Hello " + member.name + ",\n\n" + "You have been assigned " + member.target_member.name + \
            " as your Secret Santa. " + "Their wishlist is:\n" + \
            member.target_member.wishlist + "\n\n" + "Happy Holidays!"
        complete_message = EmailMessage(subject=subject, body=message, to=[
                                        email_adress], from_email=config("GMAIL_EMAIL"), connection=self.email_server)
        return complete_message


class MessagesList:
    def __init__(self, member, message):
        self.member = member
        self.message = message