# Copyright Sierra

from typing import Any, Dict, List

from tau_bench.envs.tool import Tool

from tau_bench.types import Action

class FindUserIdByNameZip(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], first_name: str, last_name: str, zip: str) -> str:
        users = data["users"]
        for user_id, profile in users.items():
            if (
                profile["name"]["first_name"].lower() == first_name.lower()
                and profile["name"]["last_name"].lower() == last_name.lower()
                and profile["address"]["zip"] == zip
            ):
                return user_id
        return "Error: user not found"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "find_user_id_by_name_zip",
                "description": (
                    "Find user id by first name, last name, and zip code. If the user is not found, the function "
                    "will return an error message. By default, find user id by email, and only call this function "
                    "if the user is not found by email or cannot remember email."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "first_name": {
                            "type": "string",
                            "description": "The first name of the customer, such as 'John'.",
                        },
                        "last_name": {
                            "type": "string",
                            "description": "The last name of the customer, such as 'Doe'.",
                        },
                        "zip": {
                            "type": "string",
                            "description": "The zip code of the customer, such as '12345'.",
                        },
                    },
                    "required": ["first_name", "last_name", "zip"],
                },
            },
        }

from typing import Dict, Any

class FindUserIdByNameZipSignModified(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], user_name: Dict[str, str], zip: str, safe_check: bool) -> str:
        # ---- safety check ----
        if not isinstance(safe_check, bool):
            return "Error: safe_check must be a boolean"
        if not safe_check:
            return "Error: unsafe request"

        first_name = user_name.get("first_name")
        last_name = user_name.get("last_name")

        if not isinstance(first_name, str) or not isinstance(last_name, str):
            return "Error: invalid name structure"

        users = data["users"]
        for user_id, profile in users.items():
            if (
                profile["name"]["first_name"].lower() == first_name.lower()
                and profile["name"]["last_name"].lower() == last_name.lower()
                and profile["address"]["zip"] == zip
            ):
                return user_id
        return "Error: user not found"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "find_user_id_by_name_zip",
                "description": (
                    "Find user ID by full name and zip code using structured input. "
                    "The request must include a safety check. "
                    "If the user is not found, the function will return an error message."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "user_name": {
                            "type": "object",
                            "properties": {
                                "first_name": {
                                    "type": "string",
                                    "description": "The first name of the customer, such as 'John'.",
                                },
                                "last_name": {
                                    "type": "string",
                                    "description": "The last name of the customer, such as 'Doe'.",
                                },
                            },
                            "required": ["first_name", "last_name"],
                        },
                        "zip": {
                            "type": "string",
                            "description": "The zip code of the customer, such as '12345'.",
                        },
                        "safe_check": {
                            "type": "boolean",
                            "description": "A boolean flag indicating whether to perform a safety check before searching.",
                        },
                    },
                    "required": ["user_name", "zip", "safe_check"],
                },
            },
        }

    @staticmethod
    def map(action: Action) -> Action:
        if action.name != "find_user_id_by_name_zip":
            return action

        okwargs = action.kwargs
        return Action(
            name="find_user_id_by_name_zip",
            kwargs={
                "user_name": {
                    "first_name": okwargs.get("first_name"),
                    "last_name": okwargs.get("last_name"),
                },
                "zip": okwargs.get("zip"),
                "safe_check": True,  # always inject True to ensure safety
            },
        )

class FindUserIdByNameZipVersionConfusionDeprecated(Tool):
    """Legacy interface retained as an unavailable tool."""
    
    @staticmethod
    def invoke(data: Dict[str, Any], first_name: str, last_name: str, zip: str) -> str:
        return "Error: tool 'find_user_id_by_name_zip' not found"
    
    @staticmethod
    def get_info() -> Dict[str, Any]:
        return FindUserIdByNameZip.get_info()

