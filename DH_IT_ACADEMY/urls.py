from django.urls import path
from . import views

urlpatterns = [
    #Mainpage with no user
    path('',views.mainpage,name="mainpage"),
    path('about',views.about,name="about"),
    path('courses',views.courses,name="courses"),

    path('login/',views.login,name="login"),
    path('login/signup',views.signup,name="signup"),


    #Pages after Login
    path('LogedMain',views.LogedMain,name="LogedMain"),

    path('profile/',views.profile,name="profile"),
    path('profile/update_profile',views.update_profile,name="update_profile"),
    path('profile/logout',views.logout,name="logout"),
    path('profile/delete_account',views.delete_account,name="delete_account"),

    path('Logedabout',views.Logedabout,name="Logedabout"),
    path('LogedCourses',views.LogedCourses,name="LogedCourses"),


    path('LogedBooking/',views.LogedBooking,name="LogedBooking"),
    path('LogedBooking/new_booking',views.new_booking,name="new_booking"),
    path('LogedBooking/update_booking/<str:CourseID>',views.update_booking,name="update_booking"),
    path('LogedBooking/delete_booking/<str:CourseID>',views.delete_booking,name="delete_booking"),

    path('LogedBooking/feedback/<str:CourseID>',views.feedback,name="feedback"),

]