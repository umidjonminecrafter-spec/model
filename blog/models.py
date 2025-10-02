from django.db import models

# Create your models here.
# class oquvchi(models.Model):
#     ismi = models.CharField(max_length=20)
#     familiya = models.CharField(max_length=20)
#     yosh = models.IntegerField()
#     jins = models.BooleanField()
#
#     def __str__(self):
#         return self.ismi

class biznesmen(models.Model):
    ismi = models.CharField(max_length=20)
    familiya = models.CharField(max_length=20)
    yosh = models.IntegerField()
    biznesyili = models.CharField(max_length=20)
    yashashjoyi = models.CharField(max_length=43)

    def __str__(self):
        return self.ismi

