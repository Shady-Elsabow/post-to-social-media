from paddleocr import PaddleOCR
from PIL import Image
import numpy as np


class PaddleOCRModule:
    def __init__(self, lang: str = 'ar', use_gpu: bool = True, show_log: bool = True):
        self._engine = PaddleOCR(use_angle_cls=True, lang=lang, use_gpu=use_gpu, show_log=show_log)

    def extract(self, image: Image.Image) -> str:
        img_array = np.array(image)
        result = self._engine.ocr(img_array, cls=True)

        if not result or not result[0]:
            return ""

        return "\n".join(line[1][0] for line in result[0])
