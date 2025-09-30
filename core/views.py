from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.contrib.auth.models import User
from .models import Course, Product, Enrollment, Order, AdminProfile
from .serializers import (
    UserRegisterSerializer, CourseSerializer, ProductSerializer,
    EnrollmentSerializer, OrderSerializer, AdminProfileSerializer
)
from .permissions import IsAdminOrReadOnly

class RegisterViewSet(viewsets.GenericViewSet):
    """
    API endpoint cho chức năng đăng ký tài khoản (User Register).

    - Cho phép người dùng gửi thông tin (username, email, password) để tạo tài khoản mới.
    - Trả về thông tin user vừa tạo (ẩn password).
    """
    serializer_class = UserRegisterSerializer
    permission_classes = [permissions.AllowAny]

    @action(detail=False, methods=['post'])
    def register(self, request):
        ser = self.get_serializer(data=request.data)
        ser.is_valid(raise_exception=True)
        ser.save()
        return Response({'message': 'Đăng ký thành công'}, status=status.HTTP_201_CREATED)

class CourseViewSet(viewsets.ModelViewSet):
    """
    API endpoint cho resource Course.

    Cung cấp các thao tác CRUD:
    - list: Lấy danh sách khóa học
    - retrieve: Lấy chi tiết một khóa học
    - create: Tạo khóa học mới
    - update/partial_update: Cập nhật khóa học
    - destroy: Xóa khóa học
    """
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    permission_classes = [IsAdminOrReadOnly]

    @action(detail=True, methods=['post'], permission_classes=[permissions.IsAuthenticated])
    def enroll(self, request, pk=None):
        course = self.get_object()
        enrollment, created = Enrollment.objects.get_or_create(user=request.user, course=course)
        return Response({'enrolled': True, 'course_id': course.id})

class ProductViewSet(viewsets.ModelViewSet):
    """
    API endpoint cho resource Product (sản phẩm IoT).

    Cung cấp các thao tác CRUD:
    - list: Lấy danh sách sản phẩm
    - retrieve: Lấy chi tiết sản phẩm
    - create: Tạo sản phẩm (admin/superuser)
    - update/partial_update: Cập nhật sản phẩm
    - destroy: Xóa sản phẩm
    """
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAdminOrReadOnly]

class EnrollmentViewSet(viewsets.ReadOnlyModelViewSet):
    """
    API endpoint cho resource Enrollment (đăng ký khóa học).

    - User: có thể đăng ký (enroll) vào một Course.
    - User: chỉ xem/xóa/cập nhật enrollment của chính mình.
    - Admin: có thể xem tất cả enrollment.
    """
    """
        Lấy danh sách enrollment.
        Returns:
            Response:
                - User thường: chỉ thấy danh sách enrollment của mình.
                - Admin: thấy tất cả.
        """
    serializer_class = EnrollmentSerializer
    def get_queryset(self):
        return Enrollment.objects.filter(user=self.request.user)

class OrderViewSet(viewsets.ModelViewSet):
    """
    API endpoint cho resource Order (đơn hàng).

    - User: có thể tạo đơn từ giỏ hàng, xem và quản lý đơn của chính mình.
    - Admin: có thể xem tất cả đơn hàng, thay đổi trạng thái.
    """
    """
        Lấy danh sách đơn hàng.
        Returns:
            Response:
                - User thường: chỉ thấy danh sách đơn của chính mình.
                - Admin: thấy tất cả đơn hàng.
        """
    serializer_class = OrderSerializer
    def get_queryset(self):
        return Order.objects.filter(user=self.request.user)


class AdminProfileViewSet(viewsets.ModelViewSet):
    """
    API endpoint cho admin quản lý Profile của user.

    - Admin/superuser có thể xem, tạo, cập nhật, xóa profile.
    - User thường không được truy cập endpoint này (sử dụng ProfileViewSet thay thế).
    """
    """
        Lấy danh sách tất cả profile (admin-only)
        Returns:
            Response: JSON danh sách profile (user, role, phone, ...).
        """
    queryset = AdminProfile.objects.select_related('user').all()
    serializer_class = AdminProfileSerializer
    # Chỉ superuser được CRUD admin profiles (có thể nới lỏng sau)
    permission_classes = [permissions.IsAdminUser]

    def perform_create(self, serializer):
        # Bảo đảm user đính kèm là staff
        user = serializer.validated_data['user']
        if not user.is_staff:
            user.is_staff = True
            user.save(update_fields=['is_staff'])
        serializer.save()
