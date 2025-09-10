from django.db import models   #djando db theke models import korlam
from django.contrib.auth.models import User  #django.contrib.auth.models theke User import korlam,je khane username,first_name,last_name,password and confirm_password by defualt tahke



class Account(models.Model):   #Account class 
    user=models.OneToOneField(User,related_name="acocunt",on_delete=models.CASCADE) #user je import korchilam ta diya object banalam
    roll=models.IntegerField(null="True",blank="true",default='00',unique="false") #Roll object
    reg=models.IntegerField(null="null",blank="true",default="000",unique="true")  #reg object
    departmen=models.CharField(max_length=50,null="True",blank="true") #epartment
    session=models.IntegerField(null="True",blank="true")

    def __str__(self):     # eiya holo data base e objet number er jaigai  first amne of user dedekhabe
        return self.user.first_name



