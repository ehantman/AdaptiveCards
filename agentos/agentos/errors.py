class AgentOSError(Exception):
    """Base class for all AgentOS errors."""


class NotFound(AgentOSError):
    pass


class AlreadyRegistered(AgentOSError):
    pass


class ToolError(AgentOSError):
    pass


class WorkflowError(AgentOSError):
    pass


class StepFailed(WorkflowError):
    def __init__(self, step_id: str, cause: BaseException):
        super().__init__(f"step {step_id!r} failed: {cause}")
        self.step_id = step_id
        self.cause = cause


class CycleDetected(WorkflowError):
    pass
