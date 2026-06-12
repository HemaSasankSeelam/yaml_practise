import yaml
from pprint import pprint

yaml_file_path = r"C:\~study\~python\yaml\config.yaml"

with open(yaml_file_path, "r") as fo:

    config:dict = yaml.safe_load(fo)

print(config["feature3"])

pprint(config, sort_dicts=False)

