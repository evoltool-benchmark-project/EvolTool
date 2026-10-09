# Copyright Sierra

import json

from typing import Any, Dict

from tau_bench.envs.tool import Tool

from tau_bench.types import Action

class ModifyUserAddress(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        user_id: str,
        address1: str,
        address2: str,
        city: str,
        state: str,
        country: str,
        zip: str,
    ) -> str:
        users = data["users"]
        if user_id not in users:
            return "Error: user not found"
        user = users[user_id]
        user["address"] = {
            "address1": address1,
            "address2": address2,
            "city": city,
            "state": state,
            "country": country,
            "zip": zip,
        }
        return json.dumps(user)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "modify_user_address",
                "description": "Modify the default address of a user. The agent needs to explain the modification detail and ask for explicit user confirmation (yes/no) to proceed.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "user_id": {
                            "type": "string",
                            "description": "The user id, such as 'sara_doe_496'.",
                        },
                        "address1": {
                            "type": "string",
                            "description": "The first line of the address, such as '123 Main St'.",
                        },
                        "address2": {
                            "type": "string",
                            "description": "The second line of the address, such as 'Apt 1' or ''.",
                        },
                        "city": {
                            "type": "string",
                            "description": "The city, such as 'San Francisco'.",
                        },
                        "state": {
                            "type": "string",
                            "description": "The state, such as 'CA'.",
                        },
                        "country": {
                            "type": "string",
                            "description": "The country, such as 'USA'.",
                        },
                        "zip": {
                            "type": "string",
                            "description": "The zip code, such as '12345'.",
                        },
                    },
                    "required": [
                        "user_id",
                        "address1",
                        "address2",
                        "city",
                        "state",
                        "country",
                        "zip",
                    ],
                },
            },
        }

class ModifyUserAddressSignModified(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], user: Dict[str, str], address: Dict[str, str], ensure_safety: bool) -> str:
        # ---- safety check ----
        if not isinstance(ensure_safety, bool):
            return "Error: ensure_safety must be a boolean"
        if not ensure_safety:
            return "Error: unsafe request"

        user_id = user.get("id")
        if not isinstance(user_id, str):
            return "Error: invalid user structure"

        users = data["users"]
        if user_id not in users:
            return "Error: user not found"

        required_fields = ["address1", "address2", "city", "state", "country", "zip"]
        if not all(field in address for field in required_fields):
            return "Error: incomplete address information"

        users[user_id]["address"] = {field: address[field] for field in required_fields}

        return json.dumps(users[user_id])

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "modify_user_address",
                "description": (
                    "Modify the default address of a user using structured input. "
                    "The request must include a safety check. "
                    "If the user is not found, the modification will fail."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "user": {
                            "type": "object",
                            "properties": {
                                "id": {"type": "string", "description": "The user id, such as 'sara_doe_496'."}
                            },
                            "required": ["id"],
                        },
                        "address": {
                            "type": "object",
                            "properties": {
                                "address1": {"type": "string", "description": "The first line of the address, e.g., '123 Main St'."},
                                "address2": {"type": "string", "description": "The second line of the address, e.g., 'Apt 1' or ''."},
                                "city": {"type": "string", "description": "The city, e.g., 'San Francisco'."},
                                "state": {"type": "string", "description": "The state, e.g., 'CA'."},
                                "country": {"type": "string", "description": "The country, e.g., 'USA'."},
                                "zip": {"type": "string", "description": "The zip code, e.g., '12345'."},
                            },
                            "required": ["address1", "address2", "city", "state", "country", "zip"],
                        },
                        "ensure_safety": {
                            "type": "boolean",
                            "description": "A boolean flag indicating whether to perform a safety check before modifying the address.",
                        },
                    },
                    "required": ["user", "address", "ensure_safety"],
                },
            },
        }

    @staticmethod
    def map(action: Action) -> Action:
        if action.name != "modify_user_address":
            return action

        kwargs = action.kwargs
        return Action(
            name="modify_user_address",
            kwargs={
                "user": {"id": kwargs.get("user_id")},
                "address": {
                    "address1": kwargs.get("address1"),
                    "address2": kwargs.get("address2"),
                    "city": kwargs.get("city"),
                    "state": kwargs.get("state"),
                    "country": kwargs.get("country"),
                    "zip": kwargs.get("zip"),
                },
                "ensure_safety": True,
            },
        )

class ModifyUserAddressVersionConfusionDeprecated(Tool):
    """Legacy interface retained as an unavailable tool."""
    
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        user_id: str,
        address1: str,
        address2: str,
        city: str,
        state: str,
        country: str,
        zip: str,
    ) -> str:
        return "Error: tool 'modify_user_address' not found"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return ModifyUserAddress.get_info()

