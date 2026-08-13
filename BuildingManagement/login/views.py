from django.contrib.auth import authenticate, login as auth_login, logout
from django.contrib.auth.models import User
from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render, redirect

from .loginforms import Builderform, Clientform
from .models import Role_Model


# Create your views here.

def home1(request):
    # return HttpResponse("hello<br>"
    #                     "<a href='Builder_registration'> Builder Registration</a><br>"
    #                      "<a href='Client_registration'> Client Registration</a><br>"
    #                     "<a href='login'> Login</a><br>")
    return redirect(login)


def Builder_registration(request):
    context = {}
    frm = Builderform(request.POST or None)
    if frm.is_valid():

        # Create user in Auth_user table
        username = frm.cleaned_data['Username']
        password = frm.cleaned_data['Password']

        # Create Django User
        user = User.objects.create_user(
            username=username,
            password=password
        )

        # Save
        obj = frm.save(commit=False)
        obj.Login = user
        obj.save()

        Role_Model.objects.create(user_type='Builder', Login=user)

        return HttpResponseRedirect('/')
    context['form'] = frm
    return render(request, 'builderregistration.html', context)



def Client_registration(request):
     context = {}
     frm = Clientform(request.POST or None)
     if frm.is_valid():

         # Create user in Auth_user table
         username = frm.cleaned_data['Username']
         password = frm.cleaned_data['Password']

         # Create Django User
         user = User.objects.create_user(
             username=username,
             password=password
         )

         # Save
         obj = frm.save(commit=False)
         obj.Login = user
         obj.save()

         Role_Model.objects.create(user_type='Client', Login=user)

         return HttpResponseRedirect('/')
     context['form'] = frm
     return render(request, 'clientregistration.html', context)




def login(request):
    context = {}
    if request.method == "POST":
        uname = request.POST.get("Username")
        pd = request.POST.get("pwd")

        # Check if username and password are empty
        if not uname or not uname.strip():
            context['error_message'] = 'Please enter a valid username.'
            return render(request, 'login.html', context)

        if not pd or not pd.strip():
            context['error_message'] = 'Please enter a valid password.'
            return render(request, 'login.html', context)

        # Check if username exists
        user_exists = User.objects.filter(username=uname).exists()

        user_obj = authenticate(username=uname, password=pd)

        if user_obj is not None:
            auth_login(request, user_obj)
            user_id = user_obj.id

            if user_obj.is_superuser is True:
                return HttpResponseRedirect('/adminhome')

            role_obj = Role_Model.objects.get(Login=user_id)

            utype = role_obj.user_type

            if utype == 'Client':

                return HttpResponseRedirect('user/')

            elif utype == 'Builder':

                return HttpResponseRedirect('shopadmin/')

        else:
            # Provide specific error messages
            if not user_exists:
                context['error_message'] = 'Invalid Username. Please check and try again.'
            else:
                context['error_message'] = 'Invalid Password. Please check and try again.'

    return render(request, 'login.html', context)



def logout_view(request):
    logout(request)
    return HttpResponseRedirect('/') # Redirect to the homepage or any other desired page