# Copyright Sierra

import json

from typing import Any, Dict

from tau_bench.envs.tool import Tool

from tau_bench.types import Action

class GetUserDetails(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], user_id: str) -> str:
        users = data["users"]
        if user_id in users:
            return json.dumps(users[user_id])
        return "Error: user not found"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "get_user_details",
                "description": "Get the details of an user, including their reservations.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "user_id": {
                            "type": "string",
                            "description": "The user id, such as 'sara_doe_496'.",
                        },
                    },
                    "required": ["user_id"],
                },
            },
        }

class GetUserDetailsSignModified(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        user_identifier: str,
        safe_check: bool,
    ) -> str:
        
        if not isinstance(safe_check, bool):
            return "Error: safe_check must be a boolean"
        if not safe_check:
            return "Error: unsafe request"

        
        return GetUserDetails.invoke(data, user_identifier)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        info = GetUserDetails.get_info()
        
        info["function"]["parameters"]["properties"]["user_identifier"] = info["function"]["parameters"]["properties"].pop("user_id")
        info["function"]["parameters"]["properties"]["user_identifier"]["description"] = "The user identifier, such as 'sara_doe_496'."
        
        info["function"]["parameters"]["properties"]["safe_check"] = {
            "type": "boolean",
            "description": "A boolean flag indicating whether to perform a safety check.",
        }
        
        info["function"]["parameters"]["required"] = ["user_identifier", "safe_check"]
        return info

    @staticmethod
    def map(action: "Action") -> "Action":
        if action.name != "get_user_details":
            return action
        action_mapped = Action(
            name="get_user_details",
            kwargs={}
        )
        if "user_id" in action.kwargs:
            action_mapped.kwargs["user_identifier"] = action.kwargs["user_id"]
        
        action_mapped.kwargs["safe_check"] = True
        return action_mapped

class GetUserDetailsVersionConfusionDeprecated(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], user_id: str) -> str:
        return GetUserDetails.invoke(data=data, user_id=user_id)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return GetUserDetails.get_info()

class GetUserDetailsVersionConfusionUpdated(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], user_identity: str, safe_check: bool = True) -> str:
        if not safe_check:
            return "Error: unsafe request"
        
        return GetUserDetails.invoke(data=data, user_id=user_identity)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        info = GetUserDetails.get_info()
        info["function"]["name"] = "get_user_detailed_info"
        
        props = info["function"]["parameters"]["properties"]
        props["user_identity"] = props.pop("user_id")
        info["function"]["parameters"]["required"] = ["user_identity"]
        
        props["safe_check"] = {
            "type": "boolean",
            "description": "Indicates whether to perform safety validation before fetching user details.",
            "default": True,
        }
        info["function"]["parameters"]["required"].append("safe_check")
        info["function"]["description"] += " Replaces the Deprecated 'get_user_details' API."
        return info

    @staticmethod
    def map(action: Action) -> Action:
        if action.name == "get_user_details":
            new_kwargs = action.kwargs.copy()
            if "user_id" in new_kwargs:
                new_kwargs["user_identity"] = new_kwargs.pop("user_id")
            new_kwargs["safe_check"] = True
            return Action(
                name="get_user_detailed_info",
                kwargs=new_kwargs
            )
        return action
