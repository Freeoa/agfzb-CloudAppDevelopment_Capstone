from django.db import models


class CarMake(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class CarModel(models.Model):
    make = models.ForeignKey(CarMake, on_delete=models.CASCADE, related_name="models")
    name = models.CharField(max_length=100)
    year = models.IntegerField()
    type = models.CharField(max_length=50, default="Sedan")

    def __str__(self):
        return f"{self.make.name} {self.name}"


class Dealer(models.Model):
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    address = models.CharField(max_length=200)
    zip = models.CharField(max_length=20)
    full_name = models.CharField(max_length=200)

    def __str__(self):
        return self.full_name


class DealerReview(models.Model):
    dealer = models.ForeignKey(Dealer, on_delete=models.CASCADE, related_name="reviews")
    name = models.CharField(max_length=100)
    review = models.TextField()
    sentiment = models.CharField(max_length=20, default="positive")
    purchase = models.BooleanField(default=True)
    car_make = models.CharField(max_length=100, blank=True)
    car_model = models.CharField(max_length=100, blank=True)
    car_year = models.IntegerField(null=True, blank=True)

    def __str__(self):
        return f"Review by {self.name}"
