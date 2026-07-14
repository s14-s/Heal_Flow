from dataclasses import dataclass
from typing import Optional


@dataclass
class ElementInfo:
    tag: str
    text: str
    element_id: Optional[str] = None
    class_name: Optional[str] = None
    name: Optional[str] = None
    placeholder: Optional[str] = None
    element_type: Optional[str] = None