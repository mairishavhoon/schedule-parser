from pydantic import BaseModel
from typing import List, Optional

class Shift(BaseModel):
    date: str
    day_of_week: str
    start_time: Optional[str] = None
    end_time: Optional[str] = None
    pause_minutes: int = 0
    is_off: bool = False

class WeeklySchedule(BaseModel):
    calendar_week: Optional[str] = None  # e.g., "KW 46"
    date_range: Optional[str] = None     # e.g., "09.11.26 bis 14.11.26"
    shifts: List[Shift]

# --- The New Wrapper ---
class ScheduleExtraction(BaseModel):
    employee_name: str
    weeks: List[WeeklySchedule]