from django.shortcuts import render,redirect
from django.http import HttpResponse
from  . import forms,models

# Create your views here.
def message(request):
    return HttpResponse("Hello World")
def home(request):
    return render(request,'home.html')

def create_event(request):
    eventForm = forms.EventForm()
    if request.method =='POST':
       eventForm = forms.EventForm(request.POST,request.FILES)
       if eventForm.is_valid():
          event = eventForm.save(commit=False)
          event.save()
          return redirect('view_event')
    else:
        eventform = forms.EventForm()
    return render(request,'create_event.html',{'events':eventForm})


def view_events(request):
    events = models.Event.objects.all()
    return render(request,'view_events.html',{'events':events})

# def view_events(request):
#     events = models.Event.objects.all()
#     return render(request,'view_events.html',{'events':events})
def edit_event_view(request,pk):
    events = models.Event.objects.get(id=pk)
    if request.method =='POST':
        eventForm = forms.EventForm(request.POST,request.FILES,instance=events)
        if eventForm.is_valid():
            eventForm.save()
            return redirect('view_event')
    else:
        eventForm =forms.EventForm(instance=events)
    return render(request,'edit_event.html',{'eventForm':eventForm})
    
def delete_event_view(request,pk):
    event = models.Event.objects.get(id=pk)
    event.delete()
    return redirect('view_event')
          