AMINE PS4 — PS4 WebKit 14.05
================================

Branding: AMINE / Amine PS4.
The package preserves the existing exploit and GoldHEN payload files.

Deployment:
1. Extract this ZIP.
2. Upload the contents of the Amine-PS4 folder to the GitHub Pages repository root.
3. Ensure index.html, sw.js, rpc_worker.js, goldhen.bin and manifest.webmanifest are at that same root.
4. Open the HTTPS GitHub Pages URL once while online so the service worker can cache its shell.
5. If an older page remains visible, clear site data for the GitHub Pages domain or unregister its old service worker, then reload.

Important audit findings:
- The synchronous XHR responseType=arraybuffer call was removed; synchronous document XHR does not permit changing responseType. The existing byte-preserving text fallback remains.
- This ZIP does NOT contain f.ttf. The exploit page requests f.ttf; add the exact matching font asset from the original working 14.05 source before expecting that stage to run.
- Static checks cannot prove kernel exploit success. A live PS4 test is required.
- The screenshot showed X1408S-S1 MISS and overall FAIL. This is an exploit-stage failure, not a remaining branding string.
- Offline support requires HTTPS or localhost and one successful online cache warm-up; file:// does not support service workers.
