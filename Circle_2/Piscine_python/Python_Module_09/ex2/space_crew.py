from enum import Enum
from pydantic import BaseModel, Field, ValidationError, model_validator
from datetime import datetime


class Rank(str, Enum):
    officer = "officer"
    lieutenant = "lieutenant"
    captain = "captain"
    commander = "commander"


class CrewMember(BaseModel):
    member_id: str = Field(..., min_length=3, max_length=10)
    name: str = Field(..., min_length=2, max_length=50)
    rank: Rank
    age: int = Field(..., ge=18, le=80)
    specialization: str = Field(..., min_length=3, max_length=30)
    years_experience: int = Field(..., ge=0, le=50)
    is_active: bool = Field(default=True)


class SpaceMission(BaseModel):
    mission_id: str = Field(..., min_length=5, max_length=15)
    mission_name: str = Field(..., min_length=3, max_length=100)
    destination: str = Field(..., min_length=3, max_length=50)
    launch_date: datetime
    duration_days: int = Field(..., ge=1, le=3650)
    crew: list[CrewMember] = Field(..., min_length=1, max_length=12)
    mission_status: str = "planned"
    budget_millions: float = Field(..., ge=1.0, le=10000.0)

    @model_validator(mode='after')
    def check_fields(self) -> SpaceMission:
        if not self.mission_id.startswith("M"):
            raise ValueError("Mission ID must start with 'M'")

        value = 0
        for member in self.crew:
            if member.rank == Rank.commander or member.rank == Rank.captain:
                value = 1
        if value == 0:
            raise ValueError(
                "Mission must have at least one Commander or Captain"
            )

        member_five = 0
        len_ = 0
        for member in self.crew:
            len_ += 1
            if member.years_experience >= 5:
                member_five += 1

        if self.duration_days > 365 and member_five < len_ / 2:
            raise ValueError(
                "Long missions need at least 50% experienced crew"
            )

        for member in self.crew:
            if not member.is_active:
                raise ValueError("All crew members must be active")
        return self


def main() -> None:
    print("Space Mission Crew Validation")
    print("=========================================")
    Member_1 = CrewMember(
        member_id="123456",
        name="Sarah Connor",
        rank=Rank.commander,
        age=18,
        specialization="Mission Command",
        years_experience=20,
        is_active=True
    )
    Member_2 = CrewMember(
        member_id="123456",
        name="John Smith",
        rank=Rank.lieutenant,
        age=18,
        specialization="Navigation",
        years_experience=20,
        is_active=True
    )
    Member_3 = CrewMember(
        member_id="123456",
        name="Alice Johnson",
        rank=Rank.officer,
        age=18,
        specialization="Engineering",
        years_experience=20,
        is_active=True
    )
    members = [Member_1, Member_2, Member_3]
    members_rank = [member.rank for member in members]
    try:
        Space_mission = SpaceMission(
            mission_id="M2024_MARS",
            mission_name="Mars Colony Establishment",
            destination="Mars",
            launch_date=datetime.now(),
            duration_days=900,
            crew=members,
            budget_millions=2500.0
        )
    except ValidationError as e:
        print("Expected validation error:")
        msg = e.errors()[0]['msg']
        if msg.startswith("Value error, "):
            msg = msg[len("Value error, "):]
            print(msg)

    Member_4 = CrewMember(
        member_id="123456",
        name="Sarah Connor",
        rank=Rank.officer,
        age=18,
        specialization="Mission Command",
        years_experience=20,
        is_active=True
    )
    Member_5 = CrewMember(
        member_id="123456",
        name="John Smith",
        rank=Rank.officer,
        age=18,
        specialization="Navigation",
        years_experience=20,
        is_active=True
    )
    Member_6 = CrewMember(
        member_id="123456",
        name="Alice Johnson",
        rank=Rank.officer,
        age=18,
        specialization="Engineering",
        years_experience=20,
        is_active=True
    )

    print("Valid mission created:")
    print(f"Mission: {Space_mission.mission_name}")
    print(f"ID: {Space_mission.mission_id}")
    print(f"Destination: {Space_mission.destination}")
    print(f"Duration: {Space_mission.duration_days} days")
    print(f"Budget: ${Space_mission.budget_millions}M")
    print(f"Crew size: {len(members)}")
    print("Crew members:")
    for membre, member_rank in zip(members, members_rank):
        print(f"- {membre.name} ({member_rank.value})"
              f" - {membre.specialization}")

    print("\n=========================================")

    members_2 = [Member_4, Member_5, Member_6]
    members_rank = [member.rank for member in members_2]
    try:
        SpaceMission(
            mission_id="M2024_MARS",
            mission_name="Mars Colony Establishment",
            destination="Mars",
            launch_date=datetime.now(),
            duration_days=900,
            crew=members_2,
            budget_millions=2500.0
        )
    except ValidationError as e:
        print("Expected validation error:")
        msg = e.errors()[0]['msg']
        if msg.startswith("Value error, "):
            msg = msg[len("Value error, "):]
            print(msg)


if __name__ == "__main__":
    main()
