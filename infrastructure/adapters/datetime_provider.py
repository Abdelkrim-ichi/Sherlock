from datetime import datetime

class DatetimeProvider:
    def now(self) -> datetime:
        return datetime.utcnow()
