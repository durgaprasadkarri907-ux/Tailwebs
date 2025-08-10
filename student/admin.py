from django.contrib import admin

# Register your models here.
from student.models import *
admin.site.register(Teacher)
admin.site.register(Session)
admin.site.register(Student)
admin.site.register(Auditlog)
