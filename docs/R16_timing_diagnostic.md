# R16 electrical route-length diagnostic

Board source SHA256: 90e42187cb404ccceb024740098e34abf57bf1154af72e5cb774df65973cda14.

All listed values are sums of planar copper segment lengths, combining the connector-side and DRAM-side nets across each series resistor. They exclude vertical via length, package delays, stubs/topology corrections and dielectric propagation. **They are not calibrated timing or impedance measurements.**

| Byte | Minimum (mm) | Maximum (mm) | Spread (mm) | DQS P/N total difference (mm) |
|---|---:|---:|---:|---:|
| 0 | 9.6412 | 20.3829 | 10.7417 | 0.2685 |
| 1 | 9.3361 | 18.1415 | 8.8054 | 1.3046 |
| 2 | 11.1605 | 27.2660 | 16.1055 | 0.5489 |
| 3 | 14.3483 | 30.0393 | 15.6910 | 1.1582 |
| 4 | 12.2121 | 24.8072 | 12.5951 | 0.6537 |
| 5 | 9.2383 | 21.7333 | 12.4950 | 1.3183 |
| 6 | 9.7342 | 18.8644 | 9.1302 | 1.9519 |
| 7 | 9.7589 | 22.3539 | 12.5950 | 1.0657 |

CK0_P 166.7929 mm, CK0_N 153.2799 mm, 11 vias each. These total lengths on multipoint nets do not measure point-to-point skew. Extract the physical route graph, establish branch topology and compute per-device path delays. Then tune byte lanes, strobe pairs, clock and command/address relative delays against the qualified device models and manufacturer's actual stack-up.

The board has 5710 track segments and 1137 vias vs 10745 and 1072 respectively on R14. Total planar track length increased from 8138.88 mm to 8456.42 mm; reduced object count is not evidence of signal-speed improvement.

No fabrication or performance approval is inferred from connectivity closure.