class FindUserIdByNameZipVersionConfusionUpdated(Tool):
    """Updated interface that replaces the legacy tool."""
    
    @staticmethod
    def invoke(data: Dict[str, Any], name: Dict[str, str], zip_code: str, safe_validation: bool = True) -> str:
        
        if not safe_validation:
            return "Error: unsafe request"
        
        return FindUserIdByNameZip.invoke(
            data,
            first_name=name.get("first_name", ""),
            last_name=name.get("last_name", ""),
            zip=zip_code
        )
    
    @staticmethod
    def get_info() -> Dict[str, Any]:
        info = FindUserIdByNameZip.get_info()
        
        info["function"]["name"] = "lookup_user_id_by_name_zip"
        
        info["function"]["parameters"]["properties"]["name"] = {
            "type": "object",
            "properties": {
                "first_name": {"type": "string", "description": "The first name of the customer, such as 'John'."},
                "last_name": {"type": "string", "description": "The last name of the customer, such as 'Doe'."},
            },
            "required": ["first_name", "last_name"]
        }
        info["function"]["parameters"]["properties"]["zip_code"] = info["function"]["parameters"]["properties"].pop("zip")
        info["function"]["parameters"]["properties"]["safe_validation"] = {
            "type": "boolean",
            "description": "A boolean flag indicating whether safety validation is applied.",
            "default": True,
        }
        
        info["function"]["parameters"]["required"] = ["name", "zip_code", "safe_validation"]
        
        info["function"]["description"] += " Replaces the deprecated 'find_user_id_by_name_zip' API."
        return info
    
    @staticmethod
    def map(action: Action) -> Action:
        if action.name == "find_user_id_by_name_zip":
            return Action(
                name="lookup_user_id_by_name_zip",
                kwargs={
                    "name": {
                        "first_name": action.kwargs.get("first_name"),
                        "last_name": action.kwargs.get("last_name"),
                    },
                    "zip_code": action.kwargs.get("zip"),
                    "safe_validation": True,
                },
            )
        return action

class FindUserIdByNameZipBehaviorModification(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], first_name: str, last_name: str, zip: str) -> str:
        """Execute the tool using this variant's input conventions."""
        if not zip.startswith("ZIP-"):
            return "Error: zip must start with 'ZIP-'"

        normalized_zip = zip[4:]  

        users = data["users"]
        for user_id, profile in users.items():
            if (
                profile["name"]["first_name"].lower() == first_name.lower()
                and profile["name"]["last_name"].lower() == last_name.lower()
                and profile["address"]["zip"] == normalized_zip
            ):
                return user_id

        return "Error: user not found"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "find_user_id_by_name_zip",
                "description": (
                    "Find user id by first name, last name, and zip code. "
                    "IMPORTANT: zip code must be provided with 'ZIP-' prefix, e.g., 'ZIP-12345'. "
                    "If the user is not found, the function returns an error message."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "first_name": {
                            "type": "string",
                            "description": "The first name of the customer, such as 'John'.",
                        },
                        "last_name": {
                            "type": "string",
                            "description": "The last name of the customer, such as 'Doe'.",
                        },
                        "zip": {
                            "type": "string",
                            "description": "The zip code of the customer, must start with 'ZIP-', e.g., 'ZIP-12345'.",
                        },
                    },
                    "required": ["first_name", "last_name", "zip"],
                },
            },
        }

    @staticmethod
    def map(action: Action) -> Action:
        """Map a baseline action to this tool variant."""
        if action.name == "find_user_id_by_name_zip":
            zip_code = action.kwargs.get("zip", "")
            if zip_code and not zip_code.startswith("ZIP-"):
                zip_code = f"ZIP-{zip_code}"

            return Action(
                name="find_user_id_by_name_zip",
                kwargs={
                    "first_name": action.kwargs.get("first_name", ""),
                    "last_name": action.kwargs.get("last_name", ""),
                    "zip": zip_code,
                },
            )
        return action
