# Public data scout

Accessed 2026-12-01. These are candidates for future import or calibration. **None is incorporated or used to calibrate this generated workload.** Before importing, verify the exact files and version, rights, privacy, and field mapping; retain source provenance and clearly separate observed facts from generated additions.

| Candidate | Useful raw material | Constraints and suitability |
| --- | --- | --- |
| [Google cluster-usage traces 2019](https://github.com/google/cluster-data/blob/master/ClusterData2019.md) | Large multi-cell job, resource use, and parent/worker data. | CC BY 4.0 according to publisher; 2.4 TiB compressed, available through BigQuery. No end-user data or storage/service access patterns. An explicitly scoped query and cost review would be needed; not a local download. |
| [Alibaba cluster trace 2018](https://github.com/alibaba/clusterdata/blob/master/cluster-trace-v2018/trace_2018.md) and [schema](https://github.com/alibaba/clusterdata/blob/master/cluster-trace-v2018/schema.txt) | Machine and container usage, batch task/instance timing and task dependencies. | Publisher documents individual archives ranging from 92 KB to 28 GB and time offsets in seconds; full archive is 49 GB compressed. Usage invitation is not a precise redistribution license: confirm rights before importing or publishing derived rows. Time offsets do not identify wall-clock times. |
| [OpenTelemetry Astronomy Shop](https://opentelemetry.io/docs/demo/) | A synthetic multi-service application that can generate related traces, logs and metrics; useful for realistic tool/service flows. | A generator/application, not a dataset already imported here. Running it entails installation and resource costs. Verify the exact release and component licenses before use. |
| [Codex tool-use trajectories](https://huggingface.co/datasets/to0p/codex-tool-use-trajectories) | Agent tool-call sequences and associated metadata. | The page lists MIT but samples include conversation content and local path fields; metadata timestamps do not prove all action durations. Review original provenance, consent/privacy, permissions and timing coverage before any download or conversion. |

## Mapping discipline

Preserve original dataset identifier, version, license, file checksum, row identifiers, field units and time coordinate in any future import manifest. Map only what the source supports; label inferred ordering, synthetic actors, added boundaries and invented quantities as such. Do not treat activity labels as proof of productivity, real-world outcomes or physical resource consumption. A trace sample is not automatically representative of an industrial shop floor.
