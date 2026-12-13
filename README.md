# OpenRAM D4 — R12

**Engineering HOLD — NOT FOR FABRICATION.** 288-contact DDR4 UDIMM; 8 GiB single-rank x64 base target, 3200 MT/s unverified.

The complete revised KiCad project and test evidence are present in [source/OpenRAM_D4_R12.zip](source/OpenRAM_D4_R12.zip), verified against its original Git blob SHA. GitHub Actions hydrates the exact source, commits the materialized project on main, and runs native ERC/DRC/parity with zone refill. Source archive SHA256: `7230fa75399fca870bd0c4428363445ca75c7e8d1080432d6aa501eaf97b4ff4`.

R12: five fewer modeled pad-bearing components relative to R11 (three PARITY joins, A12_BC_N, GND plane access). 1333 pads unchanged; 16 nominal mechanical checks and 288 connector pin map checks pass locally. No new modeled clearance violations. Native R12 result pending. Last native baseline R08: 94 unconnected items. R12 conditional estimate: 84. No fabrication, purchase or host insertion until native connectivity, stack-up, timing/SI/PI, BOM availability, SPD and physical qualification gates are passed.
