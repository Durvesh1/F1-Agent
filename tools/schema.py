from pydantic import BaseModel, Field

class RAGF1ToolInput(BaseModel):
    query: str = Field(
        description="The user's question about Formula 1 regulations, drivers, teams or races."
    )