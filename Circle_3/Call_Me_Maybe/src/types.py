"""Type definitions for the function calling system."""

from typing import Any, Dict
from pydantic import BaseModel, Field


class ParameterDef(BaseModel):
    """Type definition for a function parameter."""

    type: str = Field(
        ...,
        description="Parameter type (e.g., 'number', 'string', 'boolean')",
    )


class ReturnDef(BaseModel):
    """Type definition for function return value."""

    type: str = Field(
        ...,
        description="Return type (e.g., 'number', 'string', 'boolean')",
    )


class FunctionDef(BaseModel):
    """Definition of a callable function with its parameters."""

    name: str = Field(..., description="Function name")
    description: str = Field(..., description="Function description")
    parameters: Dict[str, ParameterDef] = Field(
        ..., description="Function parameters"
    )
    returns: ReturnDef = Field(..., description="Function return type")


class FunctionCallResult(BaseModel):
    """Result of parsing a function call from natural language."""

    prompt: str = Field(
        ..., description="Original natural language prompt"
    )
    name: str = Field(..., description="Function name to call")
    parameters: Dict[str, Any] = Field(
        ..., description="Function parameters with values"
    )
