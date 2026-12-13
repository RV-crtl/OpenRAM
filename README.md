# OpenRAM D4 — R29 standards-audited engineering candidate

**Native electrical CAD PASS; manufacturing HOLD. Not qualified for insertion or purchase.**

Current PCB: `project/OpenRAM_D4_R09.kicad_pcb` (historical filename retained); SHA256 `3b3552f0ea9a92860d050a7f325bc5e2cfa6b037c5d32ddff5073b26612d459b`. [Native KiCad 10.0.8 CAD verification](https://github.com/RV-crtl/OpenRAM/actions/runs/49149585436): zero ERC, DRC, unconnected, schematic parity and ignored checks. Manufacturing release failed as intended.

R29: re-referenced 22 VTT/VREFCA capacitors to VDD and repaired 18 GND connections; removed three dangling ground traces; centered all 288 contact setbacks at 0.25 mm. [Source-based audit](docs/R29_STANDARDS.md), [decoupling copper reconstruction](docs/R29_DECOUPLING.json), [route-length screen](docs/R29_ROUTE_LENGTH_SCREEN.json). Major high-speed mismatch remains; no speed or compliance claim. Supplied proprietary source documents not redistributed.

Engineering-only SPD generator: `python tools/spd_candidate.py --capacity 8` or `--capacity 16`, outputs JSON with candidate bytes and no programming permission. `python tools/test_spd_candidate.py` and `python tools/standards_preflight.py project/OpenRAM_D4_R09.kicad_pcb` check limited corrected properties, not production qualification. [Latest regression run](https://github.com/RV-crtl/OpenRAM/actions/runs/49149912175) was not yet complete at time of documentation.

Nominal 288-contact 1Rx8 DDR4 UDIMM, 8GB target, separate 16GB candidate. Original cost model and prior copper work retained. Need coordinated CA/CK and byte lane routing, vendor stack-up and DFM, BGA assembly, PI/SI, approved sourcing and actual SPD/host validation. No production artifacts released. R28 and earlier branches retained.
