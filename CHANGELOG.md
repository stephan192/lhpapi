## 2.1.0 (2026-12-27)
### Added
- Add `perform_initial_update` constructor parameter to control the initial dynamic update
- Add diagnostic logging to the `lhpapi` logger at `DEBUG` level
- Add structured details for fetch failures, including URL, HTTP status, reason and error type

### Changed
- Improve exception handling across all state portal providers

## 2.0.0 (2026-12-20)
### Added
- Add `init_done` and `data_valid` state flags
- Add snapshot-based tests for all provider portals
- Add opt-in live portal tests
- Add PyPI publishing workflow

### Changed
- Replace exceptions from `LHPError` with best-effort initialization and update states
- Move provider registration and dispatch to `api_providers.py`
- Return `None` for unavailable station lists and optional API values
- Update the README usage examples and API documentation

### Fixed
- Improve provider error handling and retry behavior
- Add Brandenburg encoding fixes for Unicode and control characters
- Mark failed updates as invalid instead of retaining stale data

## 1.0.14 (2026-11-21)
### Fixed
- Fix SL pegel again

## 1.0.13 (2026-11-15)
### Added
- Readd SL pegel again

## 1.0.12 (2026-11-02)
### Deleted
- Deleted SL pegel due to new homepage

## 1.0.11 (2026-07-23)
### Fixed
- Fix HH pegel page scraping

## 1.0.10 (2026-02-17)
### Fixed
- Fix HE without flow (add FetchError class)

## 1.0.9 (2025-12-18)
### Fixed
- Fix SH pegel page scraping

## 1.0.8 (2025-12-09)
### Fixed
- Fix TH pegel page scraping

## 1.0.7 (2025-11-23)
### Fixed
- Fix HE without flow

## 1.0.6 (2025-10-06)
### Fixed
- Fix RP name and url generation

## 1.0.5 (2025-05-24)
### Fixed
- Fix BB encoding

## 1.0.4 (2024-12-24)
### Fixed
- Fix NI invalid values
- Fix BB encoding
- Add get_all_stations()

## 1.0.3 (2024-10-02)
### Fixed
- Fix BE encoding

## 1.0.2 (2024-03-03)
### Fixed
- Update minimum required Python version to 3.11 due to usage of datetime.UTC

## 1.0.1 (2024-03-02)
### Fixed
- Fix `last_update` for BE pegel
- Fix `stage` for SN pegel

## 1.0.0 (2024-03-02)
### Added
- Extract lhpapi from Home Assistant hochwasserportal integration
