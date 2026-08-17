from django.urls import path

from . import views

urlpatterns = [
    path("", views.item_list, name="item-list"),
    path("new/", views.item_create, name="item-create"),
    path("<int:pk>/", views.item_detail, name="item-detail"),
    path("<int:pk>/edit/", views.item_edit, name="item-edit"),
    path("<int:pk>/purchase/new/", views.purchase_log_create, name="purchase-log-create"),
    path("<int:pk>/maintenance/new/", views.maintenance_log_create, name="maintenance-log-create"),
]
