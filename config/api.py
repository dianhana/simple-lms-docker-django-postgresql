from ninja import NinjaAPI
from django.shortcuts import get_object_or_404

api = NinjaAPI()

# ================= IMPORT =================
from users.models import User
from users.schema import RegisterSchema, LoginSchema
from users.auth import create_access_token

from courses.models import Course
from courses.schema import CourseSchema

from enrollments.models import Enrollment, Progress


# ================= ROLE CHECK =================
def is_instructor(user):
    return user.role == "instructor"

def is_admin(user):
    return user.is_superuser

def is_student(user):
    return user.role == "student"


# ================= AUTH =================
@api.post("/auth/register")
def register(request, data: RegisterSchema):
    user = User.objects.create_user(
        username=data.username,
        password=data.password,
        role="student"
    )
    return {"message": "User created"}


@api.post("/auth/login")
def login(request, data: LoginSchema):
    user = User.objects.filter(username=data.username).first()

    if not user or not user.check_password(data.password):
        return {"error": "Invalid login"}

    token = create_access_token({"user_id": user.id})
    return {"access_token": token}


@api.get("/auth/me")
def me(request):
    return {"user": str(request.user)}


# ================= COURSES (PUBLIC) =================
@api.get("/courses", response=list[CourseSchema])
def list_courses(request):
    return Course.objects.all()


@api.get("/courses/{course_id}", response=CourseSchema)
def course_detail(request, course_id: int):
    return get_object_or_404(Course, id=course_id)


# ================= COURSES (PROTECTED) =================
@api.post("/courses")
def create_course(request, data: CourseSchema):
    if not is_instructor(request.user):
        return {"error": "Only instructor can create course"}

    course = Course.objects.create(**data.dict())
    return {"message": "created"}


@api.patch("/courses/{course_id}")
def update_course(request, course_id: int, data: CourseSchema):
    course = get_object_or_404(Course, id=course_id)

    if request.user != course.instructor:
        return {"error": "Not owner"}

    for attr, value in data.dict().items():
        setattr(course, attr, value)

    course.save()
    return {"message": "updated"}


@api.delete("/courses/{course_id}")
def delete_course(request, course_id: int):
    if not is_admin(request.user):
        return {"error": "Only admin can delete"}

    course = get_object_or_404(Course, id=course_id)
    course.delete()
    return {"message": "deleted"}


# ================= ENROLLMENTS =================
@api.post("/enrollments")
def enroll(request, course_id: int):
    if not is_student(request.user):
        return {"error": "Only student can enroll"}

    Enrollment.objects.create(
        student=request.user,
        course_id=course_id
    )
    return {"message": "enrolled"}


@api.get("/enrollments/my-courses")
def my_courses(request):
    return Enrollment.objects.filter(student=request.user)


@api.post("/enrollments/{enroll_id}/progress")
def mark_progress(request, enroll_id: int, lesson_id: int):
    Progress.objects.create(
        student=request.user,
        lesson_id=lesson_id,
        completed=True
    )
    return {"message": "progress updated"}