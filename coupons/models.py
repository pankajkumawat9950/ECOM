from django.db import models
import uuid

class Coupon(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    code = models.CharField(max_length=50, unique=True)
    discount_percent = models.IntegerField()
    active = models.BooleanField(default=True)
    valid_until = models.DateTimeField()

    def __str__(self):
        return self.code
