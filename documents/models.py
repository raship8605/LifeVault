from django.db import models
from django.contrib.auth.models import User

# Create your models here.


# 1. Document Category
class Category(models.Model):
    category_name = models.CharField(max_length=100)

    def __str__(self):
        return self.category_name


# 2. Document
class Document(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)

    title = models.CharField(max_length=200)
    file = models.FileField(upload_to='documents/')
    upload_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


# 3. Extracted Data
class ExtractedData(models.Model):
    document = models.OneToOneField(Document, on_delete=models.CASCADE)

    holder_name = models.CharField(max_length=150, blank=True)
    issue_date = models.DateField(null=True, blank=True)
    expiry_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.document.title



class ExtractedData(models.Model):

    document = models.OneToOneField(
        Document,
        on_delete=models.CASCADE
    )

    holder_name = models.CharField(
        max_length=150,
        blank=True
    )

    email = models.EmailField(
        blank=True,
        null=True
    )

    phone = models.CharField(
        max_length=20,
        blank=True,
        null=True
    )

    extracted_dates = models.JSONField(
        default=list,
        blank=True
    )

    issue_date = models.DateField(
        null=True,
        blank=True
    )

    expiry_date = models.DateField(
        null=True,
        blank=True
    )

    def __str__(self):
        return self.document.title
