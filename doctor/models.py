from django.db import models

class Doctor(models.Model):
    d_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=10)
    qualification = models.CharField(max_length=10)
    age = models.IntegerField()
    department = models.CharField(max_length=50)
    photo = models.CharField(max_length=50)

    class Meta:
        managed = False
        db_table = 'doctor'

class Login(models.Model):
    l_id = models.AutoField(primary_key=True)
    username = models.CharField(max_length=30)
    password = models.CharField(max_length=8)
    type = models.CharField(max_length=5)
    u_id = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'login'


# Create your models here.
