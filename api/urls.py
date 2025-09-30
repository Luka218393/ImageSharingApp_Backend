from django.urls import path
from . import views

urlpatterns = [
    path("image/", views.postImage),
    path("video/", views.postVideo),
    
    path("gallery/<str:gallery_id>/", views.getGallery),
    path("gallery/content/<str:gallery_id>/", views.getGalleryFiles),
    
    path("download/<str:gallery_id>/", views.download_files_zip),
    path("delete/file/<str:file_id>/", views.deleteFile),

]
