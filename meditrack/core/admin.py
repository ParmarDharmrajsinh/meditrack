from django.contrib import admin
from .models import Medicine, MedicineStock

admin.site.register([Medicine, MedicineStock])
