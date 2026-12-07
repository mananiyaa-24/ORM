from django.db import models

class CourseRegistration(models.Model):
    reg_id = models.AutoField(primary_key=True)  # PRIMARY KEY
    student_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    course_name = models.CharField(max_length=100)
    department = models.CharField(max_length=100)
    year = models.IntegerField()

    def __str__(self):
        return f"{self.reg_id} - {self.student_name}"