
from typing_extensions import Literal
from pydantic import BaseModel, Field
from typing import List

class Feedback(BaseModel):
    is_optimized: Literal["optimized", "not_optimized"] = Field(
        description="Decide if the code is optimized or not.",
    )
    feedback: str = Field(
        description="If the code is not optimized, provide feedback on how to optimize it.",
    )


