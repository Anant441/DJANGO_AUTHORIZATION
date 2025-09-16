from django.shortcuts import render,HttpResponse

def index(request):
    context={
        "variable1":"This is sent",
        "variable2":"This was sent"
    }
    return render(request, 'index.html',context)

    # return HttpResponse('This is homepage')

def about(request):
    # return HttpResponse('This is about page')
    return render(request, 'about.html')

def contacts(request):
    # return HttpResponse('This is contacts page')
    return render(request, 'contacts.html')

def services(request):
    # return HttpResponse('This is services page')
    return render(request, 'services.html')

# Create your views here.
