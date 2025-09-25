from django.db import models

# Create your models here.
class SampleTable(models.Model):
    id=models.AutoField(primary_key=True)
    user_name = models.CharField( max_length=500)
    user_mail = models.CharField( max_length=50)

    def __str__(self):
        return self.user_name
    

class ProductCategoryTable (models.Model):
    category_name = models.CharField( max_length=50)

    def __str__(self):
        return self.category_name
    

class ProductDetailTable(models.Model):
    id = models.AutoField(primary_key=True)
    product_name = models.CharField( max_length=150)
    product_image = models.URLField( )
    product_price = models.IntegerField()
    product_category = models.ForeignKey('ProductCategoryTable', on_delete=models.CASCADE)
    
    def __str__(self):
        return self.product_name