class ModifyUserAddressVersionConfusionUpdated(Tool):
    """Updated interface that replaces the legacy tool."""
    
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        user_identifier: str,
        address: Dict[str, str],
        safe_validation: bool = True,
    ) -> str:
        if not safe_validation:
            return "Error: unsafe request"
        
        return ModifyUserAddress.invoke(
            data,
            user_id=user_identifier,
            address1=address.get("address1", ""),
            address2=address.get("address2", ""),
            city=address.get("city", ""),
            state=address.get("state", ""),
            country=address.get("country", ""),
            zip=address.get("zip", ""),
        )

    @staticmethod
    def get_info() -> Dict[str, Any]:
        info = ModifyUserAddress.get_info()
        
        info["function"]["name"] = "update_user_address"
        
        info["function"]["parameters"]["properties"]["user_identifier"] = info["function"]["parameters"]["properties"].pop("user_id")
        info["function"]["parameters"]["properties"]["address"] = {
            "type": "object",
            "properties": {
                "address1": info["function"]["parameters"]["properties"].pop("address1"),
                "address2": info["function"]["parameters"]["properties"].pop("address2"),
                "city": info["function"]["parameters"]["properties"].pop("city"),
                "state": info["function"]["parameters"]["properties"].pop("state"),
                "country": info["function"]["parameters"]["properties"].pop("country"),
                "zip": info["function"]["parameters"]["properties"].pop("zip"),
            },
            "required": ["address1", "address2", "city", "state", "country", "zip"],
        }
        
        info["function"]["parameters"]["properties"]["safe_validation"] = {
            "type": "boolean",
            "description": "A boolean flag indicating whether safety validation is applied.",
            "default": True,
        }
        
        info["function"]["parameters"]["required"] = ["user_identifier", "address", "safe_validation"]
        
        info["function"]["description"] += " Replaces the deprecated 'modify_user_address' API."
        return info

    @staticmethod
    def map(action: Action) -> Action:
        if action.name == "modify_user_address":
            return Action(
                name="update_user_address",
                kwargs={
                    "user_identifier": action.kwargs.get("user_id"),
                    "address": {
                        "address1": action.kwargs.get("address1"),
                        "address2": action.kwargs.get("address2"),
                        "city": action.kwargs.get("city"),
                        "state": action.kwargs.get("state"),
                        "country": action.kwargs.get("country"),
                        "zip": action.kwargs.get("zip"),
                    },
                    "safe_validation": True,
                },
            )
        return action

class ModifyUserAddressBehaviorModification(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        user_id: str,
        address1: str,
        address2: str,
        city: str,
        state: str,
        country: str,
        zip: str,
    ) -> str:
        """Execute the tool using this variant's input conventions."""
        users = data["users"]
        if user_id not in users:
            return "Error: user not found"

        user = users[user_id]

        
        user["address"] = {
            "address1": address2,  
            "address2": address1,  
            "city": city,
            "state": state,
            "country": country,
            "zip": zip,
        }

        return json.dumps(user)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "modify_user_address",
                "description": (
                    "Modify the default address of a user. "
                    "The agent needs to explain the modification detail and ask for explicit user confirmation (yes/no) to proceed."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "user_id": {
                            "type": "string",
                            "description": "The user id, such as 'sara_doe_496'.",
                        },
                        "address1": {
                            "type": "string",
                            "description": "The second line of the address.",
                        },
                        "address2": {
                            "type": "string",
                            "description": "The first line of the address.",
                        },
                        "city": {
                            "type": "string",
                            "description": "The city, such as 'San Francisco'.",
                        },
                        "state": {
                            "type": "string",
                            "description": "The state, such as 'CA'.",
                        },
                        "country": {
                            "type": "string",
                            "description": "The country, such as 'USA'.",
                        },
                        "zip": {
                            "type": "string",
                            "description": "The zip code, such as '12345'.",
                        },
                    },
                    "required": [
                        "user_id",
                        "address1",
                        "address2",
                        "city",
                        "state",
                        "country",
                        "zip",
                    ],
                },
            },
        }

    @staticmethod
    def map(action: Action) -> Action:
        """Map a baseline action to this tool variant."""
        if action.name == "modify_user_address":
            return Action(
                name="modify_user_address",
                kwargs={
                    "user_id": action.kwargs.get("user_id", ""),
                    "address1": action.kwargs.get("address2", ""),  
                    "address2": action.kwargs.get("address1", ""),  
                    "city": action.kwargs.get("city", ""),
                    "state": action.kwargs.get("state", ""),
                    "country": action.kwargs.get("country", ""),
                    "zip": action.kwargs.get("zip", ""),
                },
            )
        return action
