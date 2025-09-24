from django.shortcuts import render
from patient.models import Patient
# Create your views here.
def post(request,idd):
    if request.method=='POST':
        ob=Patient()
        ob.name=request.POST.get('name')
        ob.address=request.POST.get('adrs')
        ob.phone=request.POST.get('phone')
        ob.d_id=idd
        ob.save()
    return render(request, 'patient/patient.html')
def pview(request):
    ff=request.session['u_id']
    obj=Patient.objects.filter(d_id=ff)
    context={
        'objv':obj
    }
    return render(request, 'patient/view.html',context)