from django.shortcuts import render, redirect
from django.http import JsonResponse, HttpResponse

from django.utils import timezone

from .models import *

import pandas as pd



def login_page(request):

    if request.method == "POST":

        mobile = request.POST.get(
            "mobile"
        )

        password = request.POST.get(
            "password"
        )

        employee = Employee.objects.filter(

            mobile=mobile,
            password=password

        ).first()


        if employee:

            request.session[
                "employee_id"
            ] = employee.id

            return redirect(
                "/dashboard/"
            )

        else:

            return render(

                request,

                "login.html",

                {

                    "error":

                    "Invalid Mobile or Password"

                }

            )


    return render(

        request,

        "login.html"

    )




def dashboard(request):

    employee_id = request.session.get(
        "employee_id"
    )

    if not employee_id:

        return redirect("/")


    employee = Employee.objects.filter(
        id=employee_id
    ).first()


    today = timezone.now().date()


    checkin = Attendance.objects.filter(

        employee=employee,
        attendance_type="checkin",
        date_time__date=today

    ).first()


    checkout = Attendance.objects.filter(

        employee=employee,
        attendance_type="checkout",
        date_time__date=today

    ).last()


    return render(

        request,

        "dashboard.html",

        {

            "employee": employee,

            "checkin": checkin,

            "checkout": checkout,

            "working_hours":
            "0 Hours"

        }

    )




def save_attendance(request):

    if request.method == "POST":

        employee_id = request.session.get(
            "employee_id"
        )

        employee = Employee.objects.get(
            id=employee_id
        )

        photo = request.FILES.get(
            "photo"
        )

        attendance_type = request.POST.get(
            "type"
        )

        latitude = request.POST.get(
            "latitude"
        )

        longitude = request.POST.get(
            "longitude"
        )


        Attendance.objects.create(

            employee=employee,

            attendance_type=
            attendance_type,

            photo=photo,

            latitude=latitude,

            longitude=longitude

        )


        return JsonResponse({

            "message":
            "Attendance Saved Successfully"

        })


    return JsonResponse({

        "message":
        "Invalid Request"

    })




def history(request):

    employee_id = request.session.get(
        "employee_id"
    )

    employee = Employee.objects.get(
        id=employee_id
    )

    records = Attendance.objects.filter(

        employee=employee

    ).order_by("-id")


    return render(

        request,

        "history.html",

        {

            "records":
            records

        }

    )




def profile(request):

    employee_id = request.session.get(
        "employee_id"
    )

    employee = Employee.objects.get(
        id=employee_id
    )


    if request.method == "POST":

        employee.name = request.POST.get(
            "name"
        )

        employee.email = request.POST.get(
            "email"
        )

        employee.dob = request.POST.get(
            "dob"
        )

        employee.aadhar_number = request.POST.get(
            "aadhar"
        )

        employee.bank_name = request.POST.get(
            "bank_name"
        )

        employee.bank_account_number = request.POST.get(
            "bank_account"
        )

        employee.ifsc_code = request.POST.get(
            "ifsc"
        )

        employee.address = request.POST.get(
            "address"
        )

        if request.FILES.get("photo"):

            employee.photo = request.FILES.get(
                "photo"
            )

        employee.save()

        return redirect(
            "/profile/"
        )


    return render(

        request,

        "profile.html",

        {

            "employee":
            employee

        }

    )




def logout_user(request):

    request.session.flush()

    return redirect("/")




def holidays(request):

    holidays = Holiday.objects.all()

    return render(

        request,

        "holidays.html",

        {

            "holidays":
            holidays

        }

    )




def admin_dashboard(request):

    total_employees = Employee.objects.count()

    today = timezone.now().date()


    present_today = Attendance.objects.filter(

        attendance_type="checkin",
        date_time__date=today

    ).count()


    absent_today = (
        total_employees
        -
        present_today
    )


    return render(

        request,

        "admin_dashboard.html",

        {

            "total_employees":
            total_employees,

            "present_today":
            present_today,

            "absent_today":
            absent_today,

            "late_today":
            0

        }

    )




def monthly_report(request):

    employees = Employee.objects.all()

    data = []

    for employee in employees:

        present_days = Attendance.objects.filter(

            employee=employee,
            attendance_type="checkin"

        ).count()


        data.append({

            "name":
            employee.name,

            "present_days":
            present_days,

            "late_days":
            0

        })


    return render(

        request,

        "monthly_report.html",

        {

            "employees":
            data

        }

    )




def download_excel(request):

    attendance = Attendance.objects.all()

    data = []

    for i in attendance:

        data.append({

            "Employee":
            i.employee.name,

            "Type":
            i.attendance_type,

            "Date":
            str(i.date_time)

        })


    df = pd.DataFrame(data)

    response = HttpResponse(

        content_type=
        'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'

    )

    response['Content-Disposition'] = (

        'attachment; filename=attendance.xlsx'

    )

    df.to_excel(

        response,

        index=False

    )

    return response