from django.db import models
from django.utils import timezone
# Create your models here.

class Teacher(models.Model):
    username= models.CharField(max_length=50,unique=True)
    password_hashed=models.CharField(max_length=64)
    salt=models.CharField(max_length=50)

    def __str__(self):
        return self.username

class Session(models.Model):
    teacher=models.ForeignKey(Teacher,on_delete=models.CASCADE)
    token=models.CharField(max_length=32,unique=True)
    created_at=models.DateTimeField(auto_now_add=True)
    expires_at=models.DateTimeField()

    def __str__(self):
        return f'{self.teacher.username}-{self.token}'
    
class Student(models.Model):
    name=models.CharField(max_length=100)
    subject=models.CharField(max_length=100)
    marks=models.IntegerField()

    def __str__(self):
        return f'{self.name}-{self.subject}'
    
class Auditlog(models.Model):
    teacher=models.ForeignKey(Teacher,on_delete=models.CASCADE)
    student=models.ForeignKey(Student,on_delete=models.CASCADE)
    old_marks= models.IntegerField()
    new_marks= models.IntegerField()
    updated_at= models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f'{self.teacher.username} updated {self.student.name} on {self.updated_at}'
