from paddleocr import PaddleOCR

# Initialisation
ocr = PaddleOCR(
    use_angle_cls=True
)

def extract_text(image_path):
    """
    Extraire le texte brut d'un document """

    result = ocr.ocr(image_path, cls=True)
    extracted_lines = []

    for line in result:
        for word in line:
            text = word[1][0]
            extracted_lines.append(text)
    
    return extracted_lines