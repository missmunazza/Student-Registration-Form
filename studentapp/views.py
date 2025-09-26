from django.shortcuts import render, redirect
from django.http import HttpResponse

def register_student(request):
    context = {"error": None}
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        age = request.POST.get("age")

        # Validation
        if not name or not email or not age:
            context["error"] = "All fields are required."
            return render(request, "register.html", context)

        try:
            age = int(age)
            if age <= 0:
                context["error"] = "Age must be a positive number."
                return render(request, "register.html", context)
        except ValueError:
            context["error"] = "Invalid age entered."
            return render(request, "register.html", context)

        # Print in console
        print("New Student Registered:")
        print("Name:", name)
        print("Email:", email)
        print("Age:", age)

        # Redirect to success page
        return redirect("success")

    return render(request, "register.html", context)


def success(request):
    return render(request, "success.html")
