from django.contrib import admin
from .models import Course, Product, Enrollment, Order, OrderItem, AdminProfile

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('id','title','price','is_active','created_at')
    search_fields = ('title',)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('id','name','price','stock','is_active','created_at')
    search_fields = ('name',)

@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ('id','user','course','created_at')
    search_fields = ('user__username','course__title')

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id','user','status','total_amount','created_at')
    inlines = [OrderItemInline]


@admin.register(AdminProfile)
class AdminProfileAdmin(admin.ModelAdmin):
    list_display = ('id','user','full_name','phone','is_active','created_at')
    search_fields = ('user__username','full_name','phone')
