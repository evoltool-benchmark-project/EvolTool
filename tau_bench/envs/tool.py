import abc
from typing import Any
from tau_bench.types import Action


class Tool(abc.ABC):
    @staticmethod
    def invoke(*args, **kwargs):
        raise NotImplementedError

    @staticmethod
    def get_info() -> dict[str, Any]:
        raise NotImplementedError

    @staticmethod
    def map(action: Action) -> Action:
        """Map a baseline action to this tool's interface."""
        return action
