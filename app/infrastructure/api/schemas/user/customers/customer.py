from pydantic import BaseModel, ConfigDict


class UserCustomerSchemaOut(BaseModel):
    """Schema carrying a customer of the user."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    is_active: bool
