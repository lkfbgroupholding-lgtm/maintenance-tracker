from django.contrib import admin

from .models import Item, MaintenanceLog, PurchaseLog


class PurchaseLogInline(admin.TabularInline):
    model = PurchaseLog
    extra = 0


class MaintenanceLogInline(admin.TabularInline):
    model = MaintenanceLog
    extra = 0


@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = ("name", "outlet", "category", "status", "location", "assigned_technician")
    list_filter = ("outlet", "status", "category")
    search_fields = ("name", "location", "assigned_technician")
    inlines = [PurchaseLogInline, MaintenanceLogInline]


@admin.register(PurchaseLog)
class PurchaseLogAdmin(admin.ModelAdmin):
    list_display = ("item", "purchase_date", "vendor", "price")
    list_filter = ("item__outlet",)


@admin.register(MaintenanceLog)
class MaintenanceLogAdmin(admin.ModelAdmin):
    list_display = ("item", "date", "technician", "next_due_date")
    list_filter = ("item__outlet",)
