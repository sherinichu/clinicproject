from django.core.files.storage import FileSystemStorage
from django.shortcuts import render
from doctor.models import Doctor
from login.models import Login
def dpost(request):
    if request.method == 'POST':
        ob=Doctor()
        ob.name=request.POST.get('name')
        ob.age = request.POST.get('age')
        ob.qualification = request.POST.get('qualification')
        ob.department = request.POST.get('dpt')
        myfile=request.FILES['img']
        fs=FileSystemStorage()
        filename=fs.save(myfile.name,myfile)
        ob.photo=myfile.name
        ob.save()

        op=Login()
        op.username=request.POST.get('name')
        op.password=request.POST.get('psw')
        op.type='doctor'
        op.u_id=ob.d_id
        op.save()
    return render(request,"doctor/docpos.html")
def dview(request):
    obj=Doctor.objects.all()
    context={
        'objval':obj
    }
    return render(request,'doctor/dview.html',context)

# Create your views here.
