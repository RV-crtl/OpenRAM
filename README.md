# OpenRAM D4 — R17

**Native electrical checks PASS — manufacturing HOLD.** Full-size DDR4 288-contact UDIMM; 8 GiB single-rank x64 base target. 3200 MT/s is not validated.

## Verified routing closure

[KiCad 10.0.8 native run 49101729830](https://github.com/RV-crtl/OpenRAM/actions/runs/49101729830) tested source commit `dc7de2eaf5e043ab24ea0895a5cb808a6e54a771`, now promoted to main. The native gate passed. Full reports and zone-filled board: [native verification artifact](https://github.com/RV-crtl/OpenRAM/actions/runs/49101729830/artifacts/16670458810).

| Check | R14 | R17 |
|---|---:|---:|
| Unconnected items | 83 | 0 |
| Other DRC findings | 0 | 0 |
| ERC findings | 0 | 0 |
| Schematic–PCB parity discrepancies | 0 | 0 |
| Nominal mechanical checks | 16/16 | 16/16 |
| Connector edge pin map | 288/288 | 288/288 |

PCB SHA256: `631bbc5c48a1536c899d6ad43c5424ee3f3618cf84f95c28b24cef0c6e596688`. Schematic and project settings unchanged. R17 retains eight layers, nominal 133.35 × 31.25 × 1.40 mm dimensions, 1333 pads and all connector net names. Enabled native checks pass without lowering clearance rules. Four default ERC and five default DRC ignored checks still require review.

[R17 CAD sources](project/). [R16 timing diagnostic](docs/R16_timing_diagnostic.md) identifies planar route-length spreads of approximately 8.8–16.1 mm across byte lanes; this is not electrical timing signoff. [R17 cleanup](docs/R17_cleanup.md).

**Manufacturing release remains blocked:** qualified manufacturer impedance stack-up, path-specific DDR4 topology/timing and SI/PI, SPD, available qualified BOM, full mechanical/DFM and independent approval. Production qualification additionally requires prototype testing. No fabrication or purchases authorized. The historical R12 archive is not the current design.
