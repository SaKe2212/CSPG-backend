from django.contrib import admin
from django.utils.html import format_html
# Импортируем из login, так как ты сказал, что CustomUser там
from login.models import CustomUser, Profile
from .models import Cart, Product, Order, OrderItem, CartItem

# 1. Сначала объявляем Inlines (они должны быть выше основных классов)
class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0


# 2. Теперь основные классы админки
@admin.register(CustomUser)
class CustomUserAdmin(admin.ModelAdmin):
    list_display = ('id', 'username', 'email', 'is_staff', 'is_active')
    search_fields = ('username', 'email')
    list_filter = ('is_staff', 'is_active')
    ordering = ('-id',)

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'birth_date')
    search_fields = ('user__username',)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    # ИСПРАВЛЕНО: model -> model_name, modelyear -> model_year (как в твоем новом models.py)
    list_display = ('id', 'name', 'price', 'stock', 'model_name', 'model_year')
    search_fields = ('name', 'model_name')
    list_filter = ('model_year',)
    list_editable = ('price', 'stock')
    ordering = ('-id',)

@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'total_price_display')

    def total_price_display(self, obj):
        # Вызываем метод из модели
        return obj.total_price()
    total_price_display.short_description = "Сумма"

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'total_price', 'status_colored', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('user__username',)
    inlines = [OrderItemInline]
    actions = ['mark_as_paid']

    def mark_as_paid(self, request, queryset):
        queryset.update(status='paid')
    mark_as_paid.short_description = "Отметить как оплачено"

    def status_colored(self, obj):
        color = 'orange'
        if obj.status == 'paid':
            color = 'green'
        elif obj.status == 'cancelled':
            color = 'red'
        return format_html('<span style="color: {};">{}</span>', color, obj.get_status_display())
    status_colored.short_description = "Статус"

@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ('order', 'product', 'quantity', 'price')

@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = ('user', 'product', 'quantity')

# Настройки заголовков
admin.site.site_header = "🛒 Магазин хост товаров"
admin.site.site_title = "Админ панель"
admin.site.index_title = "Управление системой"