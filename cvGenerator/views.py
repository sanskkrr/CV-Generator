from django.shortcuts import redirect, render
from .models import profiles
import pdfkit 
from django.http import HttpResponse
from django.template import loader
import io
def accept(request):
    if request.method == "POST" :

        name = request.POST.get("name","")
        email = request.POST.get("email","")
        phone = request.POST.get("phone","")
        summary = request.POST.get("summary","")
        degree = request.POST.get("degree","")
        school = request.POST.get("school","")
        university = request.POST.get("university","")
        previous_work = request.POST.get("previous_work","")
        skills = request.POST.get("skills","")
        profile = profiles(name = name, email=email , phone = phone , 
                           summary=summary ,degree = degree , school = school , 
                           university = university , previous_work= previous_work , 
                           skills=skills)
        profile.save()

    return render (request , 'cvGenerator/accept.html')


def resume(request,id):
    user_profile = profiles.objects.get(pk=id)
    template = loader.get_template('cvGenerator/resume.html')
    html = template.render({'user_profile':user_profile})
    options = {
        'page-size': 'Letter',
        'encoding': "UTF-8",
    }
    pdf = pdfkit.from_string(html, False,options)
    response = HttpResponse(pdf, content_type = 'application/pdf')
    response['Content-Disposition'] = 'attachment'
    filename="resume.pdf"
    return response

def list(request):
    profiles_list = profiles.objects.all()
    return render(request, 'cvGenerator/list.html', {
        'profiles': profiles_list
    })

def delete(request, id):
    profile = profiles.objects.get(pk=id)
    profile.delete()
    return redirect('list')