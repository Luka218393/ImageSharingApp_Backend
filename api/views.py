from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import FileContext, Gallery
from .serializers import FileSerializer
from PIL import Image as pillow
from django.conf import settings
from os import path, walk, remove
from .filesaving import saveImage, saveVideo
import io
import zipfile
from django.http import HttpResponse


"""
Returns a list of ImageContext dicts
"""
@api_view(["GET"])
def getGalleryFiles(request, gallery_id):
    files = [file.convert_to_dict() for file in FileContext.objects.filter(gallery_id = gallery_id)[::-1][:]]    
    return Response(files)


"""
Request that saves an image

creator_name: string
image_url: string
gallery_id: string
"""
@api_view(["POST"])
def postImage(request):
    data = request.data
    
    print(data)
    
    serializer = FileSerializer(data = data)

    if serializer.is_valid():
        serializer.save()       
    else: 
        print (serializer.errors)
        return Response("ERROR while saving the image")
    return Response("Success")


"""
Request that saves an video

creator_name: string
video: File
gallery_id: string
"""
@api_view(["POST"])
def postVideo(request):
    data = request.data
    video = data.pop("video")[0]
    
    paths = saveVideo(request_video=video, gallery_id=data["gallery_id"])
    print("\n", paths)
    if type(paths) == type(""):
        return Response({"ERROR": paths})
    
    data["file_url"] = paths[0]
    data["thumbnail_url"] = paths[1]
        
    serializer = FileSerializer(data = data)

    if serializer.is_valid():
        print("Saveable Video")
        serializer.save()       
    else: 
        print (serializer.errors)
        return Response("ERROR while saving the image")
    return Response("Success")


"""
Returns a zip file with all images from a gallery (for download)
"""
@api_view(["GET"])
def download_files_zip(request, gallery_id):
    images_path = path.join(settings.MEDIA_DIR, "images", gallery_id)
    videos_path = path.join(settings.MEDIA_DIR, "videos", gallery_id)

    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as zip_file:
        for root, dirs, files in walk(images_path):
            for file in files:
                file_path = path.join(root, file)
                arcname = path.relpath(file_path, images_path)
                zip_file.write(file_path, arcname)
                
        for root, dirs, files in walk(videos_path):
            for file in files:
                file_path = path.join(root, file)
                arcname = path.relpath(file_path, videos_path)
                zip_file.write(file_path, arcname)

    buffer.seek(0)

    response = HttpResponse(buffer, content_type="application/zip")
    response['Content-Disposition'] = 'attachment; filename=images.zip'
    return response


# Add delete video
@api_view(["DELETE"])
def deleteFile(request, file_id):
    
    try:
        file = FileContext.objects.filter(id = file_id)[0]
        fileURL, thumbnailURL = file.file_directory()
        print(fileURL, thumbnailURL)
        remove(fileURL)
        remove(thumbnailURL)
        file.delete()
    except: 
        print("ERROR")
        return Response("Failed to delete image")

    return Response("Success")


@api_view(["GET"])
def getGallery(request, gallery_id):
    gallery = Gallery.objects.filter(id = gallery_id)[0].convert_to_dict()
    return Response(gallery)

