# PDF Eszköz – test checklist (v2.5.0)

Tick each item on each device. Note the phone model and browser for anything that fails.

| # | Test | PC (Edge/Chrome) | iPhone (Safari) | Android (Chrome) |
|---|---|---|---|---|
| 1 | Open the page; language is picked automatically; HU/EN/CZ/SK switch works | ☐ | ☐ | ☐ |
| 2 | Add 2–3 PDFs at once; page previews appear | ☐ | ☐ | ☐ |
| 3 | Add a JPG/PNG; it becomes an A4 page | ☐ | ☐ | ☐ |
| 4 | **Take photo** (phones): photo becomes a page | – | ☐ | ☐ |
| 5 | Reorder pages by dragging (phones: press and hold, then drag) | ☐ | ☐ | ☐ |
| 6 | Rotate one page; rotate several selected pages left/right | ☐ | ☐ | ☐ |
| 7 | Delete one page; delete several selected pages | ☐ | ☐ | ☐ |
| 8 | **Save as PDF**: file name suggested (`…_osszefuzott_DATE.pdf`), editable, result opens correctly | ☐ | ☐ | ☐ |
| 9 | **Save selected**: only the selected pages, name like `…_2-4.pdf` | ☐ | ☐ | ☐ |
| 10 | **Split** – each page / ranges `1-3, 5` / every 2 pages → ZIP with correct files | ☐ | ☐ | ☐ |
| 11 | Split with a wrong range (e.g. `1-999`) shows an error | ☐ | ☐ | ☐ |
| 12 | Signature: draw one with finger/mouse, place it, size slider works, it appears in the saved PDF in the right spot | ☐ | ☐ | ☐ |
| 13 | Stamp: upload a scanned stamp, white background removed, placed correctly | ☐ | ☐ | ☐ |
| 14 | Signature on a **rotated** page lands upright in the saved PDF | ☐ | ☐ | ☐ |
| 15 | "Remember on this device": off by default; when on, signature is still there after reload; **Forget** removes it | ☐ | ☐ | ☐ |
| 16 | PC: **choose save folder** once; files go straight there; still remembered after reopening | ☐ | – | – |
| 17 | PC: split as **separate files** into the folder | ☐ | – | – |
| 18 | Phones: **Share** opens the share menu (Teams / Outlook / OneDrive / WhatsApp); **Download** also works | – | ☐ | ☐ |
| 19 | Phones: add to home screen; open it with **flight mode on** – still works | – | ☐ | ☐ |
| 20 | PC: double-click the downloaded `index.html` with Wi-Fi off – still works | ☐ | – | – |
| 21 | Password-protected PDF shows a clear message (doesn't crash) | ☐ | ☐ | ☐ |
| 22 | Large file: 100–200 pages loads and saves in reasonable time | ☐ | ☐ | ☐ |
| 23 | **Undo**: delete a page → "Undo" in the message brings it back; the Undo button (PC: Ctrl+Z) reverses rotate / reorder / signature changes | ☐ | ☐ | ☐ |
| 24 | **Large preview** (⤢ on a page): next/previous, swipe on phones, pinch to zoom, rotate and sign from there | ☐ | ☐ | ☐ |
| 25 | Reopen ✍ on a signed page: signatures can be moved, resized and removed (×); a second one can be added | ☐ | ☐ | ☐ |
| 26 | Signatures are visible on the page previews | ☐ | ☐ | ☐ |
| 27 | A PDF with **fillable fields**: the "lock fields" option appears when saving; typed-in values are still there in the saved file | ☐ | ☐ | ☐ |
| 28 | **Page numbers**: each position, format `1` / `1 / N` / `- 1 -`, start number, "no number on first page"; visible on previews and in the saved PDF | ☐ | ☐ | ☐ |
| 29 | **Watermark**: presets and own text (with accents, e.g. ŐŰ / ČŘ), diagonal / horizontal, colour, strength, "first page only" | ☐ | ☐ | ☐ |
| 30 | Page numbers and watermark on a **rotated** / landscape page sit in the right place | ☐ | ☐ | ☐ |
| 31 | Split with page numbers: each file starts from the start number | ☐ | ☐ | ☐ |
| 33 | **Scan**: photo of a document on a table → editor opens, corners found automatically (or warning + drag them by hand) | – | ☐ | ☐ |
| 34 | Steep angle photo of an A4 sheet comes out straight and in A4 proportions | – | ☐ | ☐ |
| 35 | Looks: Original / Enhanced (shadows gone, stamp colour kept) / Greyscale / Black & white; last choice remembered | ☐ | ☐ | ☐ |
| 36 | **Next page 📷** loop: scan 3 pages in a row without leaving the camera flow | – | ☐ | ☐ |
| 37 | ✂ on a photo page: re-crop or change the look later; "Keep as photo" still works | ☐ | ☐ | ☐ |
| 38 | Long receipt / small label keeps its own proportions (not stretched to A4) | – | ☐ | ☐ |
| 39 | **Küldés** (whole document): share menu opens; Outlook / Teams / WhatsApp / Gmail receive the PDF with the right name, nothing in Downloads | ☐ | ☐ | ☐ |
| 40 | **Kijelöltek küldése**: only the selected pages are sent | ☐ | ☐ | ☐ |
| 41 | Optional message arrives in the email body (Outlook / Gmail); subject = file name | ☐ | ☐ | ☐ |
| 42 | Offline HTML file on PC (no share support): "Letöltés + e-mail" downloads the file and opens a new email | ☐ | – | – |
| 43 | **Receive (Android, installed app)**: in Outlook / WhatsApp / Gmail open an attachment → Share → **PDF Eszköz**: app opens with the file loaded (photos go to the scan editor) | – | – | ☐ |
| 44 | **Open with (PC, installed app)**: right-click a PDF → Open with → PDF Eszköz | ☐ | – | – |
| 45 | **Smaller file**: tick it when saving/sending – scanned/photo pages shrink, text pages stay sharp and searchable; size shown | ☐ | ☐ | ☐ |
| 46 | **Date stamp**: "Átvettem: <today>" in blue/black/red, with/without frame; next day it shows the new date | ☐ | ☐ | ☐ |
| 47 | **Templates**: Ajánlat / Bizalmas / Másolat / Nincs apply in one tap; save and delete an own template | ☐ | ☐ | ☐ |
| 48 | **Text box** (✍ → T Szöveg): type text incl. accents, change colour, move, resize; appears in the saved PDF | ☐ | ☐ | ☐ |
| 49 | **Highlight** (✍ → Kiemelés): drag and resize with the corner; text underneath stays readable | ☐ | ☐ | ☐ |
| 50 | **Form filling** (▤ Kitöltés on a fillable PDF): text, multi-line, checkbox, radio, dropdown; accents (ő, ű, č, ř) print correctly; result opens cleanly in Acrobat/Edge | ☐ | ☐ | ☐ |
| 51 | **Save as JPG**: one page → .jpg; several pages → ZIP on PC / all images at once to the share menu on phones (WhatsApp) | ☐ | ☐ | ☐ |
| 52 | PC: **Küldés → Outlook (klasszikus)**: downloads a .eml; opening it starts a new Outlook Classic email with the PDF attached, subject = file name, message in the body | ☐ | – | – |
| 53 | **Suggested file name** in Save/Send for supplier invoices / credit notes / delivery notes | ☐ | ☐ | ☐ |
| 54 | **Redaction (■)**: covered text can't be selected/copied in the saved PDF | ☐ | ☐ | ☐ |
| 55 | **Search (🔍)**: hits highlighted, ▲▼ / Enter steps through, preview opens | ☐ | ☐ | ☐ |
| 56 | Duplicate, blank page, move to position, crop margins (auto + manual) | ☐ | ☐ | ☐ |
| 57 | **Many files one by one (⧉)**: ZIP with smart names; smaller file option | ☐ | ☐ | ☐ |
| 58 | Help (❓) and "What's new" after update | ☐ | ☐ | ☐ |
| 32 | CZ/SK texts checked by a native speaker at HQ | ☑ | | |
