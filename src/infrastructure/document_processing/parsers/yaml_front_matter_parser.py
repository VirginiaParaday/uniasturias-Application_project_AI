import yaml


class YamlFrontMatterParser:
    """
    Extrae los metadatos y el contenido de un documento.
    """

    def parse(self, text: str) -> tuple[dict, str]:

        if not text.startswith("---"):
            raise ValueError("El documento no contiene YAML Front Matter.")

        _, metadata, content = text.split("---", maxsplit=2)

        return yaml.safe_load(metadata), content.strip()