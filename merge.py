from pypdf import PdfWriter

merger = PdfWriter()

pdfs = ["ssc.pdf", "voter.pdf"]

for pdf in pdfs:
    merger.append(pdf)

merger.write("merged.pdf")
merger.close()