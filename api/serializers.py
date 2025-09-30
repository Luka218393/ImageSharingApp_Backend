from rest_framework import serializers
from .models import FileContext



class FileSerializer (serializers.ModelSerializer):
    class Meta:
        model = FileContext
        fields = ["creator_name","gallery_id", "file_url", "thumbnail_url"]
        
        