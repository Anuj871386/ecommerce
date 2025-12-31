import re
from PyPDF2 import PdfReader

def analyze_text(text):
    sentences = text.split('.')
    words = text.split()

    