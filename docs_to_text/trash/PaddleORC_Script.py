from paddleocr import PaddleOCR
import fitz  # PyMuPDF to handle the PDF pages

# Initialize PaddleOCR (supports 80+ languages)
ocr = PaddleOCR(use_angle_cls=True, lang='en') 

def extract_text_from_scanned_pdf(pdf_path):
    doc = fitz.open(pdf_path)
    full_text = []
    
    for page in doc:
        # Convert page to image (pixmap)
        pix = page.get_pixmap()
        img_bytes = pix.tobytes()
        
        # Run OCR
        result = ocr.ocr(img_bytes, cls=True)
        
        # Extract and join text blocks
        page_text = " ".join([line[1][0] for res in result for line in res])
        full_text.append(page_text)
        
    return "\n\n".join(full_text)

print(extract_text_from_scanned_pdf("APS_Circular_Phd_Students_0.pdf"))