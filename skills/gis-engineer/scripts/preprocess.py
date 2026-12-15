import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from runtime.preprocess_common import emit_preprocess

SKILL = 'gis-engineer'
SUMMARY = 'Process GeoJSON, PostGIS queries, and map tiles.'
EXTENSIONS = ['.py', '.sql', '.geojson', '.json']
SIGNALS = ['ST_|geojson|srid|4326|3857|polygon|bbox|tile|mvt', 'lat.*lon|lon.*lat']
CHECKS = ['Verify coordinate order (lon, lat) and SRID consistency', 'Add GiST spatial indexes on geometry columns']


def main() -> None:
    emit_preprocess(SKILL, SUMMARY, EXTENSIONS, SIGNALS, CHECKS)


if __name__ == "__main__":
    main()
