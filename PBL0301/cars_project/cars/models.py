from django.db import models

class TBCars(models.Model):
    carname = models.TextField()
    carbrand = models.TextField()
    carmodel = models.TextField()
    carprice = models.TextField()

    class Meta:
        db_table = 'tbcars'  # Nama tabel di database

    def __str__(self):
        return self.carname