
from django.db import models
from datetime import date


# Create your models here.

class Account(models.Model):
    username = models.CharField(max_length=20)
    password = models.CharField(max_length=15,)
    email = models.EmailField(primary_key=True)
    fullName = models.TextField()
    phoneNo = models.CharField(max_length=12)

class Course(models.Model):
    CourseID = models.CharField(max_length=6, primary_key= True)
    CourseName = models.TextField()
    MaxSlot = models.IntegerField()
    totalModule = models.IntegerField()
    description = models.TextField()


class Booking(models.Model):
    CourseID = models.ForeignKey(Course, on_delete=models.CASCADE)
    email = models.ForeignKey(Account, on_delete=models.CASCADE)
    dateBooked = models.DateField(default=date.today)
    startBooked = models.DateField()
    status = models.CharField(max_length=10, default='Pending')
    

    
class Feedback(models.Model):
    BookingID = models.ForeignKey(Booking, on_delete=models.CASCADE)
    CourseID = models.ForeignKey(Course, on_delete=models.CASCADE)
    email = models.ForeignKey(Account, on_delete=models.CASCADE)
    UserInput = models.CharField(max_length=150)
    Rating = models.IntegerField()

