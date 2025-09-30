# core/permissions.py
from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsAdminOrReadOnly(BasePermission):
    """
    Cho phép đọc với mọi người; ghi/chỉnh sửa chỉ khi là admin.
    - Ưu tiên superuser hoặc is_staff.
    - Hoặc role trong Profile là 'admin'.
    """
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True
        if request.user and (request.user.is_superuser or request.user.is_staff):
            return True
        profile = getattr(request.user, "profile", None)
        return bool(profile and profile.role == "admin")


class IsInstructorOrReadOnly(BasePermission):
    """
    Cho phép đọc với mọi người; ghi/chỉnh sửa cho instructor hoặc admin.
    - Bypass hoàn toàn nếu là superuser (Cách 1 bạn chọn trước đó).
    """
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True
        if request.user and request.user.is_superuser:
            return True
        profile = getattr(request.user, "profile", None)
        return bool(profile and profile.role in ["instructor", "admin"])
