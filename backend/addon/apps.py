from django.apps import AppConfig #Imports AppConfig to configure the Django app


class AddonConfig(AppConfig): #Defines the configuration class for the 'addon' app
    default_auto_field = 'django.db.models.BigAutoField' #Sets 'BigAutoField' as the default primary key type
    name = 'addon'  #Specifies the name of the app to be recognized in Django settings
