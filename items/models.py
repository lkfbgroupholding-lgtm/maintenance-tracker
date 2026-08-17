from django.db import models
from django.urls import reverse

from outlets.models import Outlet


class Item(models.Model):
    class Status(models.TextChoices):
        WORKING = "working", "Working"
        NEEDS_ATTENTION = "needs_attention", "Needs Attention"
        UNDER_REPAIR = "under_repair", "Under Repair"
        RETIRED = "retired", "Retired / Disposed"

    outlet = models.ForeignKey(Outlet, on_delete=models.CASCADE, related_name="items")
    name = models.CharField(max_length=150)
    category = models.CharField(max_length=100, blank=True)
    status = models.CharField(
        max_length=20, choices=Status.choices, default=Status.WORKING
    )
    location = models.CharField(
        max_length=150,
        blank=True,
        help_text="Where within the outlet, e.g. 'Kitchen', 'Storeroom', 'Front counter'.",
    )
    assigned_technician = models.CharField(
        max_length=150,
        blank=True,
        help_text="Person/vendor responsible for this item's upkeep.",
    )
    warranty_expiry = models.DateField(null=True, blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-updated_at"]

    def __str__(self):
        return f"{self.name} ({self.outlet})"

    def get_absolute_url(self):
        return reverse("item-detail", args=[self.pk])

    @property
    def next_maintenance_due(self):
        latest = self.maintenance_logs.exclude(next_due_date__isnull=True).order_by(
            "-date"
        ).first()
        return latest.next_due_date if latest else None


class PurchaseLog(models.Model):
    item = models.ForeignKey(
        Item, on_delete=models.CASCADE, related_name="purchase_logs"
    )
    purchase_date = models.DateField()
    vendor = models.CharField(max_length=150, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    invoice_photo = models.ImageField(
        upload_to="purchase_receipts/", null=True, blank=True
    )
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-purchase_date"]

    def __str__(self):
        return f"Purchase: {self.item.name} on {self.purchase_date}"


class MaintenanceLog(models.Model):
    item = models.ForeignKey(
        Item, on_delete=models.CASCADE, related_name="maintenance_logs"
    )
    date = models.DateField()
    action_taken = models.TextField()
    technician = models.CharField(max_length=150, blank=True)
    next_due_date = models.DateField(
        null=True, blank=True, help_text="Next scheduled maintenance date, if any."
    )
    photo = models.ImageField(upload_to="maintenance_photos/", null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-date"]

    def __str__(self):
        return f"Maintenance: {self.item.name} on {self.date}"
