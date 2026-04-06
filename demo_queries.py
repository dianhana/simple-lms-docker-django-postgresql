import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from enrollments.models import Enrollment
from django.db import connection


# ❌ N+1 Problem
enrollments = Enrollment.objects.all()
for e in enrollments:
    print(e.student.username, e.course.title)

print("Query count (N+1):", len(connection.queries))


# ✅ Optimized
connection.queries_log.clear()

enrollments = Enrollment.objects.select_related('student', 'course')
for e in enrollments:
    print(e.student.username, e.course.title)

print("Query count (Optimized):", len(connection.queries))