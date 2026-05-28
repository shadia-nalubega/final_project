from django.contrib import admin

# Register your models here.

from .models import Product,ProductPricing, Stock, Supplier, Sale, Staff, Scredit, Payment, Customer, Deposit

admin.site.register(Product)

 


admin.site.register(ProductPricing)
admin.site.register(Stock)
admin.site.register(Supplier)
admin.site.register(Sale)
admin.site.register(Staff)
admin.site.register(Scredit)
admin.site.register(Payment)
admin.site.register(Customer)
admin.site.register(Deposit)