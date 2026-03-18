import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from random import randint

from django.contrib import messages
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.hashers import make_password
from django.http import JsonResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.csrf import csrf_exempt

from myapp.models import *
from django.contrib.auth.models import User, Group


# Create your views here.


def login_get(request):
    return render(request,'login.html')

def login_post(request):
    username=request.POST['username']
    password=request.POST['password']

    u=authenticate(request,username=username,password=password)

    if u is not None:
        login(request,u)

        if u.groups.filter(name='admin').exists():

            return redirect('/myapp/adminhome/')

        else:
            return redirect('/myapp/login_get/')

    return redirect('/myapp/login_get/')

def logout_view(request):
    logout(request)
    return redirect('/myapp/login_get/')





def adminhome(request):
    return render(request,'adminhome.html')


def addservice_get(request):
    return render(request,'addservice.html')

def addservice_post(request):
    service_name=request.POST['service_name']
    description=request.POST['description']
    price=request.POST['price']

    i=Service()
    i.service_name=service_name
    i.description=description
    i.price=price
    i.save()
    return redirect('/myapp/viewservice/')

def viewservice(request):
    i=Service.objects.all()
    return render(request,'viewservice.html',{'data':i})

def editservice_get(request,id):
    i=Service.objects.get(id=id)
    return render(request,'editservice.html',{'data':i})

def editservice_post(request):
    service_name = request.POST['service_name']
    description = request.POST['description']
    price = request.POST['price']
    id=request.POST['id']

    i = Service.objects.get(id=id)
    i.service_name = service_name
    i.description = description
    i.price = price
    i.save()
    return redirect('/myapp/viewservice/')

def deleteservices(request,id):
    i=Service.objects.get(id=id)
    i.delete()
    return redirect('/myapp/viewservice/')


def adddeliveryagent_get(request):
    return render(request,'adddeliveryagent.html')

def adddeliveryagent_post(request):
    name=request.POST['name']
    phone=request.POST['phone']
    email = request.POST['email']
    vehicle_number=request.POST['vehicle_number']
    password=randint(10000,99999)


    if User.objects.filter(username=email).exists():
        return render(request, 'adddeliveryagent.html', {'message': 'email already exists'})

    # Create user
    u = User.objects.create_user(username=email,password=str(password),email=email)
    u.groups.add(Group.objects.get(name='deliveryagent'))
    u.save()

    i=DeliveryAgent()
    i.name=name
    i.email=email
    i.phone=phone
    i.vehicle_number=vehicle_number
    i.status='notavailabale'
    i.LOGIN=u
    i.save()

    # Email sending
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls()
    server.login("leagaladvisorteam@gmail.com", "eugnxtyylwtqwlav")

    message = f"""Subject: Delivery Agent Login Credentials

       Dear {name},

       You are registered as an Delivery Agent.

       Username: {email}
       Password: {password}

       Regards,
       Legal Advisor Team
       """

    server.sendmail(
        'legaladvisorteam@gmail.com',
        email,
        message
    )
    server.quit()

    return redirect('/myapp/viewdeliveryagent/')

def viewdeliveryagent(request):
    i=DeliveryAgent.objects.all()
    return render(request,'viewdeliveryagent.html',{'data':i})

def editdeliveryagent_get(request,id):
    i=DeliveryAgent.objects.get(id=id)
    return render(request,'editdeliveryagent.html',{'data':i})

def editdeliveryagent_post(request):
    name = request.POST['name']
    phone = request.POST['phone']
    vehicle_number = request.POST['vehicle_number']
    id=request.POST['id']

    i=DeliveryAgent.objects.get(id=id)

    i.name=name
    i.phone=phone
    i.vehicle_number=vehicle_number
    i.save()

    return redirect('/myapp/viewdeliveryagent/')

def deletedeliveryagent(request,id):
    i=DeliveryAgent.objects.get(id=id)
    i.delete()
    return redirect('/myapp/viewdeliveryagent/')

def viewbooking(request):
    i=Booking.objects.all()
    return render(request,'viewbooking.html',{'data':i})

def acceptbooking(request,id):
    i=Booking.objects.get(id=id)
    i.status='accept'
    i.save()
    return redirect('/myapp/viewbooking/')

def rejectbooking(request,id):
    i=Booking.objects.get(id=id)
    i.status='reject'
    i.save()
    return redirect('/myapp/viewbooking')

