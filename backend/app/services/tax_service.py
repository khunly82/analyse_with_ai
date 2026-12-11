from app.repositories.tax_repository import TaxRepository

DEFAULT_RATE_PERCENT = 21


class TaxService:
    def __init__(self, repository: TaxRepository) -> None:
        self.repository = repository

    def rates_by_country(self) -> dict[str, int]:
        rates: dict[str, int] = {}
        for rate in self.repository.list_all():
            rates[rate.country_code] = rate.rate_percent
        return rates

    def rate_for(self, country: str) -> int:
        return self.rates_by_country().get(country, DEFAULT_RATE_PERCENT)
