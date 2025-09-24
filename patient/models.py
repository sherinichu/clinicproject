from django.db import models

from doctor.models import Doctor

class Patient(models.Model):
    p_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=10)
    address = models.CharField(max_length=50)
    phone = models.CharField(max_length=10)
    # d=models.ForeignKey(Doctor,to_field='d_id',on_delete=models.CASCADE)

    d_id = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'patient'
# Create your models here.