def viewaacceptbooking(request):
    i=Booking.objects.filter(status='accept')
    return render(request,'viewacceptbooking.html',{'data':i})

def viewrejectbooking(request):
    i = Booking.objects.filter(status='reject')
    return render(request, 'viewacceptbooking.html', {'data': i})

def assigndeliveryagent_get(request,id):
    i=Booking.objects.get(id=id)
    d=DeliveryAgent.objects.all()
    return render(request,'assigndeliveryagent.html',{'data':i,'del':d})

def assigndeliveryagent_post(request):
    id = request.POST['orderid']
    deliveryagent = request.POST['deliveryagent']

    i = Booking.objects.get(id=id)
    i.DELIVERY_AGENT = DeliveryAgent.objects.get(id=deliveryagent)
    i.save()

    return redirect('/myapp/viewaacceptbooking/')



def viewcomplaint(request):
    i=Complaint.objects.all()
    return render(request,'viewcomplaint.html',{'data':i})

def sendreply_get(request,id):
    i=Complaint.objects.get(id=id)
    return render(request,'sendreply.html',{'data':i})

def sendreply_post(request):
    id=request.POST['id']
    reply=request.POST['reply']
    i=Complaint.objects.get(id=id)
    i.reply=reply
    i.save()
    return redirect('/myapp/viewcomplaint/')

def viewreview(request):
    i=Review.objects.all()
    return render(request,'viewreview.html',{'data':i})

def changepassword_get(request):
    return render(request,'changepassword.html')



def changepassword_post(request):
    if request.method == "POST":

        cpassword = request.POST['ucpassword']
        npassword = request.POST['unpassword']
        conpassword = request.POST['uconpassword']

        u = User.objects.get(id=request.user.id)

        if u.check_password(cpassword):

            if npassword == conpassword:
                u.set_password(npassword)
                u.save()
                messages.success(request, "Password changed successfully")
                return redirect('/myapp/login_get/')
            else:
                messages.error(request, "New passwords do not match")
                return redirect('/myapp/changepassword_get/')

        else:
            messages.error(request, "Current password is incorrect")
            return redirect('/myapp/changepassword_get/')

    return redirect('/myapp/changepassword_get/')



# ==============================================================================================

@csrf_exempt
def user_register(request):
    if request.method == "POST":

        name = request.POST.get('name')
        phone = request.POST.get('phone')
        email = request.POST.get('email')
        address = request.POST.get('address')
        password = request.POST.get('password')

        # 🔹 Check if username already exists
        if User.objects.filter(username=email).exists():
            return JsonResponse({'status': 'no', 'message': 'Email already exists'})

        # 🔹 Create Django User
        user = User.objects.create_user(
            username=email,
            password=password,
            email=email
        )

        user.groups.add(Group.objects.get(name='usermodule'))
        user.save()

        # 🔹 Create Customer Profile
        Customer.objects.create(
            LOGIN=user,
            name=name,
            phone=phone,
            email=email,
            address=address
        )

        return JsonResponse({'status': 'ok'})

    return JsonResponse({'status': 'no'})


def user_login(request):
    if request.method == "POST":

        email = request.POST.get('email')
        password = request.POST.get('password')

        user = authenticate(username=email, password=password)

        if user is not None:

            # Check Customer
            if Customer.objects.filter(LOGIN=user).exists():
                return JsonResponse({
                    'status': 'ok',
                    'type': 'customer',
                    'lid': user.id
                })

            # Check Delivery Agent
            elif DeliveryAgent.objects.filter(LOGIN=user).exists():
                return JsonResponse({
                    'status': 'ok',
                    'type': 'delivery',
                    'lid': user.id
                })

            else:
                return JsonResponse({'status': 'no', 'message': 'Not authorized'})

        else:
            return JsonResponse({'status': 'no', 'message': 'Invalid credentials'})




@csrf_exempt
def updatelocation(request):
    if request.method == "POST":

        lid = request.POST.get('lid')
        lat = request.POST.get('lat')
        lon = request.POST.get('lon')

        try:
            user = User.objects.get(id=lid)

            Location.objects.update_or_create(
                USER=user,
                defaults={
                    'latitude': lat,
                    'longitude': lon
                }
            )

            return JsonResponse({'status': 'ok'})
        except:
            return JsonResponse({'status': 'error'})

    return JsonResponse({'status': 'no'})

