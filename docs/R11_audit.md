# R11 engineering audit — 2026-12-13

**HOLD / NOT FOR FABRICATION.** The full CAD pair is not yet present in this repository. The hash-locked patch in engineering/R11_patch.json and tools/apply_r11.py reproduce the exact locally tested R11 board from R10; they do not replace the missing base source.

## Manufacturer geometry
Amphenol FCI 10145226 revision E sheet 2: https://cdn.amphenol-cs.com/media/wysiwyg/files/drawing/10145226.pdf
Micron MTA8ATF1G64AZ revision F, figures 5/6: https://www.mouser.com/datasheet/2/671/atf8c1gx64az-1284595.pdf

Local R11 board passed 16 nominal geometry checks: 133.35 x 31.25 x 1.40 mm, 288 fingers, 0.85 mm pitch, 0.60 mm contact width, 5.95 mm gap, key center 72.25 mm from pin-1 end, key width 1.50 mm, depth 3.85 mm, four 2.10 mm latch recesses at elevations 8–11 and 14.6–17.6 mm. No via annulus extends into the contact-height band. This extra band restriction is a conservative project rule, not a claimed manufacturer requirement. Physical mating, hard gold/bevel, full tolerance/profile, assembly height and pinout still require approval.

## Changes
- Relocated VTT via from (88.6,54.6) to (88.0,53.15); no geometric connectivity split, modeled minimum clearance 0.140 mm.
- Added candidate GND plane access for J1 pins 239 and 241, with local SA0 and DQ33 rerouting. Independent regression checked 12,958 surviving objects, zero splits, minimum added modeled clearance 0.14312 mm. Plane refill required. DQ33 timing must be rechecked.
- Seven additional signal routing attempts found no valid path under retained clearances and reference-plane restrictions. Most remaining failures require fan-out-first reconstruction.
- R08 is the last native evidence: 94 opens. R11 estimate 89 only if R09/R10/R11 candidate joins all survive native refill and DRC. No native R11 result.
- R11 PCB SHA256 e19c3b8f79c9352301da3bdee180d8ec1cb88cf8330c8a4e936f84d1e26568ae.

## Release blockers
Source import, native KiCad ERC/DRC/parity and all open connections, ignored-check review, explicit stack-up, timing/SI/PI, qualified BOM and SPD, mechanical and assembly approval. No reduced clearances or via-in-pad manufacturing assumptions were introduced. Do not order PCBs or plug this prototype into a host.
