# Image Metadata Research Tool
import PIL.Image
import PIL.ExifTags

def get_exif_data(image_path):
    img = PIL.Image.open(image_path)
    exif_data = img._getexif()
    if exif_data:
        for tag, value in exif_data.items():
            tag_name = PIL.ExifTags.TAGS.get(tag, tag)
            print(f"{tag_name}: {value}")

# Bu script, fotoğraflardaki tarih ve cihaz yalanlarını 
# saniyeler içinde ortaya çıkarmak için tasarlanmıştır.