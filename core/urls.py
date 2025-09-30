from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import RegisterViewSet, CourseViewSet, ProductViewSet, EnrollmentViewSet, OrderViewSet, AdminProfileViewSet

router = DefaultRouter()
router.register(r'auth', RegisterViewSet, basename='auth')
router.register(r'courses', CourseViewSet, basename='courses')
router.register(r'products', ProductViewSet, basename='products')
router.register(r'enrollments', EnrollmentViewSet, basename='enrollments')
router.register(r'orders', OrderViewSet, basename='orders')
router.register(r'admins', AdminProfileViewSet, basename='admins')

urlpatterns = [
    path('', include(router.urls)),
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]
