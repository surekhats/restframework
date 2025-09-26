from django.contrib import admin
from.models import Student,Course
from.models import Doctor,Patient
# Register your models here.
admin.site.register(Student)
admin.site.register(Course)
admin.site.register(Doctor)
admin.site.register(Patient)