from django.db import models
import uuid

class Category(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=100, unique=True)
    tagline = models.CharField(max_length=255, blank=True, null=True)
    thumbnail = models.ImageField(upload_to='categories/', blank=True, null=True)

    class Meta:
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name

def get_default_metadata():
    return {"quality": "BIS Hallmarked"}

class Product(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    old_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    description = models.TextField()
    category = models.ForeignKey(Category, related_name='products', on_delete=models.CASCADE)
    rating = models.FloatField(default=0)
    reviews_count = models.IntegerField(default=0)
    sizes = models.JSONField(default=list, help_text="List of sizes like [2.4, 2.6]")
    colors = models.JSONField(default=list, help_text="List of colors like ['Gold', 'Silver']")
    materials = models.JSONField(default=list, help_text="List of materials like ['Gold', 'Diamond']")
    main_image = models.ImageField(upload_to='products/main/')
    metadata = models.JSONField(default=get_default_metadata)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

class ProductImage(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    product = models.ForeignKey(Product, related_name='gallery_images', on_delete=models.CASCADE)
    image = models.ImageField(upload_to='products/gallery/')
    alt_text = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return f"Gallery image for {self.product.name}"
