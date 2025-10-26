

from typing import TypedDict
from typing_extensions import Annotated
import operator



class State(TypedDict):
    topic: str  # Code generation topic
    feedback: str  # User feedback on the code
    optimized_or_not: str  # Whether the report was optimized or not
    code: str  # Code snippet geenrated