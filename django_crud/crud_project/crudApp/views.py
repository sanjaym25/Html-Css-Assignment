from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.contrib import messages
from .models import crud_datas

# Create your views here.
def home(request):
    user_data = crud_datas.objects.all()
    if user_data != '':
        return render(request,"home.html",{"datas":user_data})
    else:
        return render(request,"home.html")
def insertData(request):
    error = {"context":"Age Is Invalid"}
    if request.method == "POST":
        name = request.POST['name']
        age = request.POST['age']
        contact = request.POST['contact']
        address = request.POST['address']
        email = request.POST['email']
        if(name == "" or age == "" or contact == "" or address=="" or email==""):
            messages.error(request,"Please Fill All Fields !!")
            return redirect('home') 
        if age != "" and int(age)>100:
            messages.error(request,"Please Enter Valid Age")
            return redirect('home')
        if len(contact) != 10 :
            messages.error(request,"Phone Not Valid Please Enter (10 digit)")
            return redirect('home')

        #object create 
        my_data = crud_datas()
        my_data.Name = name
        my_data.Age = age
        my_data.Contact = contact
        my_data.Address = address
        my_data.Email = email
        my_data.save()
        user_data = crud_datas.objects.all()
        messages.success(request,"Register SuccessFully")
        return redirect('home')
    return render(request,"home.html",{"datas":user_data})
def updateData(request,id):
    obj_id = crud_datas.objects.get(id=id) # object(id)
    if request.method == "POST":
        name = request.POST['name']
        age = int(request.POST['age'])
        contact = request.POST['contact']
        address = request.POST['address']
        email = request.POST['email']
        # update Data using obj of id
        obj_id.Name = name
        obj_id.Age = age
        obj_id.Contact = contact
        obj_id.Address = address
        obj_id.Email = email
        obj_id.save()
        messages.success(request,"Update SuccessFully")
        return redirect("home")
    return render(request,"update.html",{"datas":obj_id})
def deleteData(request,id):
    obj_id = crud_datas.objects.get(id=id)# object(id)
    obj_id.delete()
    return redirect("home")



