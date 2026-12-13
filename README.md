# OpenRAM D4

**Engineering development — HOLD / NOT FOR FABRICATION.**

Open hardware DDR4 288-contact UDIMM. Base design: single-rank x64 non-ECC, eight x8 FBGA78 DRAMs, 8 GiB target, candidate DDR4-3200. A 16 GiB population variant is conditional on independent device/board/SPD qualification. No claimed validated speed.

## R10 status

Last native evidence: R08, 94 unconnected items, 2 DRC warnings, zero ERC and schematic parity findings. R09 and R10 are unverified native candidates. R10 locally reroutes two DRAM supply accesses and eliminates duplicate, covered-zero-length and collinear track objects. Fabrication remains blocked by open connectivity, native DRC, stack-up/impedance, SI/PI, mechanical review, BOM supply and SPD qualification. Do not order or program hardware.

The source files are delivered in the OpenRAM_D4_R10 engineering archive; the GitHub connector accepts text files but cannot transfer the local CAD archive directly. Import the package using its publish_to_github.ps1 script. This repository is public. The import intentionally excludes native logs containing local user paths.

Native GitHub Actions runs when the project is imported. A clean ERC/DRC result does not certify memory timing, assembly or operation.
