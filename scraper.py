import pymupdf as pdf
import requests
import re

url = "https://www.cambridgeinternational.org/Images/745758-june-2026-zone-3-timetable.pdf"
pdf_file = requests.get(url)
document = pdf.open(stream = pdf_file.content, filetype = "pdf")
found_text = False

print(document)
out = open("output.txt", "w")
for page in document[1:]:
    if "Syllabus view (A–Z)" in page.get_text():
        found_text = True
    else:
        continue

    if found_text == True:
        width = page.rect.width
        height = page.rect.height
        lbox = pdf.Rect(0, 0, width/2, height) # takes opposite corners (left edge, top edge, right edge, bottom edge)
        rbox = pdf.Rect(width/2, 0, width, height)

        for box in [lbox, rbox]:
            tabs = page.find_tables(clip = box)
            for table in tabs.tables:
                for row in table.extract():
                    if row[1] is not None:
                        if re.match(r"^\d{4}/\d{2}",row[1].strip()):
                            print(row)
                            out.write(str(row)+"\n")



out.close()


