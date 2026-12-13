# OpenRAM D4

**R11 engineering candidate — HOLD / NOT FOR FABRICATION.**

DDR4 full-size 288-contact UDIMM, single rank x64, 8 GiB base target with conditional 16 GiB density variant. No validated data rate.

[Read R11 measured mechanical and routing audit](docs/R11_audit.md). The R11 change set is committed in engineering/R11_patch.json, with hash-locked application in tools/apply_r11.py and nominal geometry check in tools/mechanical_audit.py.

**Repository source status:** full CAD pair is absent; the patch requires the R10 board. Native workflow cannot pass until the complete source is present. Last native evidence remains R08 (94 open connections); R11 native result unavailable. Never treat patch, geometry or CI infrastructure checks as fabrication approval.

Full local R11 engineering package contains the KiCad project, BOM and detailed test evidence. No release Gerbers until connectivity, manufacturer stack-up, signal/power integrity, SPD, sourcing, assembly and full mechanical requirements are qualified.
