from pypdf import PdfReader
reader = PdfReader('Week_1_Session_1_Note.pdf')
print('pages', len(reader.pages))
for i, page in enumerate(reader.pages):
    text = page.extract_text() or ''
    print(f'--- PAGE {i+1} ---')
    print(text[:4000])
    print()
