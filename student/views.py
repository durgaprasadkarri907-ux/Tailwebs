from django.shortcuts import render,redirect,get_object_or_404
from django.utils import timezone
from datetime import timedelta
from student.utils import *
from student.models import *

## Registration of the user

def user_register(request):
    if request.method=='POST':
        u=request.POST.get('username')
        p=request.POST.get('password')

        if Teacher.objects.filter(username=u).exists():  # checking for the existed username if the username was existed -- redirecting him  again to the registration page
            return render(request,'user_register.html',{'message':'username already exists','username':u})
        
        salt=salt_genration()
        hash_pw=hashed_password(p,salt)
        obj=Teacher.objects.create(username=u,password_hashed=hash_pw,salt=salt) # if user name is unique stored in the Teacher model along with salt and hashed password and redirecting to login page
        return render(request,'user_register.html',{'message':'registration sucessful'})
    return render(request,'user_register.html')

def password_verify(password,password_hashed,salt): # utility function for password vefication. if the hashed password matches to the stored hashed password returns True Else False
    return hashed_password(password,salt)==password_hashed

## login logic
def user_login(request):
    if request.method=='POST':
        u=request.POST.get('username')
        p=request.POST.get('password')
        print(u,p)
        try:
            obj=Teacher.objects.get(username=u) # getting teacher object from the Techers table if the username is not existed returns login form
        except Teacher.DoesNotExist:
            return render(request,'user_login.html',{'message':'invalid username or password'})
        
        if password_verify(p,obj.password_hashed,obj.salt): # password verfication is being done with help of password_verify helper function which returns boolean value if True token is generated
            token=session_token_genreation()
            expiry_time=timezone.now()+timedelta(hours=1)
            Session.objects.create(teacher=obj,token=token,expires_at=expiry_time) ## the genated token, expiry time is stored into Sessions model with teacher object 
            response=redirect('teacher:home')
            response.set_cookie('session_token',token,httponly=True,secure=False) # manually setting cookie and protecting from XSS attacks by making httponly True
            return response
        else:
            return render(request,'user_login.html',{'message':'invalid credientails'})
    return render(request,'user_login.html')


def teacher_logged_in(request):
    token= request.COOKIES.get('session_token') ## getting token from the request.COOKIES
    if not token:          # if there is no token reeutns None
        return None
    
    try:
        obj=Session.objects.get(token=token) # if token is there in request but not matched in DB returns None
    except Session.DoesNotExist:
        return None
    
    if obj.expires_at < timezone.now(): #if token expiry time is less than the current time
        obj.delete()                    # delete the token 
        return None                     # then return None
    
    return obj.teacher                 # if token is found in http request and matched with DB return teacher object

## home view
def home(request):
    teacher=teacher_logged_in(request)  #getting teacher object by teacher_logged_in function
    if not teacher:                     # if the function retutns None redirect to the login page
        return redirect('teacher:login')
    
    lso=Student.objects.all()           # fectching all the student objects from the Student model
    return render(request,'home.html',{'teacher':teacher,'lso':lso})
    
## logout logic
def user_logout(request):
    token=request.COOKIES.get('session_token')      # getting token from the request.COOKIES
    if token:
        Session.objects.filter(token=token).delete() #deleting the object from Session model

    response=redirect('teacher:login')
    response.delete_cookie('session_token') 
    return response

## inline marks updation
def updated_marks(request,pk):
    teacher=teacher_logged_in(request)   ## getting teacher object whith teacher_logged_in function
    if not teacher:
        return redirect('teacher:login')
    
    if request.method=='POST':
        obj= get_object_or_404(Student,pk=pk)
        
        try:
            new_marks=int(request.POST.get('marks'))  ## getting the new marks from the inline update form
        except (ValueError,TypeError):
            return redirect('teacher:home')
        
        
        if new_marks<0 or new_marks>100:      # validating marks should be negative or should not be more than 100
            return redirect('teacher:home')
        

        old_marks=obj.marks  # collectng marks from DB
        obj.marks=new_marks  # assigning updated marks to object
        obj.save()           # saving the object

        Auditlog.objects.create(teacher=teacher,student=obj,old_marks=old_marks,new_marks=new_marks) # saving the changes int Auditlog model along with teacher, student object and old marks and updated marks

        return redirect('teacher:home')
    

## inline student delete
def delete_student(request,pk):
    teacher=teacher_logged_in(request)   # getting teacher object
    if not teacher:
        return redirect('teacher:login')
    if request.method=='POST':
        obj=get_object_or_404(Student,pk=pk) #getting student object and deleteing the student object
        obj.delete()
        return redirect('teacher:home')
    
##utility function for total marks
def calculate_new_marks(old_marks,new_marks):
    total=old_marks+new_marks
    return total

## adding new student
def add_student(request):
    teacher=teacher_logged_in(request) #getting teacher object
    if not teacher:
        return redirect('teacher:login')
    if request.method=='POST':
        n=request.POST.get('name')      #collecting name and subject from form
        s=request.POST.get('subject')

        try:
            m=int(request.POST.get('marks'))  #collecting marks from form
        except(ValueError,TypeError):
            return redirect('teacher:home')
        
        if m<0 or m>100:                       #validating marks
            return redirect('teacher:home')
        
        ex_obj=Student.objects.filter(name=n,subject=s).first() # collecting object by using student and subject
        if ex_obj:                                               # if object is present calling the utility function for total marks
            new_tot=calculate_new_marks(ex_obj.marks,m)
            if new_tot>100:                                            # if total marks crossing 100 redirecting to home page
                return redirect('teacher:home')
            ex_obj.marks=new_tot                              #if total marks are lessthan 100 updating to the object
            ex_obj.save()
        else:
            Student.objects.create(name=n,subject=s,marks=m) ## if student is not existed creating new object
        return redirect('teacher:home')
    
    return redirect('teacher:home')
