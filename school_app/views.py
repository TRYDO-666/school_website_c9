from django.shortcuts import render



def home(request):
    students = ["Akash", "Nikhil", "Gayatri", "Govind"]
    return render(request, "Home_page.html", {"students": students})

def show_result(request, name):
   
    result = "Passed with A grade"
    return render(request, "result.html", {"name": name, "result": result})
