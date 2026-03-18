"""
URL configuration for Workershub project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.urls import path
from myapp import views

urlpatterns = [
    path('login_get/',views.login_get),
    path('login_post/',views.login_post),
    path('logout/',views.logout_view),

    path('adminhome/',views.adminhome),
    path('addservice_get/',views.addservice_get),
    path('addservice_post/',views.addservice_post),
    path('viewservice/',views.viewservice),
    path('editservice_get/<id>',views.editservice_get),
    path('editservice_post/',views.editservice_post),
    path('deleteservices/<id>',views.deleteservices),
    path('adddeliveryagent_get/',views.adddeliveryagent_get),
    path('adddeliveryagent_post/',views.adddeliveryagent_post),
    path('viewdeliveryagent/',views.viewdeliveryagent),
    path('editdeliveryagent_get/<id>',views.editdeliveryagent_get),
    path('editdeliveryagent_post/',views.editdeliveryagent_post),
    path('deletedeliveryagent/<id>',views.deletedeliveryagent),

    path('viewbooking/',views.viewbooking),
    path('acceptbooking/<id>',views.acceptbooking),
    path('rejectbooking/<id>',views.rejectbooking),
    path('viewaacceptbooking/',views.viewaacceptbooking),
    path('viewrejectbooking/',views.viewrejectbooking),
    path('assigndeliveryagent_get/<id>',views.assigndeliveryagent_get),
    path('assigndeliveryagent_post/',views.assigndeliveryagent_post),

    path('viewcomplaint/',views.viewcomplaint),
    path('sendreply_get/<id>',views.sendreply_get),
    path('sendreply_post/',views.sendreply_post),
    path('viewreview/',views.viewreview),
    path('changepassword_get/',views.changepassword_get),
    path('changepassword_post/',views.changepassword_post),








    # ========================================================================
    path('user_register/', views.user_register),
    path('user_login/',views.user_login),
    path('updatelocation/',views.updatelocation),
    path('user_view_profile', views.user_view_profile),
    path('user_edit_profile', views.user_edit_profile),
    path('view_services', views.view_services),
    path('book_service', views.book_service),
    path('view_payment', views.view_payment),
    path('view_my_bookings', views.view_my_bookings),
path('get_agent_location', views.get_agent_location),
    path('send_complaint', views.send_complaint),
    path('view_my_complaints', views.view_my_complaints),
    path('view_delivery_agents', views.view_delivery_agents),
    path('send_review', views.send_review),
    path('view_my_reviews', views.view_my_reviews),
    path('adminindex/',views.adminindex),

    path('deliveryagent_view_profile/', views.deliveryagent_view_profile),
    path('deliveryagent_assigned_bookings/',views.deliveryagent_assigned_bookings),
    path('deliveryagent_update_status/',views.deliveryagent_update_status),
    path('fluttchangepassword/',views.fluttchangepassword),
    path('calculate_payment/',views.calculate_payment),
    path('update_payment_status/',views.update_payment_status),
    path('forgot_password/',views.forgot_password),




]
