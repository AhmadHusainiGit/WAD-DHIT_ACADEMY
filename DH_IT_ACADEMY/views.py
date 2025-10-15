from django.shortcuts import render
from django.http import HttpResponseRedirect
from django.urls import reverse
from DH_IT_ACADEMY.models import Account, Course, Booking, Feedback
from django.shortcuts import redirect
from datetime import date

# Create your views here.

def mainpage(request):
    return render (request, 'mainpage.html')

def courses(request):
    all_course=Course.objects.all().values()

    dict={
            'all_course':all_course,
        }

    return render (request, 'courses.html', dict)

def about(request):
    return render (request, 'about.html')

def login(request):

    if request.method =='POST':
         
        s_email=request.POST.get('email')
        s_password=request.POST.get('password')

        user = Account.objects.filter(email=s_email, password = s_password).first()

        if user:
            request.session['user_email'] = user.email
            request.user = user
            return redirect('LogedMain')
        
        else:
            return render(request, 'login.html', {'error': 'Invalid email or password'})
    
    return render (request, "login.html")

    

def logout(request):
    request.session.flush()  # Clear all session data
    return redirect('mainpage')
    

def signup (request):

    if request.method =='POST':
        a_email=request.POST['email']
        a_password=request.POST['password']
        a_username=request.POST['Username']
        a_fullName=request.POST['FullName']
        a_PhoneNo=request.POST['PhoneNo']
        
        find_data=Account.objects.filter(email=a_email).values()
          
        if find_data.count()==0:
            data=Account(email=a_email,password=a_password,username=a_username,fullName=a_fullName,phoneNo=a_PhoneNo)
            data.save()
            dict={
                'message2':"data save"
            }
        else:         
            dict={
                    'message2':"Account already exsis"
                } 
    else:
        dict={
            'message2':''
        }

    return render (request, "signup.html",dict)


#---------------------------------Loged Pages below here-------------------------------------------------------------------------------------------



#Profile page
def profile(request):
    s_email = request.session.get('user_email')

    if s_email:
        try:
            user = Account.objects.get(email=s_email)
            return render(request, 'profile.html', {'user': user})
        except Account.DoesNotExist:
            return redirect('login')  # Redirect to login if user does not exist
    else:
        return redirect('login')
    
    
def update_profile(request):
    s_email = request.session.get('user_email')
    user = Account.objects.get(email=s_email)

    if request.method == 'POST':
        new_username=request.POST['username']
        new_password=request.POST['password']
        new_fullName=request.POST['fullName']
        new_phoneNo=request.POST['phoneNo']

        user.username=new_username
        user.password=new_password
        user.fullName=new_fullName
        user.phoneNo=new_phoneNo

        user.save()
        
        return HttpResponseRedirect (reverse("profile"))

    dict={
            'user': user
        }

    return render(request, 'update_profile.html',dict)

def delete_account (request):
    s_email = request.session.get('user_email')
    
    user=Account.objects.get(email=s_email)
    user.delete()
    return HttpResponseRedirect (reverse("mainpage"))
    
#Main page
def LogedMain(request):
    s_email = request.session.get('user_email')
    user = Account.objects.get(email=s_email)
    

    return render(request, 'LogedMain.html', {'user': user})

#About page
def Logedabout(request):
    
    return render (request, "Logedabout.html",)

#Courses page
def LogedCourses(request):
    s_email = request.session.get('user_email')
    user = Account.objects.get(email=s_email)

    all_course=Course.objects.all().values()

    dict={
            'all_course':all_course,
            'user': user
        }
    
    return render (request, "LogedCourses.html",dict)

def LogedBooking(request):
    s_email = request.session.get('user_email')
    userBooking = Booking.objects.filter(email=s_email).select_related('CourseID','email')


    has_bookings = userBooking.exists()
    dict = {
        'userBooking': userBooking,
        'has_bookings': has_bookings
    }

    return render (request, "LogedBooking.html", dict)

def new_booking(request):
    all_course=Course.objects.all().values()
    s_email = request.session.get('user_email')
    user = Account.objects.get(email=s_email)
    
    if request.method =='POST':
        f_id=request.POST['c_course']
        f_Startdate=request.POST['date']

        find_data=Booking.objects.filter(CourseID=f_id).values()

        if find_data.count()==0:
            c_id=Course.objects.get(CourseID=f_id)
  
            data=Booking(CourseID=c_id, email=user,startBooked=f_Startdate)
            data.save()
            dict={
                'message':"data save",
                'all_course':all_course
            }

            return HttpResponseRedirect (reverse("LogedBooking"))
        
        else:         
            dict={
                    'message':"Course has already been booked!",
                    'all_course':all_course
                } 
    else: 
        dict={
            'all_course':all_course,
            'user': user
        }

    return render(request, "new_booking.html",dict)

def update_booking (request,CourseID):
    data=Course.objects.get(CourseID=CourseID)

    s_email = request.session.get('user_email')
    user = Account.objects.get(email=s_email)

    if request.method == 'POST':
        new_date=request.POST['date']
        
        userBooking=Booking.objects.get(CourseID=CourseID,email=s_email)
        userBooking.startBooked=new_date
        userBooking.save()

        return HttpResponseRedirect (reverse("LogedBooking"))

    dict={
            'data':data,
            'user': user
        }

    return render(request, "update_booking.html",dict)


def delete_booking (request,CourseID):
    s_email = request.session.get('user_email')
    
    userBooking=Booking.objects.get(CourseID=CourseID,email=s_email)
    userBooking.delete()
    return HttpResponseRedirect (reverse("LogedBooking"))

def feedback (request,CourseID):
    s_email = request.session.get('user_email')
    user = Account.objects.get(email=s_email)
    Coursedata = Course.objects.get(CourseID=CourseID)
    userbooked = Booking.objects.get(CourseID=CourseID,email=s_email)

    if request.method == 'POST':
        user_input=request.POST['UserInput']
        user_rating=request.POST['rating']

        find_feedback=Feedback.objects.filter(CourseID=CourseID,email=user).values()

        if find_feedback.count()==0:
            data=Feedback(BookingID=userbooked,CourseID=Coursedata, email=user,UserInput=user_input,Rating=user_rating)
            data.save()

            return HttpResponseRedirect (reverse("LogedBooking"))
        
        else:         
            data=Feedback.objects.get(CourseID=CourseID,email=s_email)
            data.UserInput=user_input
            data.Rating=user_rating
            data.save()

            return HttpResponseRedirect (reverse("LogedBooking"))
    dict={
        'data':Coursedata,
        'user': user
    }

    return render(request, "feedback.html",dict)
