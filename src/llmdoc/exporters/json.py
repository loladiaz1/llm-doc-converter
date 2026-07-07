"""JSON exporter."""

import json


class JsonExporter:
    def export(self, document):
        return json.dumps(document)
