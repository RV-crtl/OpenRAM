# OpenRAM D4 — R28 power copper engineering candidate

**Native ERC/DRC/connectivity/parity PASS; manufacturing HOLD.**

PCB: `project/OpenRAM_D4_R09.kicad_pcb` (historical filename retained); SHA256 `040970e13b1e7574977956ca693d0167ef81a2e70fe3753dfb0a51777a60e9d4`. [Native KiCad 10.0.8 verification](https://github.com/RV-crtl/OpenRAM/actions/runs/49147036451) passed with zero ERC, DRC, opens, parity and ignored checks; manufacturing release gate failed as intended.

R28: widened 441 selected external supply/ground traces, no signal centerline, via, footprint or outline changes. [Quantified copper evidence](docs/R28_PDN_COPPER.json). 624/624 conditional pin-name matches to manufacturer 16Gb x8 IBIS component; exact datasheet required, no device approval. [IBIS audit](docs/R28_16GB_IBIS_PIN_AUDIT.json). [External evidence request](docs/R28_INPUTS.md).

Target 8 GB DDR4-3200 x64 single-rank non-ECC MO-309 UDIMM; separate 16 GB candidate requires exact DRAM qualification and SPD. [R27 platform and cost model](docs/R27_PRODUCT_PLATFORM.md), [R27 optimization](docs/R27_OPTIMISATION.json). No qualified BOM, manufacturer stackup, production SPD, SI/PI, fit certification or independent signoff. Do not fabricate, purchase components or insert into a host. R27 and main preserved.