def user_view_profile(request):
    lid = request.POST['lid']

    try:
        user = Customer.objects.get(LOGIN_id=lid)

        return JsonResponse({
            "status": "ok",
            "name": user.name,
            "phone": user.phone,
            "email": user.email,
            "address": user.address
        })
    except:
        return JsonResponse({"status": "no"})


def user_edit_profile(request):
    lid = request.POST['lid']
    name = request.POST['name']
    phone = request.POST['phone']
    address = request.POST['address']

    try:
        user = Customer.objects.get(LOGIN_id=lid)
        user.name = name
        user.phone = phone
        user.address = address
        user.save()

        return JsonResponse({"status": "ok"})
    except:
        return JsonResponse({"status": "no"})


@csrf_exempt
def view_services(request):
    services = Service.objects.all()
    data = []

    for s in services:
        data.append({
            "id": s.id,
            "service_name": s.service_name,
            "description": s.description,
            "price": s.price,
        })

    return JsonResponse({"status": "ok", "data": data})


# @csrf_exempt
# def book_service(request):
#     if request.method == "POST":
#
#         lid = request.POST.get("lid")
#         service_id = request.POST.get("service_id")
#
#         sender_address = request.POST.get("sender_address")
#         receiver_name = request.POST.get("receiver_name")
#         receiver_phone = request.POST.get("receiver_phone")
#         receiver_address = request.POST.get("receiver_address")
#         package_weight = request.POST.get("package_weight")
#
#         try:
#             customer = Customer.objects.get(LOGIN=lid)
#             service = Service.objects.get(id=service_id)
#
#             Booking.objects.create(
#                 CUSTOMER=customer,
#                 SERVICE=service,
#                 sender_address=sender_address,
#                 receiver_name=receiver_name,
#                 receiver_phone=receiver_phone,
#                 receiver_address=receiver_address,
#                 package_weight=package_weight,
#                 status="Pending",
#                 deliverystatus="Not delivered"
#             )
#
#             return JsonResponse({"status": "ok"})
#
#         except Exception as e:
#             return JsonResponse({"status": "error", "message": str(e)})


@csrf_exempt
def book_service(request):
    if request.method == "POST":

        lid = request.POST.get("lid")
        service_id = request.POST.get("service_id")

        sender_address = request.POST.get("sender_address")
        receiver_name = request.POST.get("receiver_name")
        receiver_phone = request.POST.get("receiver_phone")
        receiver_address = request.POST.get("receiver_address")
        package_weight = request.POST.get("package_weight")

        try:
            customer = Customer.objects.get(LOGIN=lid)
            service = Service.objects.get(id=service_id)

            booking = Booking.objects.create(
                CUSTOMER=customer,
                SERVICE=service,
                sender_address=sender_address,
                receiver_name=receiver_name,
                receiver_phone=receiver_phone,
                receiver_address=receiver_address,
                package_weight=package_weight,
                status="Pending",
                deliverystatus="Not delivered"
            )

            # Example payment amount

            weight=int(package_weight)
            amount = 100*weight

            payment = Payment.objects.create(
                BOOKING=booking,
                amount=amount,
                payment_status="Pending"
            )

            return JsonResponse({
                "status": "ok",
                "booking_id": booking.id,
                "payment_id": payment.id,
                "amount": amount
            })

        except Exception as e:
            return JsonResponse({"status": "error", "message": str(e)})



@csrf_exempt
def view_payment(request):
    booking_id = request.POST.get("booking_id")

    payment = Payment.objects.get(BOOKING=booking_id)

    return JsonResponse({
        "status": "ok",
        "amount": payment.amount,
        "payment_status": payment.payment_status,
        "date": payment.date
    })

@csrf_exempt
def view_my_bookings(request):
    if request.method == "POST":
        lid = request.POST.get("lid")
        try:
            customer = Customer.objects.get(LOGIN=lid)
            bookings = Booking.objects.filter(CUSTOMER=customer)

            data = []
            for b in bookings:
                data.append({
                    "id": b.id,
                    "service_name": b.SERVICE.service_name,
                    "sender_address": b.sender_address,
                    "receiver_name": b.receiver_name,
                    "receiver_phone": b.receiver_phone,
                    "receiver_address": b.receiver_address,
                    "package_weight": b.package_weight,
                    "booking_date": str(b.booking_date),
                    "status": b.status,
                    "deliverystatus": b.deliverystatus,
                    "delivery_agent": b.DELIVERY_AGENT.name if b.DELIVERY_AGENT else "Not Assigned"
                })
            return JsonResponse({"status": "ok", "data": data})

        except Customer.DoesNotExist:
            return JsonResponse({"status": "error", "message": "Customer not found"})
        except Exception as e:
            return JsonResponse({"status": "error", "message": str(e)})


