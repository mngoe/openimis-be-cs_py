from django.apps import AppConfig


MODULE_NAME = "cs"

DEFAULT_CFG = {
    "gql_query_cheque_perms": ['113000']
}


class CsConfig(AppConfig):
    name = MODULE_NAME

    gql_query_cheque_perms = []

    def __load_config(self, cfg):
        for field in cfg:
            if hasattr(CsConfig, field):
                setattr(CsConfig, field, cfg[field])

    def ready(self):
        from core.models import ModuleConfiguration
        cfg = ModuleConfiguration.get_or_default(MODULE_NAME, DEFAULT_CFG)
        self.__load_config(cfg)
