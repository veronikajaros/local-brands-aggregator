from django.contrib import admin
from .models import LocalBrands, Gender, Fabric, Category, Origin

admin.site.register(LocalBrands)
admin.site.register(Gender)
admin.site.register(Fabric)
admin.site.register(Category)
admin.site.register(Origin)
