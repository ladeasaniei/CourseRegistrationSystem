
# "c3c36aba3979b638e130aa9ef7cabf3de21b0287"
#user token: "11bc43af78378fb00bd7e2e2a2f11f99fbb4c81e"
from django.db import models

class Course(models.Model):
    name = models.CharField(max_length=200)
    code = models.CharField(max_length=50, unique=True)
    capacity = models.PositiveIntegerField(default=0)
    teacher = models.CharField(max_length=200, blank=True)
    time = models.CharField(max_length=200, blank=True) 

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.code} - {self.name}"

