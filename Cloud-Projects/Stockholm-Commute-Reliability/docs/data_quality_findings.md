# Data Quality Findings

## 1. Overview

This document records the data quality checks performed on the Bronze tables in Databricks.

Tables:
- `sl_commute.bronze.sl_deviations`
- `sl_commute.bronze.smhi_observations`

## 2. SL Deviations

Source: SL deviation messages.

| Check | Result |
|---|---:|
| Total records | 184 |
| Unique deviation IDs | 184 |
| Missing `publish.upto` values | 0 |
| Records without message variants | 0 |
| Message language | Swedish (`sv`) |
| Records with Swedish messages | 184 |

### Findings

- All 184 records have unique `deviation_case_id` values.
- No records have a missing `publish.upto` value.
- All records contain message variants.
- All 184 messages are in Swedish (`sv`).

## 3. SMHI Observations

Station: Stockholm-Observatoriekullen A

Parameters:
- `Lufttemperatur` — Air temperature, Celsius.
- `Nederbördsmängd` — Precipitation, millimeters.

### Record counts

| Parameter | Observations | Unique timestamps |
|---|---:|---:|
| Air temperature | 3,140 | 3,140 |
| Precipitation | 3,066 | 3,066 |

Observation period for both parameters:

- Start: `2026-06-19 01:00 UTC`
- End: `2026-10-27 20:00 UTC`

### Quality checks

| Parameter | Missing values | Non-G quality records |
|---|---:|---:|
| Air temperature | 0 | 0 |
| Precipitation | 0 | 0 |

All extracted observations have quality code `G`.

### Findings

- The SMHI Bronze table contains two source JSON documents: one for temperature and one for precipitation.
- The measurements are stored inside the nested `value` arrays.
- Exploding the `value` arrays produces 3,140 temperature observations and 3,066 precipitation observations.
- There are 74 timestamps with temperature observations but no matching precipitation observation, based on the local data validation.
- Missing precipitation observations must remain missing and must not be replaced with zero.

## 4. Important Limitations

- The SMHI dataset covers approximately four months of hourly observations.
- The 74 unmatched precipitation timestamps represent missing observations, not zero precipitation.
- SL message creation and publication timestamps do not necessarily represent the actual time a disruption occurred.
- SL publication status should not be interpreted as proof that a disruption is currently active.

## 5. Bronze Validation Summary

| Table / Dataset | Result |
|---|---|
| SL deviations | 184 records loaded and validated |
| SMHI source documents | 2 documents loaded |
| SMHI temperature | 3,140 observations |
| SMHI precipitation | 3,066 observations |
| SL duplicate IDs | None found |
| SL missing `publish.upto` | None found |
| SMHI non-G quality records | None found |

Bronze ingestion and the initial data quality checks have been completed successfully.