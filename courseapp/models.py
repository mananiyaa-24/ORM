from django.db import models

class CourseRegistration(models.Model):
    reg_id = models.AutoField(primary_key=True)
    student_name = models.CharField(max_length=100)
    student_email = models.EmailField()
    course_name = models.CharField(max_length=100)
    course_duration = models.CharField(max_length=50)
    registration_date = models.DateField()
    fees_paid = models.IntegerField()

    def __str__(self):
        return self.student_name
