from django.db import models

class book_db(models.Model): # Ensure this is the name you used
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    published_year = models.IntegerField() # Or models.DateField()
    isbn = models.CharField(max_length=20)

    def __str__(self):
        return self.title