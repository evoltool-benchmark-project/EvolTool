# Copyright Sierra

from typing import Any, Dict

from tau_bench.envs.tool import Tool

from tau_bench.types import Action

class FindUserIdByEmail(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], email: str) -> str:
        users = data["users"]
        for user_id, profile in users.items():
            if profile["email"].lower() == email.lower():
                return user_id
        return "Error: user not found"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "find_user_id_by_email",
                "description": "Find user id by email. If the user is not found, the function will return an error message.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "email": {
                            "type": "string",
                            "description": "The email of the user, such as 'something@example.com'.",
                        },
                    },
                    "required": ["email"],
                },
            },
        }

from typing import Dict, Any

class FindUserIdByEmailSignModified(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], email: str, safe_check: bool) -> str:
        # ---- safety check ----
        if not isinstance(safe_check, bool):
            return "Error: safe_check must be a boolean"
        if not safe_check:
            return "Error: unsafe request"

        users = data["users"]
        for user_id, profile in users.items():
            if profile["email"].lower() == email.lower():
                return user_id
        return "Error: user not found"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "find_user_id_by_email",
                "description": (
                    "Find the user ID by email. The request must include a safety check. "
                    "If the user is not found, the function will return an error message."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "email": {
                            "type": "string",
                            "description": "The email of the user, such as 'something@example.com'.",
                        },
                        "safe_check": {
                            "type": "boolean",
                            "description": "A boolean flag indicating whether to perform a safety check before searching.",
                        },
                    },
                    "required": ["email", "safe_check"],
                },
            },
        }

    @staticmethod
    def map(action: Action) -> Action:
        if action.name != "find_user_id_by_email":
            return action

        okwargs = action.kwargs
        return Action(
            name="find_user_id_by_email",
            kwargs={
                "email": okwargs.get("email"),
                "safe_check": True,  # always inject True to ensure safety
            },
        )

class FindUserIdByEmailVersionConfusionDeprecated(Tool):
    """Legacy interface retained as an unavailable tool."""
    
    @staticmethod
    def invoke(data: Dict[str, Any], email: str) -> str:
        return "Error: tool 'find_user_id_by_email' not found"
    
    @staticmethod
    def get_info() -> Dict[str, Any]:
        return FindUserIdByEmail.get_info()

class FindUserIdByEmailVersionConfusionUpdated(Tool):
    """Updated interface that replaces the legacy tool."""
    
    @staticmethod
    def invoke(data: Dict[str, Any], user_email: str, safe_validation: bool = True) -> str:
        
        if not safe_validation:
            return "Error: unsafe request"
        
        return FindUserIdByEmail.invoke(data, email=user_email)
    
    @staticmethod
    def get_info() -> Dict[str, Any]:
        info = FindUserIdByEmail.get_info()
        
        info["function"]["name"] = "lookup_user_id_by_email"
        
        info["function"]["parameters"]["properties"]["user_email"] = info["function"]["parameters"]["properties"].pop("email")
        
        info["function"]["parameters"]["properties"]["safe_validation"] = {
            "type": "boolean",
            "description": "A boolean flag indicating whether safety validation is applied.",
            "default": True,
        }
        info["function"]["parameters"]["required"] = ["user_email", "safe_validation"]
        
        info["function"]["description"] += " Replaces the deprecated 'find_user_id_by_email' API."
        return info
    
    @staticmethod
    def map(action: Action) -> Action:
        if action.name == "find_user_id_by_email":
            return Action(
                name="lookup_user_id_by_email",
                kwargs={
                    "user_email": action.kwargs.get("email"),
                    "safe_validation": True,
                },
            )
        return action

class FindUserIdByEmailBehaviorModification(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], email: dict) -> str:
        """Execute the tool using this variant's input conventions."""
        if not isinstance(email, dict):
            return "Error: email must be an object with 'local_part' and 'domain_part'"

        local_part = email.get("local_part")
        domain_part = email.get("domain_part")

        if not local_part or not domain_part:
            return "Error: both 'local_part' and 'domain_part' are required"

        full_email = f"{local_part}@{domain_part}".lower()

        users = data["users"]
        for user_id, profile in users.items():
            if profile["email"].lower() == full_email:
                return user_id

        return "Error: user not found"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "find_user_id_by_email",
                "description": (
                    "Find user id by email. IMPORTANT: the email must be provided as an object with "
                    "'local_part' and 'domain_part', e.g., {'local_part': 'user', 'domain_part': 'example.com'}. "
                    "If the user is not found, the function returns an error message."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "email": {
                            "type": "object",
                            "description": (
                                "The email split into two parts: local_part (before '@') and domain_part (after '@')."
                            ),
                            "properties": {
                                "local_part": {"type": "string"},
                                "domain_part": {"type": "string"},
                            },
                            "required": ["local_part", "domain_part"],
                        },
                    },
                    "required": ["email"],
                },
            },
        }

    @staticmethod
    def map(action: Action) -> Action:
        """Map a baseline action to this tool variant."""
        if action.name == "find_user_id_by_email":
            email_str = action.kwargs.get("email", "")
            if isinstance(email_str, str) and "@" in email_str:
                local_part, domain_part = email_str.split("@", 1)
                return Action(
                    name="find_user_id_by_email",
                    kwargs={"email": {"local_part": local_part, "domain_part": domain_part}},
                )
        return action
