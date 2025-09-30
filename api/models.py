from django.db import models
from django.conf import settings
import uuid
import json
from os import path


class Gallery (models.Model):
    id = models.UUIDField(default = uuid.uuid4, unique=True, primary_key=True)
    creator_id = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete = models.CASCADE, null = True,  blank = True, default=None, related_name="user_galery")#remove blank
    title = models.CharField(max_length=50, default = "Untitled", blank = False, null = False)
    description = models.CharField(max_length=200, default = "", blank = False, null = False)
    created = models.DateTimeField(auto_now=True)

    def convert_to_dict(self):
        data = {
            "id": str(self.id),
            "creator_id": str(self.creator_id),
            "title": self.title,
            "description": self.description
        }
        return data

    def __str__(self):
        return str(self.id)


# Context of the image or the video
# Note that id and filename of file is not the same uuid
class FileContext (models.Model):
    id = models.UUIDField(default = uuid.uuid4, unique=True, primary_key=True)
    gallery_id = models.ForeignKey(Gallery, on_delete = models.CASCADE, related_name="gallery_images")
    file_url = models.CharField(max_length=200, blank = False, null = False)     #Example: media/images/b692b01c-8f3f-4c8d-94d6-557d6b75031e/0c391fb3-7702-4098-aae6-9f37b2389764.jpeg 
    thumbnail_url = models.CharField(max_length=200, blank = False, null = False)
    creator_name = models.CharField(max_length=50, blank = False, null = False)
    created = models.DateTimeField(auto_now=True)
    
    def convert_to_dict(self):
        data = {
            "id": str(self.id),
            "gallery_id": str(self.gallery_id),
            "creator_name": self.creator_name,
            "file_url": self.file_url,
            "thumbnail_url": self.thumbnail_url ,
            "extension": "." + self.file_url.split(".")[1],
            "created": str(self.created.timestamp() * 1000)
        }
        return data
    
    def file_directory(self):
        return path.join(settings.BASE_DIR, self.file_url), path.join(settings.BASE_DIR, self.thumbnail_url)        
    
    def __str__(self):
        return str(self.id) + self.file_url + "this is string reprezentation of the object"
    