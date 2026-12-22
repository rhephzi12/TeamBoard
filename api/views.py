from django.shortcuts import render

# Create your views here.
from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from django.db import IntegrityError, transaction

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from rest_framework_simplejwt.tokens import AccessToken

from django.db.models import Q

from .models import KBEntry, QueryLog

from django.db.models import Count

from .permissions import IsAdminUser

from .serializers import (
    RegisterSerializer,
    LoginSerializer,
    QuerySerializer,
    KBEntrySerializer,
)


class RegisterView(APIView):

    authentication_classes = []
    permission_classes = []

    def post(self, request):

        serializer = RegisterSerializer(data=request.data)

        serializer.is_valid(raise_exception=True)

        data = serializer.validated_data

        try:
            with transaction.atomic():

                user = User.objects.create_user(
                    username=data["username"],
                    password=data["password"],
                    email=data["email"]
                )

                company = user.company

                company.company_name = data["company_name"]

                company.save(update_fields=["company_name"])

        except IntegrityError:
            return Response(
                {"error": "Username already exists."},
                status=status.HTTP_400_BAD_REQUEST
            )

        access_token = AccessToken.for_user(user)

        return Response(
            {
                "username": user.username,
                "company_name": company.company_name,
                "api_key": company.api_key,
                "access": str(access_token)
            },
            status=status.HTTP_201_CREATED
        )


class LoginView(APIView):

    authentication_classes = []
    permission_classes = []

    def post(self, request):

        serializer = LoginSerializer(data=request.data)

        serializer.is_valid(raise_exception=True)

        username = serializer.validated_data["username"]
        password = serializer.validated_data["password"]

        user = authenticate(
            username=username,
            password=password
        )

        if user is None:

            return Response(
                {"error": "Invalid username or password."},
                status=status.HTTP_401_UNAUTHORIZED
            )

        company = user.company

        access_token = AccessToken.for_user(user)

        return Response(
            {
                "access": str(access_token),
                "company_name": company.company_name,
                "api_key": company.api_key
            },
            status=status.HTTP_200_OK
        )

class KBQueryView(APIView):

    def post(self, request):

        serializer = QuerySerializer(data=request.data)

        serializer.is_valid(raise_exception=True)

        search_term = serializer.validated_data["search"]

        company = request.user.company

        with transaction.atomic():

            results = list(
                KBEntry.objects.filter(
                    Q(question__icontains=search_term) |
                    Q(answer__icontains=search_term)
                ).order_by("id")
            )

            results_count = len(results)

            QueryLog.objects.create(
                company=company,
                search_term=search_term,
                results_count=results_count
            )

        result_serializer = KBEntrySerializer(
            results,
            many=True
        )

        return Response(
            {
                "search": search_term,
                "count": results_count,
                "results": result_serializer.data
            },
            status=status.HTTP_200_OK
        )


class UsageSummaryView(APIView):

    permission_classes = [IsAdminUser]

    def get(self, request):

        total_queries = QueryLog.objects.aggregate(
            total=Count("id")
        )["total"]

        active_companies = (
            QueryLog.objects
            .values("company")
            .distinct()
            .count()
        )

        top_search_terms = list(
            QueryLog.objects
            .values("search_term")
            .annotate(count=Count("id"))
            .order_by("-count")[:5]
        )

        return Response(
            {
                "total_queries": total_queries,
                "active_companies": active_companies,
                "top_search_terms": top_search_terms
            },
            status=status.HTTP_200_OK
        )