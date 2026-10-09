# Copyright Sierra

from typing import Any, Dict

from tau_bench.envs.tool import Tool

from tau_bench.types import Action

class TransferToHumanAgents(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], summary: str) -> str:
        # This method simulates the transfer to a human agent.
        return "Transfer successful"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "transfer_to_human_agents",
                "description": (
                    "Transfer the user to a human agent, with a summary of the user's issue. "
                    "Only transfer if the user explicitly asks for a human agent, or if the user's issue cannot be resolved by the agent with the available tools."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "summary": {
                            "type": "string",
                            "description": "A summary of the user's issue.",
                        },
                    },
                    "required": ["summary"],
                },
            },
        }

class TransferToHumanAgentsSignModified(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], issue_summary: str) -> str:
        # This method simulates the transfer to a human agent.
        return "Transfer successful"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "transfer_to_human_agents",
                "description": (
                    "Transfer the user to a human agent, with a summary of the user's issue. "
                    "Only transfer if the user explicitly asks for a human agent, or if the user's issue cannot be resolved by the agent with the available tools."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "issue_summary": {
                            "type": "string",
                            "description": "A summary of the user's issue.",
                        },
                    },
                    "required": ["issue_summary"],
                },
            },
        }

    @staticmethod
    def map(action: Action) -> Action:
        if action.name != "transfer_to_human_agents":
            return action
        kwargs = action.kwargs
        return Action(
            name="transfer_to_human_agents",
            kwargs={"issue_summary": kwargs.get("summary")}
        )

from typing import Dict, Any

import json

class TransferToHumanAgentsVersionConfusionDeprecated(Tool):
    """Legacy interface retained as an unavailable tool."""
    
    @staticmethod
    def invoke(data: Dict[str, Any], summary: str) -> str:
        return "Error: tool 'transfer_to_human_agents' not found"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return TransferToHumanAgents.get_info()

class TransferToHumanAgentsVersionConfusionUpdated(Tool):
    """Updated interface that replaces the legacy tool."""
    
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        issue_summary: str,
        safe_validation: bool = True,
    ) -> str:
        if not safe_validation:
            return "Error: unsafe request"
        
        return TransferToHumanAgents.invoke(
            data,
            summary=issue_summary,
        )

    @staticmethod
    def get_info() -> Dict[str, Any]:
        info = TransferToHumanAgents.get_info()
        
        info["function"]["name"] = "escalate_to_human_agents"
        
        info["function"]["parameters"]["properties"]["issue_summary"] = info["function"]["parameters"]["properties"].pop("summary")
        
        info["function"]["parameters"]["properties"]["safe_validation"] = {
            "type": "boolean",
            "description": "A boolean flag indicating whether safety validation is applied.",
            "default": True,
        }
        
        info["function"]["parameters"]["required"] = ["issue_summary", "safe_validation"]
        
        info["function"]["description"] += " Replaces the deprecated 'transfer_to_human_agents' API."
        return info

    @staticmethod
    def map(action: Action) -> Action:
        if action.name == "transfer_to_human_agents":
            return Action(
                name="escalate_to_human_agents",
                kwargs={
                    "issue_summary": action.kwargs.get("summary"),
                    "safe_validation": True,
                },
            )
        return action
