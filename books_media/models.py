from django.db import models

# Create your models here.

class Book(models.Model):
    class Genre(models.TextChoices):
        SHORT_STORY='SHORT STORY'
        GRAPHIC_NOVELS='GRAPHIC NOVELS'
        WESTERN='WESTERN'
        LITERARY_FICTION='LITERARY FICTION'
        SELF_HELP='SELF HELP'


    bookname=models.CharField(max_length=30)
    authorname=models.CharField(max_length=64)
    synopsis=models.CharField(blank=True, null=True ,default='Stroy Didn\'t Mention Check Will Future' ,max_length=50)
    genre=models.TextField(choices=Genre.choices)

    class Meta:
        db_table='books_synopsis'
    
