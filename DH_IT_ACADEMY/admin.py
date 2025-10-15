from django.contrib import admin
from . models import Account, Course , Booking ,Feedback

# Register your models here.

admin.site.register(Account)
admin.site.register(Course)
admin.site.register(Booking)
admin.site.register(Feedback)
