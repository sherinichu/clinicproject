from django.db import models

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
