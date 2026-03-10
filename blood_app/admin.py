from django.contrib import admin
from .models import Donor

@admin.register(Donor)
class DonorAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'city', 'blood_group')
    list_filter = ('blood_group', 'city')
    search_fields = ('name', 'phone')

# Register your models here.
