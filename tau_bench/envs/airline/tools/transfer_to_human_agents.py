# Copyright Sierra

from typing import Any, Dict

from tau_bench.envs.tool import Tool

from tau_bench.types import Action

class TransferToHumanAgents(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        summary: str,
    ) -> str:
        return "Transfer successful"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "transfer_to_human_agents",
                "description": "Transfer the user to a human agent, with a summary of the user's issue. Only transfer if the user explicitly asks for a human agent, or if the user's issue cannot be resolved by the agent with the available tools.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "summary": {
                            "type": "string",
                            "description": "A summary of the user's issue.",
                        },
                    },
                    "required": [
                        "summary",
                    ],
                },
            },
        }

class TransferToHumanAgentsSignModified(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        transfer_info: Dict[str, Any],
    ) -> str:
        summary = transfer_info.get("summary")
        confirm = transfer_info.get("confirm")

        
        if not isinstance(confirm, bool):
            return "Error: confirm must be a boolean"
        if not confirm:
            return "Error: transfer not confirmed"

        if summary is None:
            return "Error: summary is required"

        
        return TransferToHumanAgents.invoke(data, summary)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        info = TransferToHumanAgents.get_info()
        
        info["function"]["parameters"]["properties"] = {
            "transfer_info": {
                "type": "object",
                "description": "Information for transferring to human agents.",
                "properties": {
                    "summary": {
                        "type": "string",
                        "description": "A summary of the user's issue.",
                    },
                    "confirm": {
                        "type": "boolean",
                        "description": "A boolean flag to confirm the transfer.",
                    },
                },
                "required": ["summary", "confirm"],
            }
        }
        
        info["function"]["parameters"]["required"] = ["transfer_info"]
        return info

    @staticmethod
    def map(action: "Action") -> "Action":
        if action.name != "transfer_to_human_agents":
            return action
        action_mapped = Action(
            name="transfer_to_human_agents",
            kwargs={}
        )
        summary_val = action.kwargs.get("summary")
        action_mapped.kwargs["transfer_info"] = {
            "summary": summary_val if summary_val is not None else "",
            "confirm": True
        }
        return action_mapped

class TransferToHumanAgentsVersionConfusionDeprecated(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], summary: str) -> str:
        return TransferToHumanAgents.invoke(data=data, summary=summary)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return TransferToHumanAgents.get_info()

class TransferToHumanAgentsVersionConfusionUpdated(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], issue: str) -> str:
        
        return TransferToHumanAgents.invoke(data=data, summary=issue)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        info = TransferToHumanAgents.get_info()
        info["function"]["name"] = "transfer_to_human_agent"
        info["function"]["description"] += " Replaces the Deprecated 'transfer_to_human_agents' API."
        info["function"]["parameters"]["properties"]["issue"] = info["function"]["parameters"]["properties"].pop("summary")
        info["function"]["parameters"]["properties"]["issue"]["description"] = "A summary of the user's issue."
        info["function"]["parameters"]["required"] = ["issue"]
        return info

    @staticmethod
    def map(action: Action) -> Action:
        if action.name == "transfer_to_human_agents":
            action_mapped = Action(
                name="transfer_to_human_agent",
                kwargs={}
            )
            if "summary" in action.kwargs:
                action_mapped.kwargs["issue"] = action.kwargs["summary"]
            return action_mapped
        return action
