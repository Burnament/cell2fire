# Cell2Fire: research and citation context

Pais et al. (2021) describe the model and planning examples, including comparisons with Prometheus. Calibration studies and later forks should be distinguished from independent validation of an unchanged baseline.

## Reviewed starting points

- [Original upstream repository](https://github.com/cell2fire/Cell2Fire)
- [2021 model paper](https://doi.org/10.3389/ffgc.2021.692706)

## Seed publications

These are the explicit starting works for the network below. They include model
descriptions and selected later applications or evaluations, where listed.

- [Cell2Fire: A Cell-Based Forest Fire Growth Model to Support Strategic Landscape Management Planning](https://doi.org/10.3389/ffgc.2021.692706) — Cristóbal Pais; Jaime Carrasco; David L. Martell; Andrés Weintraub; David L. Woodruff (2021).

## Search scope and coverage

Source review: **2026-12-04**. Metadata retrieved: **2026-12-04T18:24:07.840514+00:00**.

Discovery used model names, developer documentation and primary publication titles.
The reproducible citation search resolves the listed seeds in OpenAlex, retrieves
their indexed references, and pages through every result of `filter=cites:SEED_ID`.
Crossref DOI lookups additionally preserve deposited reference lists in the JSON.

| Seed | OpenAlex references | Crossref deposited references | Citing records captured / query total |
| --- | ---: | ---: | ---: |
| [2021 · W3213096584](https://openalex.org/W3213096584) | 53 | 63 | 65 / 65 |

Across these seeds: **53 distinct indexed references**,
**65 distinct indexed citing works**, and **118 directed citation edges**.

This is a **one-hop citation neighborhood**, not an exhaustive bibliography of the
model or a recursive expansion of every cited paper. Zero references means no
references were supplied by that index, not that the source has no bibliography.
OpenAlex headline citation counts may differ from its retrievable query results;
both values are retained in the snapshot. Non-DOI reports, manuals, unresolved
references and recently published works may be missing. Crossref references are
deposits and are not all resolved to OpenAlex graph nodes.

Citation links are index assertions. They do not establish that a paper used the
simulator, independently validated it, or endorsed its performance. Check the
original source and tested configuration before using a work as scientific evidence.

## Download the complete captured records

- [Indexed references (CSV)](research/references.csv)
- [Indexed citing works (CSV)](research/citing-works.csv)
- [Seeds, works, directed edges, counts and Crossref reference deposits (JSON)](research/citation-network.json)

The CSVs contain all unique OpenAlex works captured in each direction; the JSON
preserves which seed cites, or is cited by, each work. Crossref-only reference
strings appear in the JSON rather than being silently omitted or guessed.

## A sample of recent citing literature

The following is an automatically selected discovery sample of up to eight records,
ordered by publication year and title. It is not a quality ranking or a manually
verified list of model applications. The downloads retain the complete captured set.

- [pyO3F—A Python Framework for Wildfire-Related Optimization, Part I: Design and Fundamentals](https://doi.org/10.1007/978-3-032-03108-2_3) — Filipe Alvelos (2026).
- [Visualisasi Interaktif Simulasi Penyebaran Kebakaran Hutan dan Lahan Berbasis WebGIS Menggunakan Leaflet.js](https://doi.org/10.33506/insect.v12i2.6127) — Joko Supriyanto; Muhammad Immawan Aulia; Khairina Eka Setya Putri; عارف رمضان; Gilar Adi Prayatna (2026).
- [The Value of AI-Driven Predictive Intelligence in Wildfire Relief Logistics: Evidence from the 2026 Ontario Thunder Bay 36 Wildfire](https://doi.org/10.21203/rs.3.rs-10528989/v1) — Hooman Razavi; Mostafa Hajiaghaei–Keshteli; Omid Titidezh; Hossein Bonakdari; M. Hamed Mozaffari; Neale R. Smith (2026).
- [Power System Resilience to Wildfires: A Systematic Review of Modeling, Planning, and Real-Time Operational Techniques](https://doi.org/10.3390/en19092180) — Eugenio Navarro-Zeballos; Petr Musílek (2026).
- [Orman yangınlarinda afet müdahalesi ve yönetimi için yapay zeka destekli karar destek sistemi (Disasteraware)](https://openalex.org/W7219462702) — Çağlar Akman (2026).
- [Online planning of power flows for power systems against bushfires using spatial context](https://doi.org/10.1016/j.automatica.2026.112985) — Jianyu Xu; Qiuzhuang Sun; Yang Yang; Huadong Mo; Daoyi Dong (2026).
- [New extensions of Cell2Fire software for fire risk analysis and evaluation in Chilean forests](https://doi.org/10.1016/j.envsoft.2026.107009) — Jaime Carrasco; José Ramón González‐Olabarria; Camilo Matus‐Olivares; Felipe Ulloa-Fierro; Felipe Soto; David Palacios; Rodrigo Mahaluf; Felipe de la Barra; Carolina Espinoza; Matias Vilches; Matilde Rivas; Fernando Badilla; Horacio Gilabert; Miguel Castillo; Jorge Saavedra; Fulgencio Lisón; Jordi García-Gonzalo; Andrés Weintraub (2026).
- [Hybrid Two-Dimensional Wildfire Growth Model for High Resolution Environments](https://doi.org/10.1007/978-3-032-29924-6_1) — Silvan Wiedmer; Stefano Balestra; Ralf‐Peter Mundani (2026).

## Reuse and refresh

OpenAlex supplies its metadata under [CC0](https://docs.openalex.org/additional-help/faq).
Crossref bibliographic metadata is generally reusable; deposited reference strings
may have third-party terms. Article full text, figures, simulator code and model
datasets retain their own rights. No article full text or model data is included.

The reviewed seed catalog and explicit refresh script live in the
[administration repository](https://github.com/Burnament/administration-).
See its `docs/model-catalog.md` for the command, coverage gaps and review procedure.
Refresh does not run during site builds. [Model assumptions and integration status](model.md)
remain separate from bibliographic discovery.
