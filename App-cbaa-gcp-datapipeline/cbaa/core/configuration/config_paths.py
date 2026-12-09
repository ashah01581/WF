""Resolve repository paths for runtime configuration. **"
4
from pathlib import Path
STRATEGY_DAG_CONFIG DIR = "deploy/config/strategy_dag_configs"
SOURCE_DAG_CONFIG DIR = "deploy/config/source_dag_configs"
ENVIRONMENT_CONFIG_DIR = "deploy/config/environments"
ASSET_CATALOG PATH = "deploy/config/assets.yam1"
def repository_root) -> Path:
return Path
_file _).resolve().parents[3]
def strategy dag_config dir() -> Path:
return repository_root() / STRATEGY DAG CONFIG DIR
def strategy dag_config path(filename: str) -> Path: return strategy_dag_config_dir() / filename
source dag_config_dir() -> Path:
return repository_root) / SOURCE DAG_CONFIG_DIR
environment_config_dir return repository_root
-> Path:
ENVIRONMENT_CONFIG_DIR
asset_catalog_path() -› Path:
return repository root) / ASSET_CATALOG_PATH

