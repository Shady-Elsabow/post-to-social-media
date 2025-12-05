from pdf2image import convert_from_path
from typing import List
from PIL import Image
import logging
import os


class PDFToImagesModule:
    def __init__(self, dpi: int = 300):
        self._dpi = dpi
        self._logger = logging.getLogger(__name__)

    def extract(self, pdf_path: str) -> List[Image.Image]:
        try:
            if not os.path.exists(pdf_path):
                self._logger.error(f"PDF file not found: {pdf_path}")
                raise FileNotFoundError(f"PDF not found: {pdf_path}")

            images = convert_from_path(pdf_path, dpi=self._dpi)
            self._logger.info(f"Converted {len(images)} pages from PDF")
            return images

        except Exception as e:
            self._logger.error(f"PDF conversion failed: {e}")
            raise
