from django.db import models

class MediaItem(models.Model):
    title = models.CharField(max_length=100)
    image = models.ImageField(upload_to='images/', blank=True, null=True)
    video = models.FileField(upload_to='videos/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    # 👇 Likes/Dislikes Counters
    likes = models.IntegerField(default=0)
    dislikes = models.IntegerField(default=0)

    def __str__(self):
        return self.title

# 👇 Naya Table: Comments
class Comment(models.Model):
    # Kis post par comment hua? (Link)
    # related_name='comments' ka faida: Hum MediaItem se uske comments nikal sakenge
    media_item = models.ForeignKey(MediaItem, on_delete=models.CASCADE, related_name='comments')
    
    author = models.CharField(max_length=50) # Comment karne wale ka naam
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.author}: {self.text[:20]}"