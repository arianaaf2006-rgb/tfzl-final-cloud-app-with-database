from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseRedirect
from django.urls import reverse
from .models import Course, Enrollment, Question, Choice, Submission

def index(request):
    courses = Course.objects.all()
    return render(request, 'onlinecourse/course_list.html', {'courses': courses})

def course_details(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    enrolled = False
    if request.user.is_authenticated:
        enrolled = Enrollment.objects.filter(user=request.user, course=course).exists()
    return render(request, 'onlinecourse/course_details_bootstrap.html', 
                  {'course': course, 'enrolled': enrolled})

@login_required
def enroll(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    Enrollment.objects.get_or_create(user=request.user, course=course)
    return redirect('course_details', course_id)

@login_required
def submit(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    enrollment = get_object_or_404(Enrollment, user=request.user, course=course)
    
    if request.method == 'POST':
        submission = Submission.objects.create(enrollment=enrollment)
        for question in course.question_set.all():
            selected_choice_id = request.POST.get(f'question_{question.id}')
            if selected_choice_id:
                choice = get_object_or_404(Choice, pk=selected_choice_id)
                submission.choices.add(choice)
        submission.save()
        return redirect('show_exam_result', course_id, submission.id)
    
    return redirect('course_details', course_id)

@login_required
def show_exam_result(request, course_id, submission_id):
    course = get_object_or_404(Course, pk=course_id)
    submission = get_object_or_404(Submission, pk=submission_id)
    selected_ids = list(submission.choices.values_list('id', flat=True))
    
    total_score = 0
    earned_score = 0
    
    for question in course.question_set.all():
        total_score += question.grade
        if question.is_get_score(selected_ids):
            earned_score += question.grade
    
    grade = int((earned_score / total_score * 100) if total_score > 0 else 0)
    
    return render(request, 'onlinecourse/exam_result.html', {
        'course': course,
        'submission': submission,
        'grade': grade,
        'selected_ids': selected_ids,
    })
