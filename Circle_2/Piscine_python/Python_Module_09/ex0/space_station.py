from pydantic import BaseModel, Field, ValidationError
from datetime import datetime
from typing import Optional


class Station(BaseModel):
    Station_id: str = Field(..., min_length=3, max_length=10)
    Name: str = Field(..., min_length=1, max_length=50)
    Crew: int = Field(..., ge=1, le=20)
    Power: float = Field(..., ge=0.0, le=100.0)
    Oxygen: float = Field(..., ge=0.0, le=100.0)
    Last_maintenance: datetime
    Is_operational: bool = Field(default=True)
    Notes: Optional[str] = Field(None, max_length=200)


def main() -> None:
    print("Space Station Data Validation")
    print("========================================")

    print("Valid station created:")
    try:
        station1 = Station(
            Station_id="ISS001",
            Name="International Space Station",
            Crew=6,
            Power=85.5,
            Oxygen=92.3,
            Last_maintenance=datetime.now(),
            Notes="It's a note"
        )
        for key, value in list(station1.model_dump().items())[:-3]:
            print(f"{key}: {value}")
    except ValidationError as e:
        print("Expected validation error:")
        for err in e.errors():
            print(f"{err['loc'][0]}: {err['msg']}")

    try:
        print("\n========================================")
        station2 = Station(
            Station_id="ISS001",
            Name="International Space Station",
            Crew=30,
            Power=85.5,
            Oxygen=92.3,
            Last_maintenance=datetime.now(),
            Notes="It's a note"
        )
        for key, value in station2.model_dump().items():
            print(f"{key}: {value}")
    except ValidationError as e:
        print("Expected validation error:")
        for err in e.errors():
            print(f"{err['msg']}")


if __name__ == "__main__":
    main()
