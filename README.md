# SmartScanPro

SmartScanPro is a web-based OCR (Optical Character Recognition) application built using Django.
It allows users to upload an image, extract text from it using OCR technology, edit the extracted text, and download it in multiple formats such as TXT, DOCX, and PDF.

The project focuses on converting images into editable digital text quickly and efficiently using modern image processing techniques.

---

# Features

* Upload image and extract text
* OCR powered text recognition
* Image preprocessing for better accuracy
* Shadow reduction for improved OCR results
* Editable text editor
* Copy extracted text
* Download extracted text as:

  * TXT
  * DOCX
  * PDF
* Modern dark themed UI
* Home page with navigation
* Fast processing

---

# Technologies Used

Backend:

* Python
* Django

OCR Engine:

* Tesseract OCR

Image Processing:

* OpenCV
* NumPy
* Pillow

File Generation:

* python-docx (DOCX download)
* ReportLab (PDF generation)

Frontend:

* HTML
* CSS
* JavaScript

---

# Requirements

Install the following dependencies:

* Python 3.10+
* Django
* pytesseract
* opencv-python
* numpy
* pillow
* python-docx
* reportlab

Also install:

Tesseract OCR

Download from:
https://github.com/tesseract-ocr/tesseract

Install and note the installation path.

Example:

```
C:\Program Files\Tesseract-OCR\tesseract.exe
```

---

# Installation Guide

Follow these steps to run the project.

---

## Step 1 — Clone or Download Project

```
git clone <repository-url>
cd SmartScanPro
```

Or download ZIP and extract.

---

## Step 2 — Create Virtual Environment

Windows:

```
python -m venv venv
```

---

## Step 3 — Activate Virtual Environment

Windows PowerShell:

```
venv\Scripts\activate
```

You should see:

```
(venv) Z:\SmartScanPro>
```

---

## Step 4 — Install Dependencies

```
pip install -r requirements.txt
```

---

## Step 5 — Install Tesseract OCR

Download and install Tesseract OCR.

Then set the path inside `views.py`.

Example:

```
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
```

---

## Step 6 — Run Database Migration

```
python manage.py migrate
```

---

## Step 7 — Run Development Server

```
python manage.py runserver
```

Server will start at:

```
http://127.0.0.1:8000
```

---

# Application Workflow

Home Page
↓
User clicks Start Scanning
↓
Image Upload Page
↓
OCR Processing
↓
Extracted Text Editor
↓
User can Copy or Download Text

---

# OCR Processing Pipeline

The application processes images in the following steps:

1. Image Upload
2. Image Resize
3. Grayscale Conversion
4. Noise Reduction
5. Thresholding
6. Sharpening
7. Shadow Removal
8. Text Extraction using Tesseract OCR

These steps improve OCR accuracy and text detection.

---

# Download Options

Users can download extracted text as:

TXT File
DOCX Document
PDF File

---

# Future Improvements

Possible improvements for the project:

* Drag and drop image upload
* Multi-page PDF OCR
* Camera scanning support
* AI-based text correction
* Language detection (Hindi + English)
* Document edge detection (scanner mode)

---

# Author

Developed by Jeetendra

Diploma in Civil Engineering student interested in software development and AI-based applications.

---

# License

This project is created for educational and learning purposes.
