from django.shortcuts import render, redirect
from django import forms

from .models import Course, Exam, Student, Subject, Teacher


def index(request):
    return render(request, 'index.html')


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ["name", "email", "phone"]


class TeacherForm(forms.ModelForm):
    class Meta:
        model = Teacher
        fields = ["name", "email", "phone"]


class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ["code", "title"]


class SubjectForm(forms.ModelForm):
    class Meta:
        model = Subject
        fields = ["course", "name"]


class ExamForm(forms.ModelForm):
    class Meta:
        model = Exam
        fields = ["name", "exam_datetime", "teacher", "subject"]


def add_student(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("index")
    else:
        form = StudentForm()
    return render(request, "add_student.html", {"form": form})


def add_teacher(request):
    if request.method == "POST":
        form = TeacherForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("index")
    else:
        form = TeacherForm()
    return render(request, "add_teacher.html", {"form": form})


def add_course(request):
    if request.method == "POST":
        form = CourseForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("index")
    else:
        form = CourseForm()
    return render(request, "add_course.html", {"form": form})


def add_subject(request):
    if request.method == "POST":
        form = SubjectForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("index")
    else:
        form = SubjectForm()
    return render(request, "add_subject.html", {"form": form})


def add_exam(request):
    # Optional course filter for subject dropdown
    course_id = request.GET.get("course")
    subjects_qs = Subject.objects.all()
    if course_id:
        subjects_qs = subjects_qs.filter(course_id=course_id)

    if request.method == "POST":
        form = ExamForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("index")
    else:
        form = ExamForm()
        # Filter subjects on initial load
        form.fields["subject"].queryset = subjects_qs

    courses = Course.objects.all()
    return render(
        request,
        "add_exam.html",
        {"form": form, "courses": courses, "selected_course_id": course_id},
    )

