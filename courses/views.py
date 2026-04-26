from django.shortcuts import render

# Create your views here.
from django.http import JsonResponse
from .models import Course
from enrollments.models import Enrollment
from django.db.models import Count


# =========================
# 1. COURSE LIST
# =========================

# ❌ BASELINE (N+1 problem)
def course_list_baseline(request):
    courses = Course.objects.all()
    data = []

    for c in courses:
        data.append({
            'course': c.title,
            'teacher': c.instructor.username,
        })

    return JsonResponse({'data': data})


# ✅ OPTIMIZED
def course_list_optimized(request):
    courses = Course.objects.select_related('instructor')
    data = []

    for c in courses:
        data.append({
            'course': c.title,
            'teacher': c.instructor.username,
        })

    return JsonResponse({'data': data})


# =========================
# 2. COURSE MEMBERS
# =========================

# ❌ BASELINE
def course_members_baseline(request):
    courses = Course.objects.all()
    data = []

    for c in courses:
        member_count = Enrollment.objects.filter(course=c).count()

        data.append({
            'course': c.title,
            'member_count': member_count,
        })

    return JsonResponse({'data': data})


# ✅ OPTIMIZED
def course_members_optimized(request):
    courses = Course.objects.prefetch_related('enrollments')
    data = []

    for c in courses:
        data.append({
            'course': c.title,
            'member_count': c.enrollments.count(),
        })

    return JsonResponse({'data': data})


# =========================
# 3. DASHBOARD
# =========================

# ❌ BASELINE
def course_dashboard_baseline(request):
    courses = Course.objects.all()

    total = courses.count()
    total_students = 0

    for c in courses:
        total_students += Enrollment.objects.filter(course=c).count()

    return JsonResponse({
        'total_course': total,
        'total_students': total_students
    })


# ✅ OPTIMIZED
def course_dashboard_optimized(request):
    courses = Course.objects.annotate(
        total_students=Count('enrollments')
    )

    total_course = courses.count()
    total_students = sum(c.total_students for c in courses)

    return JsonResponse({
        'total_course': total_course,
        'total_students': total_students
    })