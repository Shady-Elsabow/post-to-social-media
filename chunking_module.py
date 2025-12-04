from typing import List
import re


class ChunkingModule:
    def __init__(self, max_chunk_size: int = 2000, min_chunk_size: int = 100):
        self._max_size = max_chunk_size
        self._min_size = min_chunk_size

    def extract(self, text: str) -> List[str]:
        paragraphs = self._split_paragraphs(text)
        return self._merge_smart(paragraphs)

    def _split_paragraphs(self, text: str) -> List[str]:
        text = text.strip()
        paragraphs = re.split(r'\n\s*\n', text)
        return [p.strip() for p in paragraphs if p.strip()]

    def _merge_smart(self, paragraphs: List[str]) -> List[str]:
        if not paragraphs:
            return []

        chunks = []
        current = ""

        for para in paragraphs:
            if len(para) > self._max_size:
                if current:
                    chunks.append(current.strip())
                    current = ""
                chunks.extend(self._split_large(para))
                continue

            if len(current) + len(para) + 2 <= self._max_size:
                current = f"{current}\n\n{para}" if current else para
            else:
                if current:
                    chunks.append(current.strip())
                current = para

        if current:
            chunks.append(current.strip())

        return self._merge_small(chunks)

    def _split_large(self, text: str) -> List[str]:
        sentences = re.split(r'(?<=[.!?])\s+', text)
        chunks = []
        current = ""

        for sentence in sentences:
            if len(sentence) > self._max_size:
                if current:
                    chunks.append(current.strip())
                    current = ""
                chunks.extend([sentence[i:i+self._max_size] for i in range(0, len(sentence), self._max_size)])
                continue

            if len(current) + len(sentence) + 1 <= self._max_size:
                current = f"{current} {sentence}" if current else sentence
            else:
                if current:
                    chunks.append(current.strip())
                current = sentence

        if current:
            chunks.append(current.strip())

        return chunks

    def _merge_small(self, chunks: List[str]) -> List[str]:
        if not chunks:
            return []

        merged = []
        i = 0

        while i < len(chunks):
            chunk = chunks[i]

            if len(chunk) < self._min_size and i + 1 < len(chunks):
                if len(chunk) + len(chunks[i + 1]) + 2 <= self._max_size:
                    chunk = f"{chunk}\n\n{chunks[i + 1]}"
                    i += 1

            merged.append(chunk)
            i += 1

        return merged
