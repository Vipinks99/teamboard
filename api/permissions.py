from rest_framework.permissions import BasePermission

from .models import Company


class IsAdminUser(BasePermission):
    """Allows access only to users whose company has the platform admin role."""

    def has_permission(self, request, view):
        company = getattr(request.user, "company", None)
        return company is not None and company.role == Company.Role.ADMIN
