from app.repositories.settings_repository import SettingsRepository
from app.models.settings_model import SystemSettings


class SettingsService:
    @staticmethod
    def get():
        data = SettingsRepository.get()
        return SystemSettings(data) if data else SystemSettings({})

    @staticmethod
    def update(company_name, currency, timezone, low_stock_threshold):
        SettingsRepository.upsert({
            "company_name": company_name, "currency": currency,
            "timezone": timezone, "low_stock_threshold": int(low_stock_threshold)
        })
        return True, "Settings updated."
