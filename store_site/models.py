from platform import release

from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models
from phonenumber_field.modelfields import PhoneNumberField


class UserProfile(AbstractUser):
    STATUS_CHOICES = (
    ('gold', 'gold'),
    ('silver', 'silver'),
    ('bronze', 'bronze'),
    ('simple', 'simple'),
    )
    age = models.PositiveSmallIntegerField(validators=[MinValueValidator(16), MaxValueValidator(70)],
                                           null=True, blank=True )
    phone_number = PhoneNumberField()
    status = models.CharField(max_length=32, choices=STATUS_CHOICES, default='simple')
    date_register = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return f'{self.first_name} {self.last_name}'


class Category(models.Model):
    Category_name = models.CharField(max_length=30, unique=True)
    Category_image = models.ImageField(upload_to='Photo_category/')

    def __str__(self):
        return self.Category_name


class SubCategory(models.Model):
    SubCategory_name = models.CharField(max_length=40, unique=True)
    Category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='category_sub')


    def __str__(self):
        return self.SubCategory_name


class Product(models.Model):
    Product_name = models.CharField(max_length=50)
    price = models.PositiveIntegerField()
    description = models.TextField()
    subcategory = models.ForeignKey(SubCategory,on_delete=models.CASCADE, related_name='subcategory_product')
    Product_type = models.BooleanField(default=False, null=True,blank=True)
    article = models.PositiveIntegerField(unique=True)
    video = models.FileField(null=True, blank=True)
    created_date = models.DateField(auto_now_add=True)


    def __str__(self):
        return f'{self.Product_name} {self.price}'


    def get_average_rating(self):
        ratings = self.product_review.all()
        if ratings.exists():
            return sum(i.star for i in ratings) / ratings.count()
        return 0

    def get_count_people(self):
        ratings = self.product_review.all()
        if ratings.exists():
            return ratings.count()
        return 0




class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='photo_product')
    Product_image = models.ImageField(upload_to='image_product/')


    def __str__(self):
        return self.product.Product_name



class Review(models.Model):
    User = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE,related_name='product_review')
    star = models.PositiveSmallIntegerField(choices=[(i, str(i))for i in range(1,6)],
                                            null=True, blank=True)
    text = models.TextField(null=True,blank=True)
    create_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return str(self.product)


class Cart(models.Model):
    user = models.OneToOneField(UserProfile, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.user}'

    def get_total_price(self):
        return sum([i.get_total_price() for i in self.items.all()])


class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f'{self.product},{self.quantity}'

    def get_total_price(self):
        return self.quantity * self.product.price


