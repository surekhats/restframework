from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse

from .forms import PatientForm

from .forms import StudentForm
from .models import Student,Course,Doctor,Patient

# Create your views here.
def demo(request):
    return HttpResponse("Hello world")

def demo2(request):
    return render(request,'demo2.html')

def person_details(request):
    person={
        'name':'surekha',
        'age':21,
        'place':'vypin'

    }
    return render(request,'person.html',person)

def student_details(request):
     stu=Student.objects.all()
     return render(request,'student_view.html',{'stud':stu})

def add_student(request):
    if request.method=="POST":
        form=StudentForm(request.POST)
        if form.is_valid():
               form.save()
        return HttpResponse('successfully completed')
    else:
        form = StudentForm()
    return render(request, 'add_student.html', {'form': form})


def patient(request):
    pat=Patient.objects.all()
    return render(request,'patient_view.html',{'patient':pat})

def doctor(request):
    doc=Doctor.objects.all()
    return render(request,'doctor_view.html',{'doctor':doc})

def add_patient(request):
    if request.method=="POST":
        form=PatientForm(request.POST)
        if form.is_valid():
            form.save()
        return HttpResponse('successfully completed')
    else:
        form=PatientForm()
    return render(request,'add_patient.html',{'form':form})


def course_list(request):
    courses = Course.objects.all()
    return render(request, "student_view.html", {'courses': courses})


def Course_students(request,id):
    course=get_object_or_404(Course,id=id)
    students=course.students.all()
    count=students.count()
    return render(request,"course_students.html",{'course':course,'students':students,'count':count})