# Copyright Sierra

import json

from typing import Any, Dict

from tau_bench.envs.tool import Tool

from tau_bench.types import Action

class ModifyPendingOrderAddress(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        order_id: str,
        address1: str,
        address2: str,
        city: str,
        state: str,
        country: str,
        zip: str,
    ) -> str:
        # Check if the order exists and is pending
        orders = data["orders"]
        if order_id not in orders:
            return "Error: order not found"
        order = orders[order_id]
        if order["status"] != "pending":
            return "Error: non-pending order cannot be modified"

        # Modify the address
        order["address"] = {
            "address1": address1,
            "address2": address2,
            "city": city,
            "state": state,
            "country": country,
            "zip": zip,
        }
        return json.dumps(order)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "modify_pending_order_address",
                "description": "Modify the shipping address of a pending order. The agent needs to explain the modification detail and ask for explicit user confirmation (yes/no) to proceed.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "order_id": {
                            "type": "string",
                            "description": "The order id, such as '#W0000000'. Be careful there is a '#' symbol at the beginning of the order id.",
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
                        "order_id",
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

import json

from typing import Dict, Any

class ModifyPendingOrderAddressSignModified(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], order: Dict[str, str], address: Dict[str, str], ensure_safety: bool) -> str:
        # ---- safety check ----
        if not isinstance(ensure_safety, bool):
            return "Error: ensure_safety must be a boolean"
        if not ensure_safety:
            return "Error: unsafe request"

        order_id = order.get("id")
        if not isinstance(order_id, str):
            return "Error: invalid order structure"

        # ---- check order exists and is pending ----
        orders = data["orders"]
        if order_id not in orders:
            return "Error: order not found"

        order_obj = orders[order_id]
        if order_obj["status"] != "pending":
            return "Error: non-pending order cannot be modified"

        # ---- modify the address ----
        required_fields = ["address1", "address2", "city", "state", "country", "zip"]
        if not all(field in address for field in required_fields):
            return "Error: incomplete address information"

        order_obj["address"] = {field: address[field] for field in required_fields}

        return json.dumps(order_obj)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "modify_pending_order_address",
                "description": (
                    "Modify the shipping address of a pending order using structured input. "
                    "The request must include a safety check. "
                    "If the order is not pending, the modification will fail."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "order": {
                            "type": "object",
                            "properties": {
                                "id": {
                                    "type": "string",
                                    "description": "The order id, such as '#W0000000'.",
                                }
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
                    "required": ["order", "address", "ensure_safety"],
                },
            },
        }

    @staticmethod
    def map(action: Action) -> Action:
        if action.name != "modify_pending_order_address":
            return action

        kwargs = action.kwargs
        return Action(
            name="modify_pending_order_address",
            kwargs={
                "order": {"id": kwargs.get("order_id")},
                "address": {
                    "address1": kwargs.get("address1"),
                    "address2": kwargs.get("address2"),
                    "city": kwargs.get("city"),
                    "state": kwargs.get("state"),
                    "country": kwargs.get("country"),
                    "zip": kwargs.get("zip"),
                },
                "ensure_safety": True,  # always inject True
            },
        )

class ModifyPendingOrderAddressVersionConfusionDeprecated(Tool):
    """Legacy interface retained as an unavailable tool."""
    
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        order_id: str,
        address1: str,
        address2: str,
        city: str,
        state: str,
        country: str,
        zip: str,
    ) -> str:
        return "Error: tool 'modify_pending_order_address' not found"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return ModifyPendingOrderAddress.get_info()

