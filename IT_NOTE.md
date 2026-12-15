# PDF Eszköz – műszaki leírás IT részére / Technical note for IT

## Röviden (HU)
- **Egyetlen statikus HTML-oldal**, szerveroldali kód nincs. A PDF-feldolgozás teljes egészében a felhasználó böngészőjében, a saját eszközén fut.
- **A fájlok nem hagyják el az eszközt.** Nincs feltöltés, nincs analitika, nincs süti, nincs külső szkript vagy betűtípus.
- Ezt a lapba épített **Content-Security-Policy** kényszeríti ki: a lap csak a saját címéről tölthet be bármit (`default-src 'self'`, `connect-src 'self' blob: data:`), űrlapot nem küldhet (`form-action 'none'`), referrert nem ad át.
- Helyben tárolt adatok (csak a böngészőben, a felhasználó eszközén):
  - választott nyelv (`localStorage`);
  - a kiválasztott mentési mappa engedélye (IndexedDB, csak PC-n, a böngésző kezeli);
  - aláírás/bélyegző képe **csak akkor**, ha a felhasználó bekapcsolja a „Megjegyzés ezen az eszközön” opciót – alapból ki van kapcsolva, és egy gombbal törölhető.
- Offline működés: egy service worker kizárólag az alkalmazás saját 5 fájlját tárolja (index.html, manifest, 2 ikon, sw.js).

## Summary (EN)
- **One static HTML page**, no server-side code. All PDF processing happens in the user's browser on their own device.
- **Files never leave the device.** No uploads, no analytics, no cookies, no third-party scripts or fonts.
- Enforced by an embedded **Content-Security-Policy**: the page may only load from its own origin (`default-src 'self'`, `connect-src 'self' blob: data:`), cannot submit forms (`form-action 'none'`), sends no referrer.
- Local storage (browser only, on the user's device): chosen language; the chosen save-folder handle (IndexedDB, PC only, permission managed by the browser); the signature/stamp image **only if** the user turns on "Remember on this device" (off by default, one-click delete).
- Offline: a service worker caches only the app's own 5 files.

## Page numbers and watermark (v2.0)
Page numbers use the standard PDF Helvetica font. The watermark text is drawn by the device's own fonts into an image and placed semi-transparently on the page, so every language's accents work without embedding extra font files.

## Document scanning (v2.1)
Photos are straightened and cleaned up entirely on the device with the app's own code (edge detection, perspective correction, background normalisation). No extra library and no network access are involved. The original photo is kept in memory only while the app is open, so the page can be re-cropped.

## Sending (v2.2)
The Send button hands the finished PDF to the operating system's own share menu (Web Share API), so the user picks Outlook, Teams, etc. The app itself never transmits the file. Where sharing is unavailable it downloads the file and opens a `mailto:` draft without attachment.

## Receiving files and smaller files (v2.3)
When installed, the app registers as a share target (Android) and as a PDF/image file handler (Edge/Chrome on Windows). Shared files are handed to the app's own service worker, stored temporarily in the browser's local database on the device and loaded immediately; nothing is sent to a server. The "smaller file" option re-renders photo/scan-only pages as compressed JPEG on the device; text pages are left untouched.

## Text, highlight, forms, JPG (v2.4)
Text boxes and filled-in form values are drawn onto the page as images rendered by the device's own fonts (so all accents print correctly); filled form fields are then removed from the file. Highlights are semi-transparent rectangles. JPG export renders pages on the device at 200 dpi.

## Outlook Classic (v2.4.1)
On PCs, Send can create a standard email draft file (.eml with the `X-Unsent: 1` header) containing the PDF. The user opens it and Outlook Classic shows a new, unsent message. Nothing is sent automatically; the file never leaves the PC until the user presses Send in Outlook. Requires .eml files to be associated with Outlook (the default when Outlook is installed).

## Search, smart names, redaction (v2.5)
Text for search and file-name suggestions is read from the PDFs on the device. Redaction rasterises the affected page on the device (200 dpi) with the covered areas painted black, so the covered text/images are not present in the output file. Crop margins set the page's CropBox/MediaBox (non-destructive).

## Embedded open-source libraries
| Library | Version | Licence | Purpose |
|---|---|---|---|
| pdf-lib | 1.17.1 | MIT | building/editing PDFs |
| pdf.js (pdfjs-dist, legacy build) | 5.4.394 | Apache-2.0 | page previews |
| fflate | 0.8.2 | MIT | ZIP for split results |
| SortableJS | 1.15.6 | MIT | drag-to-reorder |

pdf.js 5.4.394 (legacy build for older phone browsers; 6.5 was rolled back because it rendered fax-compressed (CCITT) scans almost blank) and additionally runs with `isEvalSupported: false`. Fillable PDF forms are flattened by default when saving (user can switch this off), so typed-in data is preserved in the output.

## Hosting options
- Current: GitHub Pages (public repository; the code contains no company data).
- Company-wide: any static web server / intranet. Copy the 5 files (`index.html`, `manifest.webmanifest`, `sw.js`, `icon-192.png`, `icon-512.png`). HTTPS is required for offline/app installation.
- The `index.html` file alone also works when opened locally (file://), without installation.

## Browser features used
File input & camera (`<input type="file" capture>`), Canvas, Web Workers (from a local blob), File System Access API (PC, Edge/Chrome; optional), Web Share API (phones; optional), Service Worker.