@csrf_exempt
def get_agent_location(request):
    booking_id = request.POST.get("booking_id")

    booking = Booking.objects.get(id=booking_id)

    if booking.DELIVERY_AGENT is None:
        return JsonResponse({"status": "noagent"})

    agent = booking.DELIVERY_AGENT

    loc = Location.objects.filter(USER=agent.LOGIN).last()

    if loc:
        return JsonResponse({
            "status": "ok",
            "lat": loc.latitude,
            "lon": loc.longitude,
            "agent": agent.name
        })
    else:
        return JsonResponse({"status": "noloc"})


@csrf_exempt
def send_complaint(request):
    if request.method == "POST":

        lid = request.POST.get("lid")
        complaint_text = request.POST.get("complaint")

        try:
            customer = Customer.objects.get(LOGIN=lid)

            Complaint.objects.create(
                CUSTOMER=customer,
                complaint=complaint_text,
                reply='pending',
            )

            return JsonResponse({"status": "ok"})

        except Exception as e:
            return JsonResponse({"status": "error", "message": str(e)})

@csrf_exempt
def view_my_complaints(request):
    if request.method == "POST":

        lid = request.POST.get("lid")

        try:
            customer = Customer.objects.get(LOGIN=lid)
            complaints = Complaint.objects.filter(CUSTOMER=customer).order_by('-date')

            data = []

            for c in complaints:
                data.append({
                    "id": c.id,
                    "complaint": c.complaint,
                    "reply": c.reply if c.reply else "No Reply Yet",
                    "date": str(c.date)
                })

            return JsonResponse({"status": "ok", "data": data})

        except Exception as e:
            return JsonResponse({"status": "error", "message": str(e)})

@csrf_exempt
def view_delivery_agents(request):
    agents = DeliveryAgent.objects.all()

    data = []

    for a in agents:
        data.append({
            "id": a.id,
            "name": a.name,
            "phone": a.phone
        })

    return JsonResponse({"status": "ok", "data": data})

@csrf_exempt
def send_review(request):
    if request.method == "POST":

        lid = request.POST.get("lid")
        agent_id = request.POST.get("agent_id")
        rating = request.POST.get("rating")
        review_text = request.POST.get("review")

        try:
            customer = Customer.objects.get(LOGIN=lid)
            agent = DeliveryAgent.objects.get(id=agent_id)

            Review.objects.create(
                CUSTOMER=customer,
                DELIVERY_AGENT=agent,
                rating=rating,
                review=review_text
            )

            return JsonResponse({"status": "ok"})

        except Exception as e:
            return JsonResponse({"status": "error", "message": str(e)})


def update_payment_status(request):
    booking_id = request.POST.get("booking_id")

    try:
        payment = Payment.objects.get(BOOKING_id=booking_id)
        payment.payment_status = "Paid"
        payment.save()

        return JsonResponse({"status": "ok"})
    except Payment.DoesNotExist:
        return JsonResponse({"status": "no"})

@csrf_exempt
def view_my_reviews(request):
    if request.method == "POST":

        lid = request.POST.get("lid")

        try:
            customer = Customer.objects.get(LOGIN=lid)
            reviews = Review.objects.filter(CUSTOMER=customer).order_by('-date')

            data = []

            for r in reviews:
                data.append({
                    "id": r.id,
                    "agent_name": r.DELIVERY_AGENT.name,
                    "rating": r.rating,
                    "review": r.review,
                    "date": str(r.date)
                })

            return JsonResponse({"status": "ok", "data": data})

        except Exception as e:
            return JsonResponse({"status": "error", "message": str(e)})


def fluttchangepassword(request):
    cpassword=request.POST['ucpassword']
    npassword=request.POST['unpassword']
    lid=request.POST['lid']
    conpassword=request.POST['uconpassword']
    u=User.objects.get(id=lid)
    if u.check_password(cpassword):
        if npassword==conpassword:
            u.set_password(npassword)
            u.save()
            return JsonResponse({'status':"ok"})
        else:
            return JsonResponse({'status':"no"})
    else:
        return JsonResponse({'status':"no"})



