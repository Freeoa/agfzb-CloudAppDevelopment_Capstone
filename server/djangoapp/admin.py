from django.contrib import admin
from .models import CarMake, CarModel, Dealer, DealerReview

admin.site.register(CarMake)
admin.site.register(CarModel)
admin.site.register(Dealer)
admin.site.register(DealerReview)
