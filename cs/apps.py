from django.apps import AppConfig

MODULE_NAME = "cs"

DEFAULT_CFG = {
    "gql_query_cheques_perms": ["113000"],
    "gql_mutation_update_cheques_perms": ["113000"],
    "cheque_upload_perms": ["113000"],
}


MODULE_NAME = "cs"


class CsConfig(AppConfig):
    name = MODULE_NAME

    gql_query_cheques_perms = []
    gql_mutation_update_cheques_perms = []
    cheque_upload_perms = []

    def __load_config(self, cfg):
        for field in cfg:
            if hasattr(CsConfig, field):
                setattr(CsConfig, field, cfg[field])

    def ready(self):
        from core.models import ModuleConfiguration

        cfg = ModuleConfiguration.get_or_default(MODULE_NAME, DEFAULT_CFG)
        self.__load_config(cfg)


def has_any_right(user, perms):
    """True when `user` is authenticated and holds at least one right of `perms`.

    An empty list refuses: a missing configuration must not mean open.
    """
    if user is None or not getattr(user, "is_authenticated", False):
        return False
    return any(user.has_perms([perm]) for perm in (perms or []))
