# OpenRAM D4 — R26 strict engineering candidate

**Native ERC/DRC/connectivity/parity PASS; manufacturing HOLD.**

Current PCB: `project/OpenRAM_D4_R09.kicad_pcb` (historical filename retained); SHA256 `a40d4d579b158caa17c2420500abb37cd0c7f6c7984808273350ec046eae596e`. [Native KiCad 10.0.8 verification](https://github.com/RV-crtl/OpenRAM/actions/runs/49144055929) passed: zero ERC, DRC, unconnected items, parity discrepancies and ignored checks. Manufacturing release gate failed as intended.

R25: 106 redundant track objects removed without changing copper coverage. [R25 audit](docs/R25_MANUFACTURING_CLOSURE.md).
R26: 12 additional ground stitching vias; 728 signal via proximity screen; distance >5 mm count 38 to 4. [R26 results](docs/R26_GROUND_COVERAGE.json). This is a geometry proxy, not SI/PI validation.

Eight-layer 288-contact full-size DDR4 UDIMM; target 8 GB DDR4-3200, not a demonstrated operating specification. No qualified BOM substitution, approved SPD image, manufacturer stack-up, SI/PI or independent manufacturing signoff. Do not fabricate, purchase components or insert into a host. Main remains the earlier baseline. [R24 changes](docs/R24_CLEANUP.md).
