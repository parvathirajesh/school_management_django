from django.contrib.auth import logout,login,authenticate
from django.db.transaction import commit
from django.shortcuts import render,redirect
from django.views import View
# Create your views here.
from django.contrib import messages
from app1.forms import SignUp,LoginForm,SchoolForm

from app1.models import School,Student

from app1.forms import StudentForm


class Home(View):
    def get(self, request):
        return render(request, 'home.html')

class Login(View):
    def get(self, request):
        form_instance = LoginForm()
        context = {'form': form_instance}
        return render(request, 'login.html',context)
    def post(self,request):
        form_instance = LoginForm(request.POST)
        if form_instance.is_valid():
            data = form_instance.cleaned_data
            u = data['username']
            p = data['password']
            user = authenticate(username=u, password=p)
            if user and user.is_superuser == True:
                login(request, user)
                return redirect('Ahome')
            elif user:
                login(request, user)
                return redirect('Shome')
            else:
                messages.error(request, 'Username or password is incorrect')
                return redirect('Login')

class Register(View):
    def get(self, request):
        form_instance = SignUp()
        context = {'form': form_instance}
        return render(request, 'register.html',context)
    def post(self, request):
        form_instance = SignUp(request.POST)
        if form_instance.is_valid():
            form_instance.save()
        return redirect('Login')


class Logout(View):
    def get(self, request):
        logout(request)
        return redirect('Login')


class AdminHome(View):
    def get(self, request):
        return render(request, 'ahome.html')

class StudentHome(View):
    def get(self, request):
        return render(request, 'shome.html')

class AddSchool(View):
    def get(self, request):
        form_instance = SchoolForm()
        context = {'form': form_instance}
        return render(request, 'add.html',context)
    def post(self, request):
        form_instance = SchoolForm(request.POST)
        if form_instance.is_valid():
            form_instance.save()
        return redirect('View')

class ViewSchool(View):
    def get(self, request):
        s= School.objects.all()
        context = {'school': s}
        return render(request, 'view.html',context)

class Detail(View):
    def get(self, request,i):
        can_join = True #assuming the current user is not joined in any school
        is_student = False #assuming the user is not joined in that particular school
        s = School.objects.get(id=i)
        u=request.user
        try:
            st=Student.objects.get(user=u)
            can_join = False #the student had already joined in a school
            if st.school==s:
                is_student = True #the student have join in that particular school
        except:
            pass

        context = {'school': s,'can_join':can_join,'is_student':is_student}
        return render(request, 'detail.html',context)




class StudentJoin(View):
    def get(self, request,i):
        form_instance = StudentForm()
        context = {'form': form_instance}
        return render(request, 'studentjoin.html',context)

    def post(self, request,i):
        form_instance = StudentForm(request.POST)
        if form_instance.is_valid():
            student = form_instance.save(commit=False)
            u = request.user
            student.user = u
            s = School.objects.get(id=i)
            student.school = s
            student.save()
        return redirect('View')


class StudentLeave(View):
    def get(self, request):
        u=request.user
        st=Student.objects.get(user=u)
        st.delete()
        context = {'school': s}
        return render(request, 'detail.html',context)




