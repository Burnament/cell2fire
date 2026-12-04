# Get started with Cell2Fire

## Run the shared example

```sh
python -m venv .venv
source .venv/bin/activate
pip install -e '.[dev]'
firebench validate examples/run.json
firebench normalize examples/run.json examples/perimeters.geojson results/demo
pytest
mkdocs serve
```

The example needs no credentials, model executable or external download. It writes
four files in `results/demo`; pick a new output directory when rerunning.

## Prepare Cell2Fire

Follow the upstream C++/Python build instructions at a pinned revision. Run a provided small instance with fixed seed and export grids; retain compiler, command line and any modified rate-of-spread factors.

The upstream project is publicly distributed as open source and states research-use and warranty caveats. Read the license at the selected original or fork revision before redistribution.

See the [model guide](model.md) for native inputs, output interpretation, limitations
and authoritative installation links. Installing this Python package does not install
Cell2Fire.

## Complete this repository’s integration

1. Pin the upstream engine and record its software license, platform and hardware.
2. Extend the baseline container only once the engine build and distribution terms
   are established; record the production image digest.
3. Add a separate native adapter under `src/`. Use `cell2fire` in real manifests and
   retain `synthetic` in the shared fixture.
4. Document native-to-polygon conversion, including time units, CRS, thresholds,
   no-data and clipping. Match the requested scenario and snapshot cadence.
5. Add a small reference-case adapter check once its expected behaviour is known,
   then run [contract checks](contract.md) and [request/return checks](coordination.md).
6. Publish reviewed outputs with their provenance before presenting model results
   on this site. See [operations](operations.md) for delivery and storage conventions.

## Container smoke test

```sh
docker build -f containers/model/Dockerfile -t burnament-model .
docker run --rm burnament-model
```

The default command validates the example manifest. To normalize into a host volume,
ensure it is writable by UID 10001 and mount it at `/results`, then run:

```sh
docker run --rm -v "$PWD/results:/results" burnament-model \
  normalize examples/run.json examples/perimeters.geojson /results/demo
```

Real engine installation, input acquisition, simulator execution and lake publication
are adapter responsibilities. This repository does not yet execute a native fire simulation.
