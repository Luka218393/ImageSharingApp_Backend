from os import path, makedirs
from PIL import Image as pillow
from django.conf import settings
from uuid import uuid4
import subprocess


# Function saves image and creates thumbnail for it
def saveImage(request_image, gallery_id):
    
    imageUUID, extension = uuid4(), request_image.content_type.split("/")[1]
    image, thumbnail = None, None

    try:
        image = pillow.open(request_image)              
    except: 
        return "Failed to open image"
    

    thumbnail = image.copy()
    thumbnail.thumbnail((640, (640 * image.height / image.width)))

    image_path = path.join("media", "images", gallery_id, f"{imageUUID}.{extension}")
    thumbnail_path= path.join("media", "thumbnails", gallery_id, f"{imageUUID}.{extension}")

    try:
        image.save(image_path)
        thumbnail.save(thumbnail_path)
    except:
        print("Failed to save images")
        return "Failed to save images"
    
    return (image_path, thumbnail_path)

# Save video and create thumbnail
def saveVideo(request_video, gallery_id):
    videoUUID = uuid4()
    video_path = path.join("media", "videos", gallery_id, f"{videoUUID}.mp4")
    thumbnail_path = path.join("media", "thumbnails", gallery_id, f"{videoUUID}.jpg")

    try:
        with open(video_path, "wb") as fd:
            fd.write(request_video.read())
    except Exception as e:
        print("Failed to save video:", e)
        return "Failed to save video"

    try:#Adjust if needed
        subprocess.call([
            "ffmpeg",
            "-i", video_path,
            "-ss", "00:00:01.000",
            "-vframes", "1",
            thumbnail_path
        ])
    except Exception as e:
        print("Failed to create thumbnail:", e)
        return "Failed to create thumbnail"
    
    return (video_path, thumbnail_path)