@csrf_exempt
def deliveryagent_view_profile(request):
    if request.method == "POST":
        lid = request.POST.get("lid")
        if not lid:
            return JsonResponse({"status": "no", "message": "User ID required"})

        try:
            user = User.objects.get(id=lid)
            agent = DeliveryAgent.objects.get(LOGIN=user)

            return JsonResponse({
                "status": "ok",
                "name": agent.name,
                "phone": agent.phone,
                "email": agent.email,
                "vehicle_number": agent.vehicle_number,
            })

        except User.DoesNotExist:
            return JsonResponse({"status": "no", "message": "User not found"})
        except DeliveryAgent.DoesNotExist:
            return JsonResponse({"status": "no", "message": "Delivery agent profile not found"})

    return JsonResponse({"status": "no", "message": "Invalid request"})


from django.http import JsonResponse
from .models import Booking, DeliveryAgent
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def deliveryagent_assigned_bookings(request):
    if request.method == "POST":
        lid = request.POST.get("lid")  # Delivery Agent ID
        try:
            bookings = Booking.objects.filter(DELIVERY_AGENT__LOGIN=lid)
            data = []
            for b in bookings:
                data.append({
                    "id": b.id,
                    "service_name": b.SERVICE.service_name,
                    "sender_address": b.sender_address,
                    "receiver_name": b.receiver_name,
                    "receiver_phone": b.receiver_phone,
                    "receiver_address": b.receiver_address,
                    "package_weight": b.package_weight,
                    "booking_date": str(b.booking_date),
                    "status": b.status,
                    "deliverystatus": b.deliverystatus,
                })
            return JsonResponse({"status": "ok", "bookings": data})
        except DeliveryAgent.DoesNotExist:
            return JsonResponse({"status": "no", "message": "Delivery agent not found"})

@csrf_exempt
def deliveryagent_update_status(request):
    if request.method == "POST":
        booking_id = request.POST.get("booking_id")
        new_status = request.POST.get("deliverystatus")
        try:
            booking = Booking.objects.get(id=booking_id)
            booking.deliverystatus = new_status
            booking.save()
            return JsonResponse({"status": "ok", "message": "Delivery status updated"})
        except Booking.DoesNotExist:
            return JsonResponse({"status": "no", "message": "Booking not found"})


def adminindex(request):
    return render(request,'adminindex.html')


def calculate_payment(booking):
    service_price = float(booking.SERVICE.price)
    weight = float(booking.package_weight)
    print(service_price,weight)

    charge_per_kg = 200
    total = service_price + (weight * charge_per_kg)
    print(total)

    Payment.objects.create(
        BOOKING=booking,
        amount=total,
        payment_status="Pending"
    )


import random

@csrf_exempt
def forgot_password(request):

    if request.method == "POST":

        email = request.POST.get("email")

        try:
            user = User.objects.get(username=email)

            # Generate new password
            new_pass = str(random.randint(100000, 999999))

            # Save encrypted password
            user.password = make_password(new_pass)
            user.save()

            # Email configuration
            smtp_server = "smtp.gmail.com"
            smtp_port = 587
            sender_email = "threatdetectionids@gmail.com"
            app_password = "cmfncqscvacvvkjf"

            subject = "Password Reset - Courier Management"
            body = f"""
Hello,

Your new password is: {new_pass}

Please login and change your password.

Courier Management System
"""

            # Create message
            message = MIMEMultipart()
            message["From"] = sender_email
            message["To"] = email
            message["Subject"] = subject
            message.attach(MIMEText(body, "plain"))

            # Send Email
            server = smtplib.SMTP(smtp_server, smtp_port)
            server.starttls()
            server.login(sender_email, app_password)
            server.sendmail(sender_email, email, message.as_string())
            server.quit()

            return JsonResponse({
                'status': 'ok',
                'message': 'New password sent to your email'
            })

        except User.DoesNotExist:

            return JsonResponse({
                'status': 'error',
                'message': 'Email not found'
            })

        except Exception as e:

            return JsonResponse({
                'status': 'error',
                'message': f'Email send error: {str(e)}'
            })