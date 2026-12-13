# R24 — obsolete A4 stub removal and improved return stitching

**Engineering HOLD.** R21 native pass: https://github.com/RV-crtl/OpenRAM/actions/runs/49129685777 . R22 had zero opens and one obsolete A4 via; R23 removed it, added seven GND stitching vias and native check then exposed one dangling track. R24 removes the entire unused five-segment A4 leaf chain (7.33715 mm), without changing the still-active branch junction or pad assignments. Geometric regression preserves all 8332 surviving copper objects' connectivity groups. Current PCB SHA256: 6bc6bb46bf8adedd6b2b2b98de44850c549056580f1dd733d65ca2314bf73165; Git blob 3fd000ef262c70656a1af0904e0e6ea45b98d323. Native run: https://github.com/RV-crtl/OpenRAM/actions/runs/49130637419 .

| Screen | R20 | R24 |
|---|---:|---:|
| Worst nominal clock differential skew (ps) | 165.867 | 34.247 |
| Worst absolute modeled A0-clock offset (ps) | 398.927 | 53.726 |
| Worst absolute modeled A4-clock offset (ps) | 299.769 | 109.932 |
| Worst positive synchronous CA-clock offset (ps) | 398.927 | 366.062 |
| Worst nearest ground via among 8 selected transitions (mm) | 10.294 | 1.982 |
| Total planar track length (mm) | 8458.155 | 8439.377 |
| Track segments | 5808 | 5853 |
| Vias | 1137 | 1146 |

All 88 data and 240 multi-drop paths resolve. Five hypothetical outer/inner permittivity corners reduce the worst clock skew from 156.846–174.408 ps to 30.840–53.191 ps. Geometry-only; no actual dielectric, coupling, impedance, PDN or measured timing evidence. Clock and command/address branching is not yet a qualified fly-by network. R20 design rules are unchanged; native checks must confirm all new ground via plane connections. Nominal mechanics 16/16, 288 edge pins, 633 DRAM/SPD reference assignments, BOM 220/220 pass. Eight software tests pass. No approved BOM substitutions, SPD binary, manufacturing release or purchase.
