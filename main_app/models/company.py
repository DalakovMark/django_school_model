# from django.core.exceptions import ValidationError
# from django.db import models
#
# from .course import Course
#
#
# class Company(models.Model):
#     objects  = models.Manager()
#     class Meta:
#         db_table =  'it_company'
#
#     name = models.CharField(null= False)
#     address = models.CharField(null=False)
#     email = models.EmailField(null=False)
#     tax_code = models.CharField(null=False)
#
#
#     def save(self, *args, **kwargs):
#         if not self.pk and Company.objects.exists():
#             raise ValidationError('There can be only one Company instance,')
#         return  super(Company, self).save(*args, **kwargs)
#
#     def __str__(self):
#         return self.name
