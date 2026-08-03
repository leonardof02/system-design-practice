from dishka import Provider, Scope, provide
from core.settings import Settings, get_settings

class SettingsProvider(Provider):
    @provide(scope=Scope.APP)
    def settings(self) -> Settings:
        return get_settings()
