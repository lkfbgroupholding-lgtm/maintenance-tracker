from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.http import Http404

from accounts.utils import is_admin_user, user_outlet
from outlets.models import Outlet

from .forms import ItemForm, MaintenanceLogForm, PurchaseLogForm
from .models import Item


def _get_item_or_404(user, pk):
    item = get_object_or_404(Item.objects.select_related("outlet"), pk=pk)
    if not is_admin_user(user):
        outlet = user_outlet(user)
        if outlet is None or item.outlet_id != outlet.id:
            raise Http404("Item not found.")
    return item


@login_required
def item_list(request):
    admin = is_admin_user(request.user)
    qs = Item.objects.select_related("outlet")

    if admin:
        outlet_id = request.GET.get("outlet")
        if outlet_id:
            qs = qs.filter(outlet_id=outlet_id)
    else:
        outlet = user_outlet(request.user)
        if outlet is None:
            qs = qs.none()
        else:
            qs = qs.filter(outlet=outlet)

    status = request.GET.get("status")
    if status:
        qs = qs.filter(status=status)

    q = request.GET.get("q")
    if q:
        qs = qs.filter(name__icontains=q)

    context = {
        "items": qs,
        "is_admin": admin,
        "outlets": Outlet.objects.all() if admin else None,
        "status_choices": Item.Status.choices,
        "selected_status": status or "",
        "selected_outlet": request.GET.get("outlet", ""),
        "q": q or "",
    }
    return render(request, "items/item_list.html", context)


@login_required
def item_detail(request, pk):
    item = _get_item_or_404(request.user, pk)
    context = {
        "item": item,
        "purchase_logs": item.purchase_logs.all(),
        "maintenance_logs": item.maintenance_logs.all(),
        "is_admin": is_admin_user(request.user),
    }
    return render(request, "items/item_detail.html", context)


@login_required
def item_create(request):
    admin = is_admin_user(request.user)
    outlet = user_outlet(request.user)

    if not admin and outlet is None:
        messages.error(request, "Your account isn't linked to an outlet yet. Contact your admin.")
        return redirect("item-list")

    if request.method == "POST":
        form = ItemForm(request.POST)
        if form.is_valid():
            item = form.save(commit=False)
            if admin:
                outlet_id = request.POST.get("outlet")
                item.outlet = get_object_or_404(Outlet, pk=outlet_id)
            else:
                item.outlet = outlet
            item.save()
            messages.success(request, f'"{item.name}" added.')
            return redirect("item-detail", pk=item.pk)
    else:
        form = ItemForm()

    context = {
        "form": form,
        "is_admin": admin,
        "outlets": Outlet.objects.all() if admin else None,
    }
    return render(request, "items/item_form.html", context)


@login_required
def item_edit(request, pk):
    item = _get_item_or_404(request.user, pk)

    if request.method == "POST":
        form = ItemForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            messages.success(request, f'"{item.name}" updated.')
            return redirect("item-detail", pk=item.pk)
    else:
        form = ItemForm(instance=item)

    context = {"form": form, "item": item, "is_admin": is_admin_user(request.user)}
    return render(request, "items/item_form.html", context)


@login_required
def purchase_log_create(request, pk):
    item = _get_item_or_404(request.user, pk)

    if request.method == "POST":
        form = PurchaseLogForm(request.POST, request.FILES)
        if form.is_valid():
            log = form.save(commit=False)
            log.item = item
            log.save()
            messages.success(request, "Purchase record added.")
            return redirect("item-detail", pk=item.pk)
    else:
        form = PurchaseLogForm()

    return render(request, "items/log_form.html", {"form": form, "item": item, "log_type": "Purchase"})


@login_required
def maintenance_log_create(request, pk):
    item = _get_item_or_404(request.user, pk)

    if request.method == "POST":
        form = MaintenanceLogForm(request.POST, request.FILES)
        if form.is_valid():
            log = form.save(commit=False)
            log.item = item
            log.save()
            messages.success(request, "Maintenance record added.")
            return redirect("item-detail", pk=item.pk)
    else:
        form = MaintenanceLogForm()

    return render(request, "items/log_form.html", {"form": form, "item": item, "log_type": "Maintenance"})
