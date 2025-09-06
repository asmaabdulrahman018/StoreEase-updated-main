from django.db import models

class Product(models.Model):
    CATEGORY_CHOICES = (
        ('clothes', 'clothes'),
        ('electronics', 'electronics'),
        ('furniture', 'furniture'),
        ('toys', 'toys'),
        ('books', 'books'),
        ('other', 'other')
    )
    name = models.CharField(max_length=100, blank=False, verbose_name="title")
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField()
    active = models.BooleanField(default=True)
    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES,
        default='other',
        null=True,
        help_text='Select a category for the product'
    )
    image = models.ImageField(upload_to='product_images/', null=True, blank=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['name']
        verbose_name = 'Product'
        verbose_name_plural = 'Products'


class DateTime(models.Model):
    date = models.DateField()
    time = models.TimeField(null=True, blank=True)

    def __str__(self):
        return str(self.date)
