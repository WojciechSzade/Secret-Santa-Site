from django.core.exceptions import ValidationError

from . import models

def validate_id_length(id_length):
    if type(id_length) != int:
        raise ValidationError("id_length must be an integer")
    elif id_length < models.min_id_length:
        raise ValidationError("id_length cannot be smaller than " + str(models.min_id_length))
    elif id_length > models.max_id_length:
        raise ValidationError("id_length cannot be larger than " + str(models.max_id_length))
