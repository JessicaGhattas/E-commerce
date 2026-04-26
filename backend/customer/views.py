# Django Packages
from django.shortcuts import get_object_or_404, redirect, render #Import functions for fetching objects, redirecting, and rendering templates
from django.http import JsonResponse, HttpResponseNotFound, HttpResponse #Import HTTP response types
from django.views import View #Import Django's class-based view system
from django.utils.decorators import method_decorator #Import utility for applying decorators to class-based views
from django.views.decorators.csrf import csrf_exempt #Import decorator to exempt views from CSRF protection
from django.db.models import Q  #Import Q for complex queries with OR conditions
from django.db import transaction #Import transaction management for atomic operations
from django.urls import reverse #Import function to get URL patterns by name
from django.conf import settings  #Import settings configuration for accessing project settings


# Restframework Packages
from rest_framework.decorators import api_view #Decorator for function-based API views
from rest_framework.response import Response #Standardized response object for API views
from rest_framework_simplejwt.views import TokenObtainPairView #View for handling JWT authentication
from rest_framework import generics #Provides generic API views for CRUD operations
from rest_framework.permissions import AllowAny, IsAuthenticated  #Permission classes for access control
from rest_framework.decorators import api_view, permission_classes #Decorators for API views and permission handling
from rest_framework.views import APIView  #Base class for class-based API views
from rest_framework import status #Module containing HTTP status codes for API responses


# Serializers
from userauths.serializer import MyTokenObtainPairSerializer, ProfileSerializer, RegisterSerializer #Import serializers for user authentication, including JWT token handling, user profiles, and registration
from store.serializers import CancelledOrderSerializer, NotificationSerializer, CartSerializer, CartOrderItemSerializer, CouponUsersSerializer, ProductSerializer, TagSerializer ,CategorySerializer, DeliveryCouriersSerializer, CartOrderSerializer, GallerySerializer, BrandSerializer, ProductFaqSerializer, ReviewSerializer,  SpecificationSerializer, CouponSerializer, ColorSerializer, SizeSerializer, AddressSerializer, WishlistSerializer, ConfigSettingsSerializer
# Import various serializers for handling store-related data, including orders, products, categories, brands,  
# reviews, specifications, coupons, colors, sizes, addresses, wishlist, and configuration settings


# Models
from userauths.models import Profile, User #Import user authentication models, including User and Profile
from store.models import CancelledOrder, Notification, CartOrderItem, CouponUsers, Cart, Product, Tag ,Category, DeliveryCouriers, CartOrder, Gallery, Brand, ProductFaq, Review,  Specification, Coupon, Color, Size, Address, Wishlist #Import store-related models
from addon.models import ConfigSettings, Tax #Import additional settings and tax models
from vendor.models import Vendor #Import vendor model for managing store vendors

# Others Packages
import json #Module for working with JSON data (parsing, encoding, decoding)
from decimal import Decimal  #Provides precise decimal arithmetic, useful for financial calculations
import stripe  #Stripe API for handling payments and transactions
import requests #HTTP library for making API requests

class OrdersAPIView(generics.ListAPIView):
    serializer_class = CartOrderSerializer
    permission_classes = (AllowAny,)

    def get_queryset(self):
        user_id = self.kwargs['user_id']
        user = User.objects.get(id=user_id)

        orders = CartOrder.objects.filter(buyer=user, payment_status="paid")
        return orders
    

class OrdersDetailAPIView(generics.RetrieveAPIView):
    serializer_class = CartOrderSerializer
    permission_classes = (AllowAny,)
    lookup_field = 'user_id'

    def get_object(self):
        user_id = self.kwargs['user_id']
        order_oid = self.kwargs['order_oid']

        user = User.objects.get(id=user_id)

        order = CartOrder.objects.get(buyer=user, payment_status="paid", oid=order_oid)
        return order
    
class WishlistCreateAPIView(generics.CreateAPIView):
    serializer_class = WishlistSerializer
    permission_classes = (AllowAny, )

    def create(self, request):
        payload = request.data 

        product_id = payload['product_id']
        user_id = payload['user_id']

        product = Product.objects.get(id=product_id)
        user = User.objects.get(id=user_id)

        wishlist = Wishlist.objects.filter(product=product,user=user)
        if wishlist:
            wishlist.delete()
            return Response( {"message": "Removed From Wishlist"}, status=status.HTTP_200_OK)
        else:
            wishlist = Wishlist.objects.create(
                product=product,
                user=user,
            )
            return Response( {"message": "Added To Wishlist"}, status=status.HTTP_201_CREATED)

    

class WishlistAPIView(generics.ListAPIView):
    serializer_class = WishlistSerializer
    permission_classes = (AllowAny, )

    def get_queryset(self):
        user_id = self.kwargs['user_id']
        user = User.objects.get(id=user_id)
        wishlist = Wishlist.objects.filter(user=user,)
        return wishlist
    

class CustomerNotificationView(generics.ListAPIView):
    serializer_class = NotificationSerializer
    permission_classes = (AllowAny, )

    def get_queryset(self):
        user_id = self.kwargs['user_id']
        user = User.objects.get(id=user_id)
        return Notification.objects.filter(user=user)


class CustomerUpdateView(generics.RetrieveUpdateAPIView):
    queryset = Profile.objects.all()
    serializer_class = ProfileSerializer
    permission_classes = (AllowAny, )