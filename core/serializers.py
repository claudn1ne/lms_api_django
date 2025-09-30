from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Course, Product, Enrollment, Order, OrderItem, AdminProfile

class UserRegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)
    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)

class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ['id','title','description','price','is_active','created_at']

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ['id','name','description','price','stock','is_active','created_at']

class EnrollmentSerializer(serializers.ModelSerializer):
    course = CourseSerializer(read_only=True)
    course_id = serializers.PrimaryKeyRelatedField(source='course', queryset=Course.objects.filter(is_active=True), write_only=True)
    class Meta:
        model = Enrollment
        fields = ['id','course','course_id','created_at']

class OrderItemSerializer(serializers.ModelSerializer):
    product = ProductSerializer(read_only=True)
    product_id = serializers.PrimaryKeyRelatedField(source='product', queryset=Product.objects.filter(is_active=True), write_only=True)
    class Meta:
        model = OrderItem
        fields = ['id','product','product_id','quantity','price']

class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True)
    class Meta:
        model = Order
        fields = ['id','status','total_amount','items','created_at']
        read_only_fields = ['total_amount']

    def create(self, validated_data):
        items_data = validated_data.pop('items', [])
        user = self.context['request'].user
        order = Order.objects.create(user=user, **validated_data)
        for it in items_data:
            OrderItem.objects.create(order=order, **it)
        order.recalc()
        return order


class AdminProfileSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)
    user_id = serializers.PrimaryKeyRelatedField(source='user', queryset=User.objects.filter(is_staff=True), write_only=True)

    class Meta:
        model = AdminProfile
        fields = ['id','user_id','username','full_name','phone','is_active','created_at']
