from django.shortcuts import render
from django.core.files.storage import FileSystemStorage
import pytesseract
import cv2
import numpy as np

# Tesseract path
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe"

def home(request):
    return render(request, "ocr/home.html")


def upload_image(request):

    if request.method == "POST" and request.FILES.get("image"):

        image = request.FILES["image"]

        fs = FileSystemStorage()
        filename = fs.save(image.name, image)

        file_url = fs.url(filename)
        file_path = fs.path(filename)

        # Read image
        img = cv2.imread(file_path)

        # Resize image (improves OCR accuracy)
        img = cv2.resize(img, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)

        # Convert to grayscale
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        # Remove noise
        gray = cv2.medianBlur(gray, 3)

        # Apply threshold
        thresh = cv2.threshold(
            gray,
            0,
            255,
            cv2.THRESH_BINARY + cv2.THRESH_OTSU
        )[1]

        # Sharpen image
        kernel = np.array([
            [0,-1,0],
            [-1,5,-1],
            [0,-1,0]
        ])

        sharpen = cv2.filter2D(thresh, -1, kernel)

        # OCR config
        custom_config = r'--oem 3 --psm 6 -l eng+hin'

        # Extract text
        text = pytesseract.image_to_string(sharpen, config=custom_config)

        context = {
            "text": text,
            "image_url": file_url
        }

        return render(request, "ocr/editor.html", context)

    return render(request, "ocr/upload.html")


def remove_shadow(img):

    rgb_planes = cv2.split(img)
    result_planes = []

    for plane in rgb_planes:
        dilated = cv2.dilate(plane, np.ones((7,7), np.uint8))
        bg = cv2.medianBlur(dilated, 21)
        diff = 255 - cv2.absdiff(plane, bg)
        result_planes.append(diff)

    result = cv2.merge(result_planes)
    return result