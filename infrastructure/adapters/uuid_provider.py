import uuid
from uuid import UUID

class UUIDProvider:
    def generate(self) -> UUID:
        return uuid.uuid4()
