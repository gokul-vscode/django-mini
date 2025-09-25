from django.contrib import admin
from .models import *   # import your model


admin.site.register(SampleTable)
admin.site.register(ProductCategoryTable)
admin.site.register(ProductDetailTable)

