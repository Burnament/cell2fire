# Native observation patch

`arrival-trace.patch` applies to Cell2Fire commit `b860bcc57757172d20371dd4cca93f0ad8a6c598`. It adds file output after successful ignition decisions and does not change spread/ignition equations. The recorded clock is the end of each discrete period: `(period + 1) × FirePeriodLen × 60` seconds. Declared initial ignition is handled separately by the adapter.

The build used an isolated `.local/engine-traced` copy, preserving `.local/engine`. Apply the patch in that copy and use the C++17/GCC/Eigen build command in [native setup](../docs/native.md). The export adapter verifies the trace matches the final burned grid before calculating diagnostics.

This modifies [GPL-3.0 upstream source](https://github.com/cell2fire/Cell2Fire/blob/b860bcc57757172d20371dd4cca93f0ad8a6c598/LICENSE). Keep upstream license/notices with builds and review redistribution obligations. Neither the patch nor a passing smoke establishes data rights, scientific accuracy or tournament acceptance.
