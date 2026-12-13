# OpenRAM D4 — R25 strict engineering candidate

**Native ERC/DRC/connectivity/parity PASS; manufacturing HOLD.**

Current PCB: `project/OpenRAM_D4_R09.kicad_pcb` (historical filename retained); SHA256 `7461521b88a97f5ad8b41c123d495656d60afcb4dc77cb17c0877e6a85ac9833`. [Native KiCad 10.0.8 verification](https://github.com/RV-crtl/OpenRAM/actions/runs/49143767289) passed: zero ERC, DRC, unconnected items, parity discrepancies and ignored checks. Manufacturing release gate failed as intended.

R25: 106 redundant track objects removed without changing copper coverage. [R25 audit](docs/R25_MANUFACTURING_CLOSURE.md).


Eight-layer 288-contact full-size DDR4 UDIMM; target 8 GB DDR4-3200, not a demonstrated operating specification. No qualified BOM substitution, approved SPD image, manufacturer stack-up, SI/PI or independent manufacturing signoff. Do not fabricate, purchase components or insert into a host. Main remains the earlier baseline. [R24 changes](docs/R24_CLEANUP.md).
