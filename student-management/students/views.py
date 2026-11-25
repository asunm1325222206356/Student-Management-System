from django.shortcuts import render, redirect
from .models import Student


def home(request):
    return render(request, "home.html")


def add_student(request):
    if request.method == "POST":
        name = request.POST["name"]
        email = request.POST["email"]
        phone = request.POST["phone"]
        course = request.POST["course"]

        Student.objects.create(
            name=name,
            email=email,
            phone=phone,
            course=course
        )

        return redirect("student_list")

    return render(request, "add_student.html")


def student_list(request):
    students = Student.objects.all()
    return render(request, "student_list.html", {"students": students})

def student_list(request):
    students = Student.objects.all()
    return render(request, "student_list.html", {"students": students})


def edit_student(request, id):
    student = Student.objects.get(id=id)

    if request.method == "POST":
        student.name = request.POST["name"]
        student.email = request.POST["email"]
        student.phone = request.POST["phone"]
        student.course = request.POST["course"]
        student.save()

        return redirect("student_list")

    return render(request, "edit_student.html", {"student": student})


def delete_student(request, id):
    student = Student.objects.get(id=id)
    student.delete()

    return redirect("student_list")