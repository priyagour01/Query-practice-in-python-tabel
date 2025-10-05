from django.db import models

# Create your models here.
class Student(models.Model):
    Name = models.CharField(max_length=50)
    Email =models.EmailField()
    City =models.CharField(max_length=50)

    class Meta:
        db_table = "Student"

    # def __str__(self):
    #     return self.Name + " " + self.Email + " " + self.City    
    def __str__(self):
        return self.Name   #str(self.contact)  