from pydantic import BaseModel, ConfigDict


class CustomerSchemaOut(BaseModel):
    """Schema carrying a customer."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    is_active: bool
