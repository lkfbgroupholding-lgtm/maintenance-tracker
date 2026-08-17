from django import forms

from .models import Item, MaintenanceLog, PurchaseLog


class BootstrapModelForm(forms.ModelForm):
    """Applies Bootstrap form-control/form-select classes to every field."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            existing = field.widget.attrs.get("class", "")
            if isinstance(field.widget, forms.CheckboxInput):
                css = "form-check-input"
            elif isinstance(field.widget, forms.Select):
                css = "form-select"
            else:
                css = "form-control"
            field.widget.attrs["class"] = f"{existing} {css}".strip()


class ItemForm(BootstrapModelForm):
    class Meta:
        model = Item
        fields = [
            "name",
            "category",
            "status",
            "location",
            "assigned_technician",
            "warranty_expiry",
            "notes",
        ]
        widgets = {
            "warranty_expiry": forms.DateInput(attrs={"type": "date"}),
            "notes": forms.Textarea(attrs={"rows": 3}),
        }


class PurchaseLogForm(BootstrapModelForm):
    class Meta:
        model = PurchaseLog
        fields = ["purchase_date", "vendor", "price", "invoice_photo", "notes"]
        widgets = {
            "purchase_date": forms.DateInput(attrs={"type": "date"}),
            "notes": forms.Textarea(attrs={"rows": 2}),
        }


class MaintenanceLogForm(BootstrapModelForm):
    class Meta:
        model = MaintenanceLog
        fields = ["date", "action_taken", "technician", "next_due_date", "photo"]
        widgets = {
            "date": forms.DateInput(attrs={"type": "date"}),
            "next_due_date": forms.DateInput(attrs={"type": "date"}),
            "action_taken": forms.Textarea(attrs={"rows": 2}),
        }
