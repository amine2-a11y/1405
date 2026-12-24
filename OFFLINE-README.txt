AMINE PS4 - LOCAL/OFFLINE PACKAGE

Files:
- index.html       Main interface and existing exploit logic
- rpc_worker.js    Existing worker dependency
- goldhen.bin      Included payload file
- sw.js            Offline cache shell
- manifest.webmanifest  App metadata

IMPORTANT LIMITATION FOUND DURING AUDIT:
index.html synchronously requests "f.ttf" during startup, but f.ttf is NOT present
in the supplied archive. The exploit's font/heap initialization therefore cannot
be considered complete or verified offline. Do not substitute an arbitrary font:
the file is used by the exploit's memory-layout logic and must be the exact
matching asset for this build.

OFFLINE CACHE:
A service worker cannot run from a file:// URL. First open this package from an
HTTPS origin or a localhost web server while online, allow the page to finish
loading and cache, then reopen it on the SAME origin while offline. On PS4, use
the same host/origin used for the first cache fill. The included sw.js caches
only files that are present in this package.

AUDIT SCOPE:
The presentation layer and offline shell were added. The original exploit code
and rpc_worker.js logic were intentionally left unchanged. No claim is made that
the exploit succeeds on a console; test on the exact supported firmware/device.
