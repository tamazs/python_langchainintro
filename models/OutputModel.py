from pydantic import BaseModel, field_validator

class OutputModel(BaseModel):
    math_response: str
    fruit_info: str

    @field_validator("math_response", "fruit_info")
    @classmethod
    def validate_non_empty(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("Field cannot be empty.")
        return v