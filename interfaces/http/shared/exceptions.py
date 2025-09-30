from fastapi import HTTPException, status

class HTTPError:
    @staticmethod
    def not_found(detail: str = "Resource not found"):
        return HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=detail
        )

    @staticmethod
    def unauthorized(detail: str = "Not authenticated"):
        return HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=detail,
            headers={"WWW-Authenticate": "Bearer"},
        )

    @staticmethod
    def forbidden(detail: str = "Forbidden"):
        return HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=detail
        )
