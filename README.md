# Amine PS4 — GitHub Pages / Offline package

## Publish to GitHub Pages
1. Extract this ZIP. The `index.html` file is at the extracted folder root.
2. Upload **the contents of this folder** to the root of your GitHub repository (not the ZIP's containing folder).
3. In GitHub: Settings → Pages → Deploy from a branch → `main` → `/ (root)`.
4. Open the published HTTPS page while the PS4 is online and wait until the Cache row reports Cached/Up to date before disconnecting.

## Offline limits
- The first visit and first complete cache download require a working internet connection and DNS.
- Offline reopening is possible only if the PS4 browser supports Application Cache and the first download completed successfully.
- Application Cache is legacy browser technology. This package cannot force it to work if the PS4 browser or host rejects it.
- The PS4 exploit itself is not guaranteed by a successful cache download; test only on a supported firmware.
- DiamondX is restricted to its documented PS4 firmware range (9.00–14.02).

## Local host
The optional `diamondx/host.py` helper serves the complete project root over local HTTPS. It is not required for GitHub Pages.

See `AUDIT-OFFLINE-REV23.txt` for the checks performed and limitations.
