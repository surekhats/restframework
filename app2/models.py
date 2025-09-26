from django.db import models


class Course(models.Model):
    course_name = models.CharField(max_length=100)
    course_fees = models.CharField(max_length=100)

    def __str__(self):
        return self.course_name


class Student(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    age = models.IntegerField()
    email = models.EmailField(unique=True)
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='students')


    def __str__(self):
        return self.first_name + " " + self.last_name

# Create your models here.

class Doctor(models.Model):
    name=models.CharField(max_length=100)
    specialization=models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Patient(models.Model):
    first_name=models.CharField(max_length=100)
    last_name=models.CharField(max_length=100)
    age=models.IntegerField()
    doctor=models.ForeignKey(Doctor,on_delete=models.CASCADE,related_name='patients')

    def __str__(self):
        return self.first_name + " " + self.last_name

