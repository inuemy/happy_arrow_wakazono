from django.db import models

class Gallery(models.Model):
    title = models.CharField("タイトル", max_length=100)
    description = models.TextField("本文", blank=True)
    image = models.ImageField("画像", upload_to="gallery/")

    created_at = models.DateTimeField("作成日時", auto_now_add=True)
    updated_at = models.DateTimeField("更新日時", auto_now=True)

    def __str__(self):
        return self.title
