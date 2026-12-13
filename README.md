# OpenRAM D4 — R24 strict engineering candidate

**Native ERC/DRC/connectivity/parity PASS; manufacturing HOLD.**

Current PCB: `project/OpenRAM_D4_R09.kicad_pcb` (historical internal filename retained); SHA256 `6bc6bb46bf8adedd6b2b2b98de44850c549056580f1dd733d65ca2314bf73165`. [Native KiCad 10.0.8 verification](https://github.com/RV-crtl/OpenRAM/actions/runs/49130637419) passed: 0 ERC, 0 DRC, 0 unconnected items, 0 parity discrepancies, 0 ignored checks. Manufacturing release gate remains failed. See [R24 engineering changes](docs/R24_CLEANUP.md).

Worst modeled clock differential skew 165.867 to 34.247 ps; A0 and A4 direct branch reconstruction; 7 ground stitches; obsolete A4 via and stub removed. Geometry screens only; no DDR4-3200 operating claim. Eight-layer 288-contact full-size DDR4 UDIMM unchanged. Nominal mechanical and pin-map tests passed. No approved BOM substitution, SPD image, manufacturer stack-up, SI/PI or independent manufacturing signoff. Do not fabricate, purchase components, or insert into a host. Main remains the earlier baseline; this branch contains the latest tested candidate.
