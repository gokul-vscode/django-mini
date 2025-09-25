from django.db import models




class SampleProductTable(models.Model):
    id = models.AutoField(primary_key=True)
    product_name = models.CharField(max_length=200)
    product_price = models.IntegerField()
    product_image = models.ImageField(upload_to=None, null=True,blank=True)

    def __str__(self):
        return self.product_name
