#!/bin/sh
# Word positions for every question paper and mark scheme (input to tools/regions.py)
cd "$(dirname "$0")/.." && mkdir -p bbox
for f in past-papers/ocr-a-h230/paper-*/*-qp.pdf past-papers/ocr-a-h230/paper-*/*-ms.pdf past-papers/ocr-a-h230/paper-*/*-qpms.pdf; do
  pdftotext -bbox-layout "$f" "bbox/$(basename "$f" .pdf).html"
done
