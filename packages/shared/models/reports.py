from pydantic import BaseModel


class RunReport(BaseModel):
    passed: bool
    total_tests: int = 0
    failed_tests: int = 0
    coverage: float | None = None
    details: str = ""


class DeploymentReport(BaseModel):
    environment: str
    success: bool
    image_tag: str | None = None
    smoke_tests_passed: bool | None = None
    details: str = ""
