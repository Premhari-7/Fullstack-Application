from django.urls import path
from . import views
urlpatterns=[
    #Hello dude
    path("register/",views.showdata),
    #register
    path("data/",views.registerdata),
    #login check
    path("login/",views.login),
    #file upload move to form data in post man
    path("file/",views.fileupload),
    #get all registered data
    path("get/",views.getalldatas),
    #delete email in RegisterForm
    path("del/",views.deletedata),
    #update data without alter email
    path("update/",views.updateuser)
]