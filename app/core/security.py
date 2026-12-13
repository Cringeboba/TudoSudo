import asyncio
import logging

from argon2 import PasswordHasher
from argon2.exceptions import (
    InvalidHashError,
    VerificationError,
    VerifyMismatchError,
)

logger = logging.getLogger(__name__)

_hasher = PasswordHasher()


def _hash_sync(password: str) -> str:
    return _hasher.hash(password)


def _verify_sync(password: str, password_hash: str) -> bool:
    try:
        _hasher.verify(password_hash, password)
        return True
    except VerifyMismatchError:
        return False
    except (InvalidHashError, VerificationError):
        logger.error(
            "Argon2 verification failed: invalid or corrupt password hash",
            exc_info=True,
        )
        return False
    except Exception:
        logger.exception("Unexpected error during password verification")
        return False


async def hash_password(password: str) -> str:
    return await asyncio.to_thread(_hash_sync, password)


async def verify_password(password: str, password_hash: str) -> bool:
    return await asyncio.to_thread(_verify_sync, password, password_hash)