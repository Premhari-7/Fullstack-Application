from django.shortcuts import render
from django.http import HttpResponse,JsonResponse
import json
from .models import RegisterForm
from .models import FileUpload
from django.views.decorators.csrf import csrf_exempt
def showdata(request):
 return HttpResponse("<h1> HELLO DUDE </h1>")
 
@csrf_exempt
def registerdata(request):

    if request.method=='POST':
        data=json.loads(request.body.decode("utf-8"))
        firstname=data.get("firstname")
        lastname=data.get("lastname")
        email=data.get("email")
        password=data.get("password")
        confirmpassword=data.get("confirmpassword")
        registernumber=data.get("registernumber")
        phone=data.get("phone")
        address=data.get("address")

        RegisterForm.objects.create(
            firstname=firstname,
            lastname=lastname,
            email=email,
            password=password,
            confirmpassword=confirmpassword,
            registernumber=registernumber,
            phone=phone,
            address=address
        )
    return JsonResponse({"Message":"Register Successfully"})
    return JsonResponse({"error":"Only post method is allow"})

@csrf_exempt
def login(request):

    if request.method=="POST":
        data=json.loads(request.body.decode("utf-8"))
        email=data.get("email")
        password=data.get("password")

        user =RegisterForm.objects.filter(email=email, password=password)

        if user:
            return JsonResponse({"message":"Login Successfully"})
        else:
            return JsonResponse({"error":"Invalid email/password"})    
        
    return JsonResponse({"error":"Ony post method is allow"})

@csrf_exempt
def fileupload(request): 

    if request.method=="POST":
        email=request.POST.get("email")
        queries=request.POST.get("queries")
        documentation=request.FILES.get("documentation")
        image=request.FILES.get("image")
        medialink=request.POST.get("medialink")

        FileUpload.objects.create(
            email=email,
            queries=queries,
            documentation=documentation,
            image=image,
            medialink= medialink
        )
        return JsonResponse({"Message":"Register Successfully"})
    return JsonResponse({"error":"Only post method allow"})     

    

@csrf_exempt
def getalldatas(request):
    if request.method=="GET":
       users= RegisterForm.objects.all()
       data=[]
       for users in users:
        data.append({
            "firstname":users.firstname,
            "lastname":users.lastname,
            "email":users.email,
            "password":users.password,
            "confirmpassword":users.confirmpassword,
            "registernumber":users.registernumber,
            "phoneno":users.phone,
            "address":users.address
        })
       print(users)


    return JsonResponse({"data":data})
    return JsonResponse({"error":"only get method allow"})

@csrf_exempt
def deletedata(request):
 if request.method=="DELETE":
    data=json.loads(request.body.decode("utf-8"))
    email=data.get("email")
    users= RegisterForm.objects.filter(email=email)
    if users.exists():
       users.delete()
       return JsonResponse({"Message":"user removed successfully"})
    else:
       return JsonResponse({"error":"Not found"})
 return JsonResponse({"error":"only delete method allow"})


@csrf_exempt
def updateuser(request):
    if request.method=="PUT":
     data=json.loads(request.body.decode("utf-8"))   
     email=data.get("email")
     RegisterForm.objects.filter(email=email).update(
     firstname=data.get("firstname"),
     lastname=data.get("lastname"),
     password=data.get("password"),
     confirmpassword=data.get("confirmpassword"),
     registernumber=data.get("registernumber"),
     phone=data.get("phone"),
     address=data.get("address")
     )
    return JsonResponse({"message":"update successfully"})
    return JsonResponse({"error":"only put method allow"})    
     