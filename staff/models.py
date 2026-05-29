from django.db import models


class Outlet(models.Model):

    name = models.CharField(
        max_length=100
    )

    def __str__(self):

        return self.name



class Employee(models.Model):

    outlet = models.ForeignKey(

        Outlet,

        on_delete=models.SET_NULL,

        null=True,
        blank=True

    )

    name = models.CharField(
        max_length=100
    )

    mobile = models.CharField(

        max_length=20,

        unique=True

    )

    password = models.CharField(
        max_length=100,
        default="1234"
    )

    email = models.EmailField(
        null=True,
        blank=True
    )

    dob = models.DateField(
        null=True,
        blank=True
    )

    aadhar_number = models.CharField(
        max_length=50,
        null=True,
        blank=True
    )

    bank_name = models.CharField(
        max_length=100,
        null=True,
        blank=True
    )

    bank_account_number = models.CharField(
        max_length=100,
        null=True,
        blank=True
    )

    ifsc_code = models.CharField(
        max_length=50,
        null=True,
        blank=True
    )

    address = models.TextField(
        null=True,
        blank=True
    )

    photo = models.ImageField(

        upload_to="profile_photos/",

        null=True,
        blank=True

    )

    def __str__(self):

        return self.name




class Attendance(models.Model):

    employee = models.ForeignKey(

        Employee,

        on_delete=models.CASCADE

    )

    attendance_type = models.CharField(

        max_length=20,

        default="checkin"

    )

    photo = models.ImageField(

        upload_to="attendance_photos/",

        null=True,
        blank=True

    )

    latitude = models.CharField(

        max_length=100,

        null=True,
        blank=True

    )

    longitude = models.CharField(

        max_length=100,

        null=True,
        blank=True

    )

    late_mark = models.BooleanField(
        default=False
    )

    date_time = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):

        return self.employee.name




class Holiday(models.Model):

    title = models.CharField(
        max_length=100
    )

    holiday_date = models.DateField()

    def __str__(self):

        return self.title