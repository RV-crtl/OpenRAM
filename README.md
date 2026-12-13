# OpenRAM D4 — R27 product platform engineering candidate

**Native ERC/DRC/connectivity/parity PASS; manufacturing HOLD.**

PCB: `project/OpenRAM_D4_R09.kicad_pcb` (historical filename retained); SHA256 `5eb08887bcd8ce2426b52d39f029ee7fb2aa3f46943563d818976906f4b16779`. [Native KiCad 10.0.8 verification](https://github.com/RV-crtl/OpenRAM/actions/runs/49145488246) passed with zero ERC, DRC, opens, parity and ignored checks; manufacturing release gate failed as intended.

R27: reoptimized 12 GND stitching via positions with fixed hole count, worst distance 6.489 to 5.811 mm; 186 rejected CA route candidates; no changes to validated signal tracks or edge outline. [Quantified results](docs/R27_OPTIMISATION.json).

Target 8 GB DDR4-3200 x64 single-rank non-ECC MO-309 UDIMM; separate 16 GB candidate requires exact DRAM qualification and SPD. [Product platform, commercial and DFM requirements](docs/R27_PRODUCT_PLATFORM.md). New tools: `python tools/platform_economics.py`, `python tools/strict_spd.py IMAGE --capacity 8` and `python tools/test_platform.py`. Strict SPD screens synthetic fixtures only, not a production image. No qualified BOM, manufacturer stackup, SPD, SI/PI, fit certification or independent signoff. Do not fabricate, purchase components or insert into a host. Main remains earlier baseline; R26 is preserved. [R25 audit](docs/R25_MANUFACTURING_CLOSURE.md) and [R26 results](docs/R26_GROUND_COVERAGE.json).
