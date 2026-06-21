from django.db import models

class Status(models.TextChoices):
    INITIAL = "Initial"
    KHALTI_PROCESS = "Khalti Process"
    COMPLETED = "Completed"
    PENDING = "Pending"
    USER_CANCELED = "User canceled"

# Create your models here.
class TXN(models.Model):
    product = models.ForeignKey('product.Product',on_delete=models.RESTRICT)
    full_name = models.CharField(max_length=50, null=True, blank=True)
    phone = models.PositiveBigIntegerField(default=0)
    qty = models.PositiveIntegerField(default=1)
    name = models.CharField(max_length=100,blank=True)
    amount = models.DecimalField(max_digits=10,decimal_places=2)
    status =models.CharField(max_length=20,choices=Status.choices,default=Status.INITIAL)
    txn_id = models.CharField(max_length=50,blank=True,null=True)
    pidx = models.CharField(max_length=30, null=True, blank=True)
    location = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


