from django.db import models

class Loptop(models.Model):
    title = models.CharField(max_length=250)
    model = models.CharField(max_length=250)
    img = models.ImageField(upload_to='laptops/')
    protsessor = models.TextField()
    ram = models.CharField(max_length=50)
    ssd = models.CharField(max_length=50)
    ekran_hajmi = models.CharField(max_length=50)
    bateriya_quvati = models.CharField(max_length=50)
    narx = models.CharField(max_length=50)
    omborda_bormi = models.BooleanField(default=True)

    def __str__(self):
        return self.title
