from django.db import models

# Create your models here.
class Customer(models.Model):
    username = models.CharField(max_length= 20)
    password = models.CharField(max_length= 20)
    email = models.CharField(max_length= 20)
    mobile = models.CharField(max_length= 10)
    address = models.CharField(max_length= 50)

class Restaurant(models.Model):
    name = models.CharField(max_length=20)
    picture = models.URLField(max_length=200, default='https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTm76oMehPkYoiTujAFSXU6wfVuHbjHYw0_Eg&s')
    cuisine = models.CharField(max_length=200)
    rating = models.FloatField()

class Item(models.Model):
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name="items")
    name = models.CharField(max_length=20)
    description = models.CharField(max_length=200)
    price = models.FloatField()
    vegeterian = models.BooleanField(default=False)
    picture = models.URLField(max_length=400, default='https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTKDcPU_rIvHjX-AFt9LGWvto99sFMkACM4hw&s')    
    
class Cart(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name="cart")
    items = models.ManyToManyField("Item", related_name="carts")

    def total_price(self):
        return sum(item.price for item in self.items.all())   