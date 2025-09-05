from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import ContactForm, Feedback, JobApplication





def contact_views(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        message = request.POST.get('message')
        form = ContactForm(
        username=username, 
        email=email, 
        message=message,
        )
       
        form.save()
        return render(request, 'success.html')
    else:
        form = ContactForm()
        return render(request, 'contact_form.html', {'form': form})



def feedback_form(request):
    if request.method == 'POST':             
        username = request.POST.get('username')
        email = request.POST.get('email')
        department=request.POST.get('department')
        message = request.POST.get('message')
        online_status =request.POST.get('online_status')
            # Save to the database
        ab = Feedback.objects.create(
            username=username, 
            email=email, 
            department=department, 
            message=message,
            online_status=online_status)
                
        ab.save() 
        return render(request,'success1.html')                         
    else:
         return render(request,'feedback_form.html')

def display_details(request):

    data=Feedback.objects.all()
    return render(request,'displaydata.html',{'data':data})
  
def apply_form(request):
    if request.method == 'POST':
       
        username = request.POST.get('username')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        experience = request.POST.get('experience')
        message = request.POST.get('message')

            # Save to the database
        jobapplyform = JobApplication(
        
        username=username,
        email=email,
        phone=phone,
        experience=experience,
        message=message
        
        )
            
        jobapplyform.save()
        
        return render(request,'success3.html')  # Redirect to a success page
    else:
      return render(request, 'applyform.html')
  
def display_application_data(request):
    applications = JobApplication.objects.all()
    return render(request, 'application_data.html', {'applications': applications})

def index(request):
    return render(request,'index.html')

def home(request):
    return render(request,'home.html')

def current(request):
    return render(request,'current.html')


def SDdescription(request):
    return render(request,'SDdescription.html')

def FDdescription(request):
    return render(request,'FDdescription.html')

def jdescription(request):
    return render(request,'jdescription.html')

def FSDdescription(request):
    return render(request,'FSDdescription.html')


def rjdescription(request):
    return render(request,'rjdescription.html')

def pydescription(request):
    return render(request,'pydescription.html')

def galleryphoto(request):
    return render(request,'galleryphoto.html')

def event(request):
    return render(request,'event.html')

def feedbackform(request):
    return render(request,'feedback form.html')

def contactus(request):
    return render(request,'contactus.html')




