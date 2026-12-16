# Handoff facts

- Base `db10091`; lab only, nothing adopted; DC1 untouched.
- PR137 synthetic scenario replay: S1 17/17, S2 13/13, S3 11/11;
  centre and annotation effect digests match for each. Original PR113 fixture
  replay was not completed.
- Seven additional PR137 authority attacks are accepted; see FND-157 and the
  recorded independent harness output. Coordinate/name matches alone do not
  establish role or phase validity.
- A07 lab revision expects one of 27 scope combinations accepted. Targeted
  tests pass; frozen vector replay has 71/74 passing, with C02, C03 and A07
  failing. See FND-158. The unscoped-standing compatibility question remains.
- O pinning vectors, declared-break row, full probe crosswalk, corpus rerun,
  and a complete check-discipline assessment remain open.
