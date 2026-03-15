documents = {}

def save_document(code, path):
    documents[code] = path

def get_document(code):
    return documents.get(code)