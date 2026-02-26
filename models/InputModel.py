from pydantic import BaseModel, field_validator, model_validator


class InputModel(BaseModel):
    fruit: str
    quantity: int
    give_away: int
    person_name: str
    recipient_name: str

    @field_validator("fruit", "person_name", "recipient_name")
    @classmethod
    def validate_non_empty(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("Field cannot be empty.")
        return v

    @field_validator("quantity", "give_away")
    @classmethod
    def validate_numbers(cls, v: int) -> int:
        if v <= 0:
            raise ValueError("Total number must be greater than 0.")
        return v

    @model_validator(mode="after")
    def validate_quantity(self):
        if self.quantity < self.give_away:
            raise ValueError("Cannot give more than you have.")
        return self