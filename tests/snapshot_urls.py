"""Fixed URLs and filenames for complete portal snapshots."""

SNAPSHOT_URLS = {
    "bb_start.html": "https://pegelportal.brandenburg.de/start.php",
    "be_start.html": (
        "https://wasserportal.berlin.de/start.php"
        "?anzeige=tabelle_ow&messanzeige=ms_ow_berlin"
    ),
    "be_5866301_level.txt": (
        "https://wasserportal.berlin.de/station.php"
        "?anzeige=i&thema=ows&station=5866301&sreihe=ew&smode=c&sdatum=19.12.2026"
    ),
    "be_5866301_flow.txt": (
        "https://wasserportal.berlin.de/station.php"
        "?anzeige=i&thema=odf&station=5866301&sreihe=ew&smode=c&sdatum=19.12.2026"
    ),
    "bw_stations.js": "https://www.hvz.baden-wuerttemberg.de/js/hvz_peg_stmn.js",
    "by_pegel.html": "https://www.hnd.bayern.de/pegel",
    "hb_stations.json": "https://www.pegelonline.wsv.de/webservices/rest-api/v2/stations.json",
    "hb_4970010.json": (
        "https://www.pegelonline.wsv.de/webservices/rest-api/v2/"
        "stations/eba772d4-509e-4fe7-ba51-d9a29b190432/"
        "W/measurements.json?start=P1D"
    ),
    "hb_pegelbremen.html": "https://geoportale.dp.dsecurecloud.de/pegelbremen",
    "hb_pegelbremen.js": "https://geoportale.dp.dsecurecloud.de/pegelbremen/src.62f089f3.js",
    "he_stations.json": (
        "https://www.hlnug.de/static/pegel/wiskiweb3/"
        "data/internet/stations/stations.json"
    ),
    "he_42881552_alarmlevel.json": (
        "https://www.hlnug.de/static/pegel/wiskiweb3/"
        "data/internet/stations/0/42881552/W/alarmlevel.json"
    ),
    "he_42881552_w_week.json": (
        "https://www.hlnug.de/static/pegel/wiskiweb3/"
        "data/internet/stations/0/42881552/W/week.json"
    ),
    "he_42881552_q_week.json": (
        "https://www.hlnug.de/static/pegel/wiskiweb3/"
        "data/internet/stations/0/42881552/Q/week.json"
    ),
    "hh_pegel.html": "https://www.wabiha.de/pegel.html",
    "mv_pegel_list.html": "https://pegelportal-mv.de/pegel_list.html",
    "ni_stations.json": (
        "https://bis.azure-api.net/PegelonlinePublic/REST/"
        "stammdaten/stationen/All?"
        "key=9dc05f4e3b4a43a9988d747825b39f43"
    ),
    "ni_4885154.json": (
        "https://bis.azure-api.net/PegelonlinePublic/REST/"
        "stammdaten/stationen/486?"
        "key=9dc05f4e3b4a43a9988d747825b39f43"
    ),
    "nw_stations.json": (
        "https://hochwasserportal.nrw/lanuv/" "data/internet/stations/stations.json"
    ),
    "nw_4433000000100_alarmlevel.json": (
        "https://hochwasserportal.nrw/lanuv/"
        "data/internet/stations/100/4433000000100/S/alarmlevel.json"
    ),
    "nw_4433000000100_week.json": (
        "https://hochwasserportal.nrw/lanuv/"
        "data/internet/stations/100/4433000000100/S/week.json"
    ),
    "rp_config.json": "https://hochwasser.rlp.de/api/v1/config",
    "rp_26900400.json": "https://hochwasser.rlp.de/api/v1/measurement-site/26900400",
    "sh_index.html": "https://hsi-sh.de",
    "sl_locations.json": (
        "https://hmz.saarland.de/FewsWebServices/rest/fewspiservice/"
        "v1/locations?"
        "documentFormat=GEO_JSON&filterId=P.INTERN&showAttributes=true"
    ),
    "sl_1014120_timeseries.json": (
        "https://hmz.saarland.de/FewsWebServices/rest/fewspiservice/"
        "v1/timeseries?"
        "locationIds=P.LUA.1014120&documentFormat=PI_JSON"
    ),
    "sn_index.html": (
        "https://www.umwelt.sachsen.de/umwelt/infosysteme/"
        "hwims/portal/web/wasserstand-uebersicht"
    ),
    "st_stations.json": (
        "https://hvz.lsaurl.de/fileadmin/Bibliothek/Politik_und_Verwaltung/"
        "MLU/HVZ/KISTERS/data/internet/stations/stations.json"
    ),
    "st_591070_alarmlevel.json": (
        "https://hvz.lsaurl.de/fileadmin/Bibliothek/Politik_und_Verwaltung/"
        "MLU/HVZ/KISTERS/data/internet/stations/LHW/591070/W/alarmlevel.json"
    ),
    "st_591070_w_week.json": (
        "https://hvz.lsaurl.de/fileadmin/Bibliothek/Politik_und_Verwaltung/"
        "MLU/HVZ/KISTERS/data/internet/stations/LHW/591070/W/week.json"
    ),
    "st_591070_q_week.json": (
        "https://hvz.lsaurl.de/fileadmin/Bibliothek/Politik_und_Verwaltung/"
        "MLU/HVZ/KISTERS/data/internet/stations/LHW/591070/Q/week.json"
    ),
    "th_index.html": "https://hnz.thueringen.de/hw-portal/thueringen.html",
}
