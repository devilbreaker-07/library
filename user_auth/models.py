from django.db import models

# Create your models here.


class Member(models.Model):
    userId=models.CharField(max_length=64,primary_key=True)
    password=models.CharField(max_length=64)
    username=models.CharField(max_length=64,default=None)

    class Meta:
        db_table='user_auth' 

    def __str__(self):
        return 'userId:{} ,username:{}'.format(self.userId,self.username)