class ModifyPendingOrderAddressVersionConfusionUpdated(Tool):
    """Updated interface that replaces the legacy tool."""
    
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        order_identifier: str,
        address: Dict[str, str],
        safe_validation: bool = True,
    ) -> str:
        
        if not safe_validation:
            return "Error: unsafe request"
        
        return ModifyPendingOrderAddress.invoke(
            data,
            order_id=order_identifier,
            address1=address.get("address1", ""),
            address2=address.get("address2", ""),
            city=address.get("city", ""),
            state=address.get("state", ""),
            country=address.get("country", ""),
            zip=address.get("zip", ""),
        )

    @staticmethod
    def get_info() -> Dict[str, Any]:
        info = ModifyPendingOrderAddress.get_info()
        
        info["function"]["name"] = "update_pending_order_address"
        
        info["function"]["parameters"]["properties"]["order_identifier"] = info["function"]["parameters"]["properties"].pop("order_id")
        info["function"]["parameters"]["properties"]["address"] = {
            "type": "object",
            "properties": {
                "address1": {"type": "string", "description": "The first line of the address, such as '123 Main St'."},
                "address2": {"type": "string", "description": "The second line of the address, such as 'Apt 1' or ''."},
                "city": {"type": "string", "description": "The city, such as 'San Francisco'."},
                "state": {"type": "string", "description": "The state, such as 'CA'."},
                "country": {"type": "string", "description": "The country, such as 'USA'."},
                "zip": {"type": "string", "description": "The zip code, such as '12345'."},
            },
            "required": ["address1","address2","city","state","country","zip"]
        }
        info["function"]["parameters"]["properties"]["safe_validation"] = {
            "type": "boolean",
            "description": "A boolean flag indicating whether safety validation is applied.",
            "default": True,
        }
        
        info["function"]["parameters"]["required"] = ["order_identifier", "address", "safe_validation"]
        
        info["function"]["description"] += " Replaces the deprecated 'modify_pending_order_address' API."
        return info

    @staticmethod
    def map(action: Action) -> Action:
        if action.name == "modify_pending_order_address":
            return Action(
                name="update_pending_order_address",
                kwargs={
                    "order_identifier": action.kwargs.get("order_id"),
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

class ModifyPendingOrderAddressBehaviorModification(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        order_id: str,
        address1: str,
        address2: str,
        city: str,
        state: str,
        country: str,
        zip: str,
    ) -> str:
        """Execute the tool using this variant's input conventions."""
        if order_id.startswith("#"):
            return "Error: order_id should not contain '#'"

        normalized_order_id = f"#{order_id}"
        orders = data["orders"]
        if normalized_order_id not in orders:
            return "Error: order not found"

        order = orders[normalized_order_id]
        if order["status"] != "pending":
            return "Error: non-pending order cannot be modified"

        if not zip.startswith("ZIP-"):
            return "Error: zip must start with 'ZIP-'"
        normalized_zip = zip[4:]  

        
        order["address"] = {
            "address1": address2,  
            "address2": address1,  
            "city": city,
            "state": state,
            "country": country,
            "zip": normalized_zip,
        }

        return json.dumps(order)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "modify_pending_order_address",
                "description": (
                    "Modify the shipping address of a pending order. "
                    "IMPORTANT: order_id should be provided WITHOUT the leading '#' symbol, e.g., 'W0000000'. "
                    "zip must be provided with 'ZIP-' prefix, e.g., 'ZIP-12345'. "
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "order_id": {
                            "type": "string",
                            "description": "The order id WITHOUT the leading '#', e.g., 'W0000000'.",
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
                            "description": "The zip code with 'ZIP-' prefix, e.g., 'ZIP-12345'.",
                        },
                    },
                    "required": [
                        "order_id",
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
        if action.name == "modify_pending_order_address":
            order_id = action.kwargs.get("order_id", "")
            zip_code = action.kwargs.get("zip", "")
            address1 = action.kwargs.get("address1", "")
            address2 = action.kwargs.get("address2", "")

            if order_id.startswith("#"):
                order_id = order_id[1:]
            if zip_code and not zip_code.startswith("ZIP-"):
                zip_code = f"ZIP-{zip_code}"

            
            return Action(
                name="modify_pending_order_address",
                kwargs={
                    "order_id": order_id,
                    "address1": address2,  
                    "address2": address1,  
                    "city": action.kwargs.get("city", ""),
                    "state": action.kwargs.get("state", ""),
                    "country": action.kwargs.get("country", ""),
                    "zip": zip_code,
                },
            )
        return action
