# lhpapi

Python client to retrieve data provided by the 16 German federal state flood information centers jointly known as [Länderübergreifendes Hochwasser Portal (LHP)](https://www.hochwasserzentralen.de)

## Install

```console
pip install lhpapi
```

## Usage

### Quickstart example

Get values for the Isar in Munich

```python
from lhpapi import HochwasserPortalAPI

api = HochwasserPortalAPI("BY_16005701")

print(f"init_done:\t{api.init_done}")
print(f"data_valid:\t{api.data_valid}")

if api.init_done:
    print(f"ident:\t\t{api.ident}")
    print(f"name:\t\t{api.name}")
    print(f"url:\t\t{api.url}")
    print(f"hint:\t\t{api.hint}")

if api.data_valid:
    print(f"level:\t\t{api.level} cm")
    print(f"stage:\t\t{api.stage}")
    print(f"flow:\t\t{api.flow} m³/s")
    print(f"last_update:\t{api.last_update}")
```

Result

```text
init_done:      True
data_valid:     True
ident:          BY_16005701
name:           München / Isar
url:            https://www.hnd.bayern.de/pegel/isar/muenchen-16005701
hint:           None
level:          120.0 cm
stage:          0
flow:           73.6 m³/s
last_update:    2024-03-01 21:15:00+00:00
```

### Detailed description

**Methods:**

- **`__init__(ident: str, perform_initial_update: bool = True)`**

  Creates a new LHP API instance and initializes the selected stream gauge.

  The `ident` must be one of the stream gauges (`Pegel`) listed in [pegel.md](https://github.com/stephan192/lhpapi/blob/master/docs/pegel.md). Some stream gauges are listed twice or more often in [pegel.md](https://github.com/stephan192/lhpapi/blob/master/docs/pegel.md), because they are listed on more than one state portal. Select the one of your choice.

  Initialization errors do not raise an exception. Use `init_done` to check whether initialization succeeded. If initialization succeeds, `update()` is called automatically unless `perform_initial_update=False` is set.

  An identifier that is too short, malformed, or belongs to an unsupported federal state is considered invalid. In this case, no further initialization attempts are made and `init_done` remains `False`. Identifiers can be checked and retried explicitly only for network or temporary fetch errors; `update()` will not retry permanently invalid identifiers.

- **`update()`**

  Updates the dynamic data by querying the relevant LHP server and parsing the result.

  If initialization has not succeeded and an identifier is available, `update()` retries initialization. Call `update()` regularly, for example every 15 minutes, to refresh the data stored in the class attributes.

**Attributes (read only):**

- **`init_done : bool`**

  Indicates whether initialization succeeded.

- **`ident : str | None`**

  The identifier of the selected stream gauge

- **`name : str | None`**

  The name of the selected stream gauge

- **`url : str | None`**

  An URL pointing to additional information about the selected stream gauge

- **`hint : str | None`**

  A hint reported for the selected stream gauge

- **`data_valid : bool`**

  Indicates whether the last data update succeeded. It is `False` before a successful update.

- **`level : float | None`**

  The actual water level (in German *Pegelstand* or colloquially *Wasserstand*). A value in centimetres, starting from 0 cm = *Pegelnullpunktshöhe*.

- **`stage : int | None`**

  The actual warning stage (in German depending on ferderal state e.g. *Meldestufe* in Bavaria, *Alarmstufe* in Brandenburg). A number between 0 (=no flood) and 4 (= very large flood).

- **`flow : float | None`**

  The actual flow rate (in German *Abfluss* or *Durchfluss*). A value in m³/s.

- **`last_update : datetime | None`**

  A datetime object representing the last update

### Logging

The library logs diagnostic information to the `lhpapi` logger at `DEBUG` level.
Fetch failures and unexpected provider or parsing errors do not raise exceptions;
use `init_done` and `data_valid` to check whether initialization and updates
succeeded.

Enable debugging with Python logging:

```python
import logging

logging.basicConfig(level=logging.DEBUG)
```

### All stations

Use `get_all_stations()` to retrieve the available station identifiers and names:

```python
from lhpapi import get_all_stations

stations = get_all_stations()
if stations is not None:
    print(stations)
```

The function returns `None` if the station list cannot be fetched or the received
data is not a dictionary.

### List of supported values

- :heavy_check_mark: Value mostly available. Check individual state portal because not all stream gauges report all values, values not avaiable are reported as `None`.
- :x: Value generally yet not available.

| Prefix | State                  | Level              | Stage              | Flow               | Portal |
|--------|------------------------|--------------------|--------------------|--------------------|--------|
| BB     | Brandenburg            | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | [Pegelportal Brandenburg](https://pegelportal.brandenburg.de) |
| BE     | Berlin                 | :heavy_check_mark: | :x:                | :heavy_check_mark: | [Wasserportal Berlin](https://wasserportal.berlin.de) |
| BW     | Baden-Württemberg      | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | [Hochwasservorhersagezentrale Baden-Württemberg](https://www.hvz.baden-wuerttemberg.de) |
| BY     | Bayern                 | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | [Hochwassernachrichtendienst Bayern](https://www.hnd.bayern.de) |
| HB     | Bremen                 | :heavy_check_mark: | :heavy_check_mark: | :x:                | [Pegelstände Bremen](https://geoportale.dp.dsecurecloud.de/pegelbremen) |
| HE     | Hessen                 | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | [Hochwasserportal Hessen](https://www.hochwasser-hessen.de) |
| HH     | Hamburg                | :heavy_check_mark: | :heavy_check_mark: | :x:                | [Warndienst Binnenhochwasser Hamburg](https://www.wabiha.de/karte.html) |
| MV     | Mecklenburg-Vorpommern | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | [Pegelportal Mecklenburg-Vorpommern](https://pegelportal-mv.de) |
| NI     | Niedersachsen          | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | [NLWKN Pegelonline](https://www.pegelonline.nlwkn.niedersachsen.de) |
| NW     | Nordrhein-Westfalen    | :heavy_check_mark: | :heavy_check_mark: | :x:                | [Hochwassermeldedienst NRW](https://www.hochwasserportal.nrw.de)|
| RP     | Rheinland-Pfalz        | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | [Hochwasservorhersagedienst - Landesamt für Umwelt Rheinland-Pfalz](https://hochwasser.rlp.de)|
| SH     | Schleswig-Holstein     | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | [Hochwasser-Sturmflut-Information Schleswig-Holstein](https://hsi-sh.de) |
| SL     | Saarland               | :heavy_check_mark: | :heavy_check_mark: | :x:                | [Hochwassermeldezentrale des Saarlandes](https://hmz.saarland.de/) |
| SN     | Sachsen                | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | [Landeshochwasserzentrum Sachsen](https://www.umwelt.sachsen.de/umwelt/infosysteme/hwims/portal/web/wasserstand-uebersicht) |
| ST     | Sachsen-Anhalt         | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | [Landesportal Sachsen-Anhalt](https://hochwasservorhersage.sachsen-anhalt.de) |
| TH     | Thüringen              | :heavy_check_mark: | :heavy_check_mark: | :heavy_check_mark: | [Hochwassernachrichtenzentrale Thüringen](https://hnz.thueringen.de/hw-portal) |
