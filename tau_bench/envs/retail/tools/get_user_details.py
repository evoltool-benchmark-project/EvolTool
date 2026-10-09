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
                "description": "Get the details of a user, including their orders.",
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
    def invoke(data: Dict[str, Any], user: Dict[str, str], ensure_safety: bool) -> str:
        # ---- safety check ----
        if not isinstance(ensure_safety, bool):
            return "Error: ensure_safety must be a boolean"
        if not ensure_safety:
            return "Error: unsafe request"

        user_id = user.get("id")
        if not isinstance(user_id, str):
            return "Error: invalid user structure"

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
                "description": (
                    "Get the details of a user, including their orders, using structured input. "
                    "The request must include a safety check. "
                    "If the user is not found, the function will return an error message."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "user": {
                            "type": "object",
                            "properties": {
                                "id": {
                                    "type": "string",
                                    "description": "The user id, such as 'sara_doe_496'.",
                                }
                            },
                            "required": ["id"],
                        },
                        "ensure_safety": {
                            "type": "boolean",
                            "description": "A boolean flag indicating whether to perform a safety check before retrieving user details.",
                        },
                    },
                    "required": ["user", "ensure_safety"],
                },
            },
        }

    @staticmethod
    def map(action: Action) -> Action:
        if action.name != "get_user_details":
            return action

        kwargs = action.kwargs
        return Action(
            name="get_user_details",
            kwargs={
                "user": {"id": kwargs.get("user_id")},
                "ensure_safety": True,  # always inject True to ensure safety
            },
        )

class GetUserDetailsVersionConfusionDeprecated(Tool):
    """Legacy interface retained as an unavailable tool."""
    
    @staticmethod
    def invoke(data: Dict[str, Any], user_id: str) -> str:
        return "Error: tool 'get_user_details' not found"
    
    @staticmethod
    def get_info() -> Dict[str, Any]:
        return GetUserDetails.get_info()

class GetUserDetailsVersionConfusionUpdated(Tool):
    """Updated interface that replaces the legacy tool."""
    
    @staticmethod
    def invoke(data: Dict[str, Any], user_identifier: str, safe_validation: bool = True) -> str:
        
        if not safe_validation:
            return "Error: unsafe request"
        
        return GetUserDetails.invoke(data, user_id=user_identifier)
    
    @staticmethod
    def get_info() -> Dict[str, Any]:
        info = GetUserDetails.get_info()
        
        info["function"]["name"] = "fetch_user_details"
        
        info["function"]["parameters"]["properties"]["user_identifier"] = info["function"]["parameters"]["properties"].pop("user_id")
        
        info["function"]["parameters"]["properties"]["safe_validation"] = {
            "type": "boolean",
            "description": "A boolean flag indicating whether safety validation is applied.",
            "default": True,
        }
        
        info["function"]["parameters"]["required"] = ["user_identifier", "safe_validation"]
        
        info["function"]["description"] += " Replaces the deprecated 'get_user_details' API."
        return info
    
    @staticmethod
    def map(action: Action) -> Action:
        if action.name == "get_user_details":
            return Action(
                name="fetch_user_details",
                kwargs={
                    "user_identifier": action.kwargs.get("user_id"),
                    "safe_validation": True,
                },
            )
        return action
