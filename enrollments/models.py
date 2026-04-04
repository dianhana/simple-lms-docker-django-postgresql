from django.db import models
from django.conf import settings
from courses.models import Course, Lesson

User = settings.AUTH_USER_MODEL


class EnrollmentQuerySet(models.QuerySet):
    def for_student_dashboard(self):
        return self.select_related('student', 'course') \
                   .prefetch_related('progress_set')


class Enrollment(models.Model):
    student = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='enrollments'
    )
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='enrollments'
    )
    enrolled_at = models.DateTimeField(auto_now_add=True)

    objects = EnrollmentQuerySet.as_manager()

    class Meta:
        unique_together = ('student', 'course')

    # Tambahkan ini agar di dropdown muncul "Nama Siswa - Judul Kursus"
    def __str__(self):
        return f"{self.student.username} - {self.course.title}"


class Progress(models.Model):
    enrollment = models.ForeignKey(
        Enrollment,
        on_delete=models.CASCADE,
        related_name='progress_set'
    )
    lesson = models.ForeignKey(
        Lesson,
        on_delete=models.CASCADE
    )
    completed = models.BooleanField(default=False)

    class Meta:
        unique_together = ('enrollment', 'lesson')
        # Tambahkan ini agar di sidebar admin tulisannya "Progress" (bukan Progresss)
        verbose_name_plural = "Progress"

    # Tambahkan ini agar data progres mudah dibaca
    def __str__(self):
        return f"Progress: {self.enrollment.student.username} - {self.lesson.title}"