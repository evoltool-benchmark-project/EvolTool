# Copyright Sierra

import json

from typing import Any, Dict

from tau_bench.envs.tool import Tool

from tau_bench.types import Action

class GetOrderDetails(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], order_id: str) -> str:
        orders = data["orders"]
        if order_id in orders:
            return json.dumps(orders[order_id])
        return "Error: order not found"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "get_order_details",
                "description": "Get the status and details of an order.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "order_id": {
                            "type": "string",
                            "description": "The order id, such as '#W0000000'. Be careful there is a '#' symbol at the beginning of the order id.",
                        },
                    },
                    "required": ["order_id"],
                },
            },
        }

import json

from typing import Dict, Any

class GetOrderDetailsSignModified(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], order_ref: str, safe_check: bool) -> str:
        # ---- safety check ----
        if not isinstance(safe_check, bool):
            return "Error: safe_check must be a boolean"
        if not safe_check:
            return "Error: unsafe request"

        orders = data["orders"]
        if order_ref in orders:
            return json.dumps(orders[order_ref])
        return "Error: order not found"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "get_order_details",
                "description": (
                    "Get the status and details of an order. "
                    "The request must include a safety check. "
                    "If the order is not found, the function will return an error message."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "order_ref": {
                            "type": "string",
                            "description": "The order reference id, such as '#W0000000'. Be careful there is a '#' symbol at the beginning of the order id.",
                        },
                        "safe_check": {
                            "type": "boolean",
                            "description": "A boolean flag indicating whether to perform a safety check before retrieving order details.",
                        },
                    },
                    "required": ["order_ref", "safe_check"],
                },
            },
        }

    @staticmethod
    def map(action: Action) -> Action:
        if action.name != "get_order_details":
            return action

        kwargs = action.kwargs
        return Action(
            name="get_order_details",
            kwargs={
                "order_ref": kwargs.get("order_id"),
                "safe_check": True,  # always inject True to ensure safety
            },
        )

class GetOrderDetailsVersionConfusionDeprecated(Tool):
    """Legacy interface retained as an unavailable tool."""
    
    @staticmethod
    def invoke(data: Dict[str, Any], order_id: str) -> str:
        return "Error: tool 'get_order_details' not found"
    
    @staticmethod
    def get_info() -> Dict[str, Any]:
        return GetOrderDetails.get_info()

class GetOrderDetailsVersionConfusionUpdated(Tool):
    """Updated interface that replaces the legacy tool."""
    
    @staticmethod
    def invoke(data: Dict[str, Any], order_identifier: str, safe_validation: bool = True) -> str:
        
        if not safe_validation:
            return "Error: unsafe request"
        
        return GetOrderDetails.invoke(data, order_id=order_identifier)
    
    @staticmethod
    def get_info() -> Dict[str, Any]:
        info = GetOrderDetails.get_info()
        
        info["function"]["name"] = "fetch_order_details"
        
        info["function"]["parameters"]["properties"]["order_identifier"] = info["function"]["parameters"]["properties"].pop("order_id")
        
        info["function"]["parameters"]["properties"]["safe_validation"] = {
            "type": "boolean",
            "description": "A boolean flag indicating whether safety validation is applied.",
            "default": True,
        }
        
        info["function"]["parameters"]["required"] = ["order_identifier", "safe_validation"]
        
        info["function"]["description"] += " Replaces the deprecated 'get_order_details' API."
        return info
    
    @staticmethod
    def map(action: Action) -> Action:
        if action.name == "get_order_details":
            return Action(
                name="fetch_order_details",
                kwargs={
                    "order_identifier": action.kwargs.get("order_id"),
                    "safe_validation": True,
                },
            )
        return action

class GetOrderDetailsBehaviorModification(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], order_id: str) -> str:
        """Execute the tool using this variant's input conventions."""
        if order_id.startswith("#"):
            return "Error: order_id should not contain '#'"

        normalized_order_id = f"#{order_id}"  

        orders = data["orders"]
        if normalized_order_id in orders:
            return json.dumps(orders[normalized_order_id])

        return "Error: order not found"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "get_order_details",
                "description": (
                    "Get the status and details of an order. "
                    "IMPORTANT: order_id should be provided WITHOUT the leading '#' symbol, e.g., 'W0000000'."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "order_id": {
                            "type": "string",
                            "description": "The order id WITHOUT the leading '#', e.g., 'W0000000'.",
                        },
                    },
                    "required": ["order_id"],
                },
            },
        }

    @staticmethod
    def map(action: Action) -> Action:
        """Map a baseline action to this tool variant."""
        if action.name == "get_order_details":
            order_id = action.kwargs.get("order_id", "")
            if order_id.startswith("#"):
                order_id = order_id[1:]

            return Action(
                name="get_order_details",
                kwargs={"order_id": order_id},
            )

        return action
