from rest_framework.permissions import BasePermission

from .models import Company


class IsAdminUser(BasePermission):

    message = "Only platform admins can access this endpoint."

    def has_permission(self, request, view):

        if not request.user.is_authenticated:
            return False

        if not hasattr(request.user, "company"):
            return False

        return (
            request.user.company.role
            == Company.Role.ADMIN
        )