from django.db import models
from django.core.exceptions import ValidationError

from datetime import date


status_names = ['new', 'processing', 'shipped', 'delivered']
status_names_for_choice = [
    ('new', 'new'),
    ('processing', 'processing'),
    ('shipped', 'shipped'),
    ('delivered', 'delivered'),
]

class Order(models.Model):
    customer_name = models.CharField(max_length=200, blank=False)
    product_name = models.CharField(max_length=200, blank=False)
    quantity = models.PositiveIntegerField()
    order_date = models.DateField(default=date.today())
    status = models.CharField(max_length=50, choices=status_names_for_choice)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.product_name

    def clean(self):
        if not self.customer_name or self.customer_name.strip() == "":
            raise ValidationError("customer name connt be null")
        if not self.product_name or self.product_name.strip() == "":
            raise ValidationError("Product name cannot be null")
        if not self.quantity > 0 or not isinstance(self.quantity, int):
            raise ValidationError("Quantity mus be int >0")
        if self.order_date > date.today():
            raise ValidationError("order date cannot be in the future")
        if self.status not in status_names:
            raise ValidationError("Status must be correct status")
    
    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)