from django.contrib import admin # Import Django Admin system to manage models via the admin panel
from addon.models import Tax, ConfigSettings # Import Tax and ConfigSettings models from models.py in the addon folder
from import_export.admin import ImportExportModelAdmin  # Import ImportExportModelAdmin to enable data import/export in Django Admin

class TaxAdmin(ImportExportModelAdmin):
    list_editable = [ 'rate', 'active']
    list_display = ['country', 'rate', 'active']

admin.site.register(Tax, TaxAdmin)
admin.site.register(ConfigSettings)

