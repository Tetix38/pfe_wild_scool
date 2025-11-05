from dotenv import dotenv_values
from pathlib import Path

env_file = Path(".env")
local_file = Path(".env.local")

config = {
    **dotenv_values(env_file),
    **(dotenv_values(local_file) if local_file.exists() else {})
}

def get_env(key: str, default=None):
    return config.get(key, default)