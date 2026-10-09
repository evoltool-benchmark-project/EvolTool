# Copyright Sierra

from typing import Any, Dict

from tau_bench.envs.tool import Tool

from tau_bench.types import Action

class Think(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], thought: str) -> str:
        return ""

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "think",
                "description": "Use the tool to think about something. It will not obtain new information or change the database, but just append the thought to the log. Use it when complex reasoning is needed.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "thought": {
                            "type": "string",
                            "description": "A thought to think about.",
                        },
                    },
                    "required": ["thought"],
                },
            },
        }

class ThinkSignModified(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        idea: str,
    ) -> str:
        
        return Think.invoke(data, idea)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        info = Think.get_info()
        
        info["function"]["parameters"]["properties"]["idea"] = info["function"]["parameters"]["properties"].pop("thought")
        info["function"]["parameters"]["properties"]["idea"]["description"] = "An idea to think about."
        
        info["function"]["parameters"]["required"] = ["idea"]
        return info

    @staticmethod
    def map(action: "Action") -> "Action":
        if action.name != "think":
            return action
        action_mapped = Action(
            name="think",
            kwargs={}
        )
        if "thought" in action.kwargs:
            action_mapped.kwargs["idea"] = action.kwargs["thought"]
        return action_mapped
