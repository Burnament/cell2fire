<div class="eyebrow">BURNAMENT / CELL2FIRE</div>

# Cell2Fire

**Cell-based landscape planning.** Cell2Fire is an open-source cell-based forest fire-growth simulator designed to integrate with landscape management and optimization. The 2021 model paper links spatial spread simulation to fuel treatment and harvest planning.

[Model guide](model.md){ .md-button .md-button--primary }
[Research & citations](literature.md){ .md-button }

## How this model works

A landscape is divided into cells with fuel, weather, moisture and terrain attributes. Independent spread relationships, such as Canadian FBP, govern within-cell elliptical growth and propagation between cells.

**Comparison context.** Grid discretization, spread factors and stochastic settings affect growth. Published comparisons are scenario-specific. The upstream README points to the more actively maintained C2FK fork; identify which lineage a run uses.

[Upstream documentation and software](model.md#authoritative-starting-points)

!!! info "Integration status · shared tools ready"
    This is the Burnament model integration repository, separate from upstream
    Cell2Fire. A pinned native/component smoke has executed locally; see [native setup](native.md). Historical benchmark adaptation and validation remain pending. The example below
    uses synthetic polygons and does not measure Cell2Fire skill.

[Run the contract example](getting-started.md) · [Read the shared contract](contract.md)

## From inputs to comparison

<div class="grid cards" markdown>

- **Discover & record**

    Stream or subset input assets. Preserve sources, licenses, citations and exact checksums.

- **Run & reproduce**

    Capture parameters, seed, code commit, container digest and execution environment.

- **Measure & inspect**

    Validate polygon snapshots, calculate area and perimeter, and retain QA with each run.

- **Connect & compare**

    Publish immutable bundles to a shared lake. Join standardized rows across model repositories.

</div>

## Synthetic interchange demonstration

The demonstration grows a square from 100 to 300 metres on a side. Its area increases
from 10,000 to 90,000 m² while its perimeter increases from 400 to 1,200 m.

![Synthetic perimeter versus area: three square snapshots with increasing area and perimeter.](assets/perimeter-area.svg)

[Inspect the example and QA](examples.md)

## What every model contributes

A model adapter supplies elapsed-time polygon snapshots in a declared projected CRS.
The shared layer produces comparable metrics and a provenance-preserving bundle.
The tournament analysis must also match scenario, observation time, resolution and
measurement conventions before drawing conclusions.

[Set up this model integration](getting-started.md) · [Data lake and operations](operations.md)
