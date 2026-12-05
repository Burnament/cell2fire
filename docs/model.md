# Cell2Fire: model and integration guide

Cell2Fire is an open-source cell-based forest fire-growth simulator designed to integrate with landscape management and optimization. The 2021 model paper links spatial spread simulation to fuel treatment and harvest planning.

## Formulation and scientific context

A landscape is divided into cells with fuel, weather, moisture and terrain attributes. Independent spread relationships, such as Canadian FBP, govern within-cell elliptical growth and propagation between cells.

Pais et al. (2021) describe the model and planning examples, including comparisons with Prometheus. Calibration studies and later forks should be distinguished from independent validation of an unchanged baseline.

## Inputs and outputs

**Inputs.** A landscape instance, fuel types, weather and moisture, ignition specification, time-step settings, spread factors and stochastic seed.

**Outputs.** Cell-state histories, fire grids and statistical products. Convert burned cells to cumulative polygons with explicit cell size, origin, CRS, connectivity and time-step interpretation.

## Scope and limitations

Grid discretization, spread factors and stochastic settings affect growth. Published comparisons are scenario-specific. The upstream README points to the more actively maintained C2FK fork; identify which lineage a run uses.

Published evaluation belongs to the scenario, implementation and observations tested.
The synthetic square example in this repository checks interchange mechanics; it is
not a Cell2Fire simulation or a measure of predictive accuracy.

## Obtain and verify the engine

Follow the upstream C++/Python build instructions at a pinned revision. Run a provided small instance with fixed seed and export grids; retain compiler, command line and any modified rate-of-spread factors.

**Access and rights.** The upstream project is publicly distributed as open source and states research-use and warranty caveats. Read the license at the selected original or fork revision before redistribution.

These are upstream setup requirements, not an automated installation supplied here.
Keep the simulator separate from the shared Python contract package. The baseline
container currently runs contract tools only.

## Burnament adapter boundary

Use `cell2fire` as the `model_id` in a genuine Cell2Fire run manifest. Keep
`model_id: synthetic` in the shared example so that a fixture cannot be mistaken for
model evidence. Record the engine version/commit, executable checksum, complete
configuration, hardware, runtime and input provenance for real runs.

1. Prepare the native inputs described above; retain source, access method, format,
   license, required citations, units and checksums. No model data is downloaded by
   this documentation update.
2. Run a documented upstream reference case and preserve its logs before adapting
   a tournament scenario. Record numerical resolution and any configuration changes.
3. Convert the native output to cumulative burned-area polygons at the requested
   elapsed seconds. Declare CRS, no-data handling, threshold, holes and boundary
   clipping. Never substitute an intensity or probability map for burned area.
4. Validate the resulting manifest and polygons with the [shared contract](contract.md),
   then return a provenance-preserving bundle through [coordination](coordination.md).

**Current implementation:** shared validation, polygon normalization and request/return
handling exist. A native/component smoke now runs locally; see [native setup](native.md). An end-to-end historical benchmark adapter and scientific validation remain pending.

The template also carried an [ELMFIRE historical importer](elmfire-import.md).
It is retained as inherited tooling and is not a native adapter for this model.

## Authoritative starting points

- [Original upstream repository](https://github.com/cell2fire/Cell2Fire)
- [2021 model paper](https://doi.org/10.3389/ffgc.2021.692706)

[References and citing literature](literature.md) record the seed publications and
the scope of the citation search. Sources reviewed on 2026-12-04.

## Native setup update — 2026-12-05

See [native execution](native.md) for the locally verified engine/component smoke, version, build adaptations, receipts and remaining adapter/accuracy gaps. Earlier setup descriptions above describe the integration boundary; they do not replace the dated native execution record.
