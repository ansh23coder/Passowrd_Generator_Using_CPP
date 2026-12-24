import string
from pydantic import BaseModel, Field, model_validator


class PasswordRequest(BaseModel):
    length: int = Field(default=16, ge=8, le=128)
    uppercase: bool = True
    lowercase: bool = True
    digits: bool = True
    symbols: bool = True
    exclude_ambiguous: bool = False
    custom_symbols: str | None = Field(default=None, max_length=100)
    exclude_chars: str = Field(default="", max_length=128)

    @model_validator(mode="after")
    def validate_options(self):
        if not any([
            self.uppercase,
            self.lowercase,
            self.digits,
            self.symbols
        ]):
            raise ValueError("Select at least one character type")

        if self.custom_symbols is not None:
            if not self.symbols:
                raise ValueError("Enable symbols to use custom symbols")

            if not self.custom_symbols:
                raise ValueError("Custom symbols cannot be empty")

            if any(c not in string.punctuation for c in self.custom_symbols):
                raise ValueError("Only special characters are allowed")

        return self


class PasswordResponse(BaseModel):
    password: str
    length: int
    