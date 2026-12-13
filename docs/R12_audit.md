# R12 — routing reconstruction and interface audit

Engineering HOLD. No fabrication or host insertion. R11 parent board SHA256 e19c3b8f79c9352301da3bdee180d8ec1cb88cf8330c8a4e936f84d1e26568ae. R12 candidate board SHA256 146410b8186622f60a860b560b694296deaf7f996d9080110ed25a62893f3567.

## Implemented
- J1 pin 98 ground plane escape, detouring SA0 and adjacent track, plane refill outstanding.
- A12_BC_N routed to R109. Three additional PARITY pad-bearing components merged by complete rip-up and reroute of that net. A8 trial rejected on cross-net clearance conflict; A6 reconstruction rejected for no verified improvement. 27 short-net and 72 CA trials blocked; one CA connection succeeded. No weakening of clearance or via rules.
- All 1333 pads and net assignments unchanged. Five fewer modeled pad-bearing components excluding zone fill (one GND, one A12_BC_N, three PARITY), no existing pad-group splits or new modeled clearance violations. Minimum nearby new clearance 0.125 mm (rule 0.12 mm), new via hole edge spacing 0.32974 mm (rule 0.22 mm). Trace count increased 155; total track centerline length increased ~159.49 mm; this is a connectivity repair, not timing optimization.
- R11/R12 geometry checks are nominal, not physical-mating approval. Edge net map 288/288 against Micron MTA8ATF1G64AZ Rev G Table 4/Fig 4, selected single-rank non-ECC optional pin configuration. Reference diagram shows series resistors on DQ/DQS/DM and CK1 termination, so retain these pending SI. The Micron MT40A1G8SA-062E:R manufacturer package is 7.50 x 11.00 x 1.20 mm; current distributor lists obsolete, lifecycle conflict blocks purchase. Alliance AS4C1G8D4B-62BCN is a package/speed candidate only.

## Evidence
- engineering/R12_regression.json, R12_mechanical.json, R12_pinmap.json
- native R08: 94 opens; R09–R12 are not native-certified. R12 conditional estimate 84 if prior repairs and five new modeled joins verify. Native GitHub run required.
- Geometry checking approximates pads and excludes filled zones. Signal topology, timing, impedance, full device ballout, manufacturing, BOM and SPD remain unresolved. No fabricated module exists.

## Reference sources
- https://datasheet.ersaelectronics.com/static/datasheets/micron-technology/mta8atf1g64az-3g2j1.pdf
- https://www.micron.com/products/memory/dram-components/ddr4-sdram/part-catalog/part-detail/mt40a1g8sa-062e-r
- https://www.digikey.com/en/products/detail/micron-technology-inc/MT40A1G8SA-062E-R-TR/15908248
- https://www.alliancememory.com/as4c1g8d4b/
