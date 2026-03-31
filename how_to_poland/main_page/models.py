from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name='Nazwa kategorii')

    class Meta:
        verbose_name = 'Kategoria'
        verbose_name_plural = 'Kategorie'

    def __str__(self):
        return self.name

class Initiative(models.Model):
    title = models.CharField(max_length=100)
    category = models.ForeignKey(
        Category, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        verbose_name='Kategoria'
    )
    content = models.TextField()
    is_featured = models.BooleanField(default=False, verbose_name='Wyróżniona')
    is_approved = models.BooleanField(default=False, verbose_name='Zatwierdzone')
    city = models.CharField(max_length=100)
    image = models.ImageField(upload_to='initiatives/%Y/%m/%d', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    likes = models.IntegerField(default=0, verbose_name='Polubienia') 
    end_date = models.DateTimeField(null=True, blank=True, verbose_name='Data zakończenia')

    def __str__(self):
        return self.title