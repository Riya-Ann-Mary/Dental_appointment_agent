from typing import TypedDict, Annotated, Literal, Optional, List
from langchain_core.messages import BaseMessage
import operator



IntentType = Literal[
    "get_info",
    "book",
    "cancel",
    "reschedule",
    "unknown",
    "end",
]

RouteTarget = Literal[
    "info_agent",
    "booking_agent",
    "cancellation_agent",
    "rescheduling_agent",
    "end",
]

class AppointmentState(TypedDict):
    """State of the appointment scheduling process."""
    
    messages: Annotated[List[BaseMessage], operator.add, ]

    intent : Optional[IntentType]
    next_agent : Optional[RouteTarget]

    patient_id : Optional[str]
    requested_specialization: Optional[str]
    requested_doctor: Optional[str]
    requested_date_slot: Optional[str]

    final_response: Optional[str]