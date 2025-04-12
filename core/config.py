import contextlib
import yaml


class Config:

    yaml_data = None

    def __init__(self):
        self.load()

    def load(self):
        with open("./config.yaml", "r", encoding="utf-8") as f:
            self.yaml_data = yaml.safe_load(f)

    def save(self):
        with open("./config.yaml", "w", encoding="utf-8") as f:
            yaml.dump(self.yaml_data, f)

    def get_config(self, name, default=None, section=None):
        value = None

        if section is None:
            value = self.yaml_data.get(name)
        else:
            d_section = self.yaml_data.get(section)
            if d_section != None:
                value = d_section.get(name)

        if value is None and default != None:
            value = default

        return value

    def get_shipto_pref(self):
        pref = None
        with contextlib.suppress(Exception):
            pref = self.yaml_data["shipto"]["pref"]
        return pref

    def set_shipto_pref(self, value):
        self.yaml_data["shipto"] = {"pref": value}

    def get_certification_id(self, service):
        certification_id = self.yaml_data.get("certification_id")
        if certification_id != None:
            return certification_id.get(service)

    def set_certification_id(self, service, id):
        certification_id = self.yaml_data.get("certification_id")
        if certification_id is None:
            self.yaml_data["certification_id"] = {}
        self.yaml_data["certification_id"][service] = id
