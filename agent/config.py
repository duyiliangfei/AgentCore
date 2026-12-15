from pydantic_settings import BaseSettings
import os

_current_dir = os.path.dirname(os.path.abspath(__file__))
_env_file = os.path.abspath(os.path.join(_current_dir, "../.env"))


class BaseSettingsWithEnv(BaseSettings):
    model_config = {"env_file": _env_file, "extra": "ignore"}


class OpenAISettings(BaseSettingsWithEnv):
    api_key: str = ""
    base_url: str = ""
    model: str = ""

    model_config = {**BaseSettingsWithEnv.model_config, "env_prefix": "OPENAI_"}


class AnySearchSettings(BaseSettingsWithEnv):
    api_key: str = ""
    base_url: str = ""

    model_config = {**BaseSettingsWithEnv.model_config, "env_prefix": "ANYSEARCH_"}

class JuheSettings(BaseSettingsWithEnv):
    app_key: str = ""
    base_url: str = ""
    model_config = {**BaseSettingsWithEnv.model_config, "env_prefix": "JUHE_"}

openai_settings = OpenAISettings()
any_search_settings = AnySearchSettings()
juhe_settings = JuheSettings()
