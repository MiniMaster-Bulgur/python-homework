class PDFDocument:
    def open(self):
        print("Открыт PDF документ")


class WordDocument:
    def open(self):
        print("Открыт Word документ")


class DocumentFactory:
    def create_document(self, doc_type):
        if doc_type == "pdf":
            return PDFDocument()
        if doc_type == "word":
            return WordDocument()


factory = DocumentFactory()
doc = factory.create_document("pdf")
doc.open()
