import face_recognition

def compare_faces(selfie_path, document_path, threshold=0.6):
    """
    Compare un selfie avec la photo d'un document
    """
    selfie_image = face_recognition.load_image_file(selfie_path)
    doc_image = face_recognition.load_image_file(document_path)

    selfie_encodings = face_recognition.face_encodings(selfie_image)
    doc_encodings = face_recognition.face_encodings(doc_image)

    if not selfie_encodings or not doc_encodings:
        return {
            "match": False,
            "score": None,
            "reason": "No face detected"
        }

    distance = face_recognition.face_distance(
        [doc_encodings[0]],
        selfie_encodings[0]
    )[0]

    return {
        "match": distance < threshold,
        "score": round(1 - distance, 3),
        "distance": round(distance, 3)
    }


