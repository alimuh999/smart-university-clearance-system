from django.shortcuts import render, redirect

def login_page(request):
    if request.method == "POST":
        roll = request.POST.get("roll")
        password = request.POST.get("password")

        # demo login (baad me database se replace hoga)
        if roll == "admin" and password == "123":
            return redirect('dashboard')
        else:
            return render(request, 'students/login.html', {'error': 'Invalid login'})

    return render(request, 'students/login.html')


def dashboard(request):
    return render(request, 'students/dashboard.html')