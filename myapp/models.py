from django.db import models
from django.contrib.auth.models import User

# Create your models here.


class Customer(models.Model):
    LOGIN = models.OneToOneField(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    email = models.CharField(max_length=100)
    address = models.TextField()



class DeliveryAgent(models.Model):
    LOGIN = models.OneToOneField(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    email = models.CharField(max_length=100)
    vehicle_number = models.CharField(max_length=50)
    status = models.CharField(max_length=100, default="Available")

class Location(models.Model):
    latitude=models.CharField(max_length=100)
    longitude=models.CharField(max_length=100)
    USER=models.ForeignKey(User,on_delete=models.CASCADE)



class Service(models.Model):
    service_name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.CharField(max_length=100)



class Booking(models.Model):
    CUSTOMER = models.ForeignKey(Customer, on_delete=models.CASCADE)
    SERVICE = models.ForeignKey(Service, on_delete=models.CASCADE)
    DELIVERY_AGENT = models.ForeignKey(DeliveryAgent, on_delete=models.SET_NULL, null=True, blank=True)
    sender_address = models.TextField()
    receiver_name = models.CharField(max_length=100)
    receiver_phone = models.CharField(max_length=20)
    receiver_address = models.TextField()
    package_weight = models.CharField(max_length=50)
    booking_date = models.DateField(auto_now_add=True)
    status = models.CharField(max_length=100,default="Pending")
    deliverystatus=models.CharField(max_length=100)

class Complaint(models.Model):
    CUSTOMER = models.ForeignKey(Customer, on_delete=models.CASCADE)
    complaint = models.TextField()
    reply = models.TextField(null=True, blank=True)
    date = models.DateField(auto_now_add=True)


class Review(models.Model):
    CUSTOMER = models.ForeignKey(Customer, on_delete=models.CASCADE)
    DELIVERY_AGENT = models.ForeignKey(DeliveryAgent, on_delete=models.CASCADE)
    rating = models.CharField(max_length=10)
    review = models.TextField()
    date = models.DateField(auto_now_add=True)


class Payment(models.Model):
    BOOKING = models.OneToOneField(Booking, on_delete=models.CASCADE)
    amount = models.FloatField()
    payment_status = models.CharField(max_length=50, default="Pending")
    date = models.DateTimeField(auto_now_add=True)