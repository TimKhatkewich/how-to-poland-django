from django.db import models

class Initiative(models.Model):
    class Category(models.TextChoices):
        KONKURS = 'KONKURS', 'Konkurs'
        STAZ = 'STAZ', 'Staż / Praktyki'
        WOLONTARIAT = 'WOLONTARIAT', 'Wolontariat'
        PROJEKT = 'PROJEKT', 'Projekt Społeczny'
        WYDARZENIE = 'WYDARZENIE', 'Wydarzenie Lokalne'
        INNE = 'INNE', 'Inne'

    title = models.CharField(max_length=100)
    category = models.CharField(
        max_length=100,
        choices=Category.choices,
        default=Category.INNE,
        verbose_name='Kategoria')
    content = models.TextField()
    is_featured = models.BooleanField(default=False)
    city = models.CharField(max_length=100)
    image = models.ImageField(upload_to='initiatives/%Y/%m/%d', null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    likes = models.IntegerField(default=0, verbose_name='Polubienia') 
    end_date = models.DateTimeField(null=True, blank=True, verbose_name='Data zakończenia')

    def __str__(self):
        return self.title