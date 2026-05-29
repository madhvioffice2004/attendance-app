from django.contrib import admin
from django.urls import path

from staff import views

from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [

    path(
        'admin/',
        admin.site.urls
    ),

    path(
        '',
        views.login_page
    ),

    path(
        'dashboard/',
        views.dashboard
    ),

    path(
        'save_attendance/',
        views.save_attendance
    ),

    path(
        'history/',
        views.history
    ),

    path(
        'profile/',
        views.profile
    ),

    path(
        'logout/',
        views.logout_user
    ),

    path(
        'holidays/',
        views.holidays
    ),

    path(
        'admin-dashboard/',
        views.admin_dashboard
    ),

    path(
        'monthly-report/',
        views.monthly_report
    ),

    path(
        'download-excel/',
        views.download_excel
    ),

] + static(

    settings.MEDIA_URL,

    document_root=settings.MEDIA_ROOT

)