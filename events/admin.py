from django.contrib import admin
from .models import Event, RSVP, Review  # import your models

# Register your models so they appear in the admin panel
admin.site.register(Event)
admin.site.register(RSVP)
admin.site.register(Review)
