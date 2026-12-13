# OpenRAM D4 — R12

**Engineering HOLD — NOT FOR FABRICATION.** Full-size 288-contact DDR4 UDIMM; 8 GiB single-rank x64 base target. 3200 MT/s is not validated.

## Source and validation

The complete CAD sources are committed under [project/](project/) (materialized commit `6901bda99aa523d5c85479b779946fbe16375b1f`); the [original R12 archive](source/OpenRAM_D4_R12.zip) is retained for reproducibility. PCB, schematic, project file and BOM Git blob hashes match the local R12 source.

[Native GitHub Actions run 49088474180](https://github.com/RV-crtl/OpenRAM/actions/runs/49088474180) used KiCad 10.0.8. CLI logs report **84 unconnected items, 0 ERC violations, 0 DRC violations and 0 schematic parity issues**. The job failed: the Docker user could not write native JSON, netlist or zone-filled board. These counts are CLI log evidence, not complete native certification. The runner ownership correction is committed as `3832e55b0d24f191db9b6440408075a996a305ac`. [Corrected validation run](https://github.com/RV-crtl/OpenRAM/actions/runs/49088635487). 

[R12 engineering audit](docs/R12_audit.md): three PARITY joins, one A12_BC_N join and one GND escape; 1333 unchanged pads, no old pad-group splits or new modeled clearance violations. 16 nominal geometry tests and 288 edge net-map tests pass. Native DRC and all unconnected items, impedance stack-up, timing/SI/PI, qualified BOM/SPD and physical qualification remain release gates. No component purchase, manufacture or host insertion yet.
