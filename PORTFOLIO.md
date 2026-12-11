# Portfolio website

Static French-language portfolio in docs/; no backend, analytics, external fonts or private contact details. Selected project evidence refers to actual CI runs. The current editorial design uses the approved warm palette (#F3E7D6, #D8C5AD, #A68A6D, #2B2B2B, #0B0B0B). The portrait is the user-supplied photograph resized to 540 × 659 WebP (upper-body crop), with no facial retouching. The website uses local typography and assets. The browser test checks portrait loading, layout and navigation across four viewport widths. Professional experience is summarized without internal data or code. Projects requiring credential rotation or confidentiality/licensing review are not highlighted.

Preview locally: `python -m http.server 8000 --directory docs --bind 127.0.0.1`, then open http://127.0.0.1:8000.

To publish on GitHub Pages: repository Settings → Pages → Build and deployment → Deploy from a branch → main → /docs → Save. The expected project-site URL is https://aminegumi.github.io/aminegumi/ once Pages is enabled and deployed. Verify deployment before sharing. The browser workflow checks local previews and the actual public URL. On main it checks deployed HTML, CSS and portrait hashes against the repository. Visual review of the screenshot is separate from automated layout checks.

The full CV, phone number and private email are not published. Individual project contributions and professional descriptions should be confirmed before external presentation.