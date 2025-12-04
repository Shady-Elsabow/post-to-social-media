from pdf2image import convert_from_path
from typing import List
from PIL import Image


class PDFToImagesModule:
    def __init__(self, dpi: int = 300):
        self._dpi = dpi

    def extract(self, pdf_path: str) -> List[Image.Image]:
        return convert_from_path(pdf_path, dpi=self._dpi)
