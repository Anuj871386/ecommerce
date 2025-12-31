from django.db import models

# Create your models here.
class FileSummary(models.Model):
    file = models.CharField(upload_to='upload/')
    file_type = models.CharField(max_length=20)

    num_images = models.IntegerField(default=0)
    num_sentences = models.IntegerField()
    num_words = models.IntegerField()
    num_charecters = models.IntegerField()
    num_uppercase_words = models.IntegerField()

    created_at = models.DateTimeField(auto_now_add=True)