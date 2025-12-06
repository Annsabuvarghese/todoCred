from django.shortcuts import render,redirect
from .models import Add_Task


def home(request):
    if request.method == 'POST' :                   
        task = request.POST.get('task')             
        Add_Task.objects.create(task=task)
        return redirect('home')
    
    #Retrieve part

    tasks = Add_Task.objects.all()  #fetch all records from member table

    #Render the form.html page and send the list of members to display in table
    return render(request, 'home.html', {'tasks': tasks})

def update_task(request, id):
    i = Add_Task.objects.get(id=id)
    if request.method == 'POST' :
        i.task = request.POST.get('task')
        i.save()
        return redirect('home')
    return render(request,'update.html',{'i': i})


def delete_task(request, id):
    i = Add_Task.objects.get(id=id)
    i.delete()
    return redirect('home')

def strike(text):
    return ''.join(char + '\u0336' for char in text)
    
def strike_task(request,id):
    i = Add_Task.objects.get(id=id)
    i.task = strike(i.task)
    i.save()
    return redirect('home')