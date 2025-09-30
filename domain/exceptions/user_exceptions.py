"""User-related domain exceptions."""

class UserNotFoundError(Exception):
    """Raised when a user is not found."""
    def __init__(self, message: str = "User not found"):
        self.message = message
        super().__init__(self.message)

class UserAlreadyExistsError(Exception):
    """Raised when trying to create a user that already exists."""
    def __init__(self, message: str = "User already exists"):
        self.message = message
        super().__init__(self.message)
