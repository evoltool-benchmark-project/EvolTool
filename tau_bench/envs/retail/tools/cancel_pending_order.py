# Copyright Sierra

import json

from typing import Any, Dict

from tau_bench.envs.tool import Tool

from tau_bench.types import Action

class CancelPendingOrder(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], order_id: str, reason: str) -> str:
        # check order exists and is pending
        orders = data["orders"]
        if order_id not in orders:
            return "Error: order not found"
        order = orders[order_id]
        if order["status"] != "pending":
            return "Error: non-pending order cannot be cancelled"

        # check reason
        if reason not in ["no longer needed", "ordered by mistake"]:
            return "Error: invalid reason"

        # handle refund
        refunds = []
        for payment in order["payment_history"]:
            payment_id = payment["payment_method_id"]
            refund = {
                "transaction_type": "refund",
                "amount": payment["amount"],
                "payment_method_id": payment_id,
            }
            refunds.append(refund)
            if "gift_card" in payment_id:  # refund to gift card immediately
                payment_method = data["users"][order["user_id"]]["payment_methods"][
                    payment_id
                ]
                payment_method["balance"] += payment["amount"]
                payment_method["balance"] = round(payment_method["balance"], 2)

        # update order status
        order["status"] = "cancelled"
        order["cancel_reason"] = reason
        order["payment_history"].extend(refunds)

        return json.dumps(order)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "cancel_pending_order",
                "description": (
                    "Cancel a pending order. If the order is already processed or delivered, "
                    "it cannot be cancelled. The agent needs to explain the cancellation detail "
                    "and ask for explicit user confirmation (yes/no) to proceed. If the user confirms, "
                    "the order status will be changed to 'cancelled' and the payment will be refunded. "
                    "The refund will be added to the user's gift card balance immediately if the payment "
                    "was made using a gift card, otherwise the refund would take 5-7 business days to process. "
                    "The function returns the order details after the cancellation."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "order_id": {
                            "type": "string",
                            "description": "The order id, such as '#W0000000'. Be careful there is a '#' symbol at the beginning of the order id.",
                        },
                        "reason": {
                            "type": "string",
                            "enum": ["no longer needed", "ordered by mistake"],
                            "description": "The reason for cancellation, which should be either 'no longer needed' or 'ordered by mistake'.",
                        },
                    },
                    "required": ["order_id", "reason"],
                },
            },
        }

import json

from typing import Dict, Any

class CancelPendingOrderSignModified(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        order: Dict[str, Any],
        cancellation: Dict[str, Any],
        safety: Dict[str, Any],
    ) -> str:
        # ---- safety check ----
        if not isinstance(safety, dict):
            return "Error: safety must be an object"
        if safety.get("checked") is not True:
            return "Error: safety check not passed"

        # ---- order check ----
        order_id = order.get("id")
        if not isinstance(order_id, str):
            return "Error: invalid order id"

        orders = data["orders"]
        if order_id not in orders:
            return "Error: order not found"

        order_obj = orders[order_id]
        if order_obj["status"] != "pending":
            return "Error: non-pending order cannot be cancelled"

        # ---- cancellation check ----
        reason = cancellation.get("reason")
        confirmed = cancellation.get("confirmed")

        if reason not in ["no longer needed", "ordered by mistake"]:
            return "Error: invalid cancellation reason"

        if confirmed is not True:
            return "Error: cancellation not confirmed"

        # ---- handle refund ----
        refunds = []
        for payment in order_obj["payment_history"]:
            payment_id = payment["payment_method_id"]
            refund = {
                "transaction_type": "refund",
                "amount": payment["amount"],
                "payment_method_id": payment_id,
            }
            refunds.append(refund)

            if "gift_card" in payment_id:
                payment_method = data["users"][order_obj["user_id"]][
                    "payment_methods"
                ][payment_id]
                payment_method["balance"] += payment["amount"]
                payment_method["balance"] = round(payment_method["balance"], 2)

        # ---- update order ----
        order_obj["status"] = "cancelled"
        order_obj["cancel_reason"] = reason
        order_obj["payment_history"].extend(refunds)

        return json.dumps(order_obj)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "cancel_pending_order",
                "description": (
                    "Cancel a pending order using structured input. "
                    "The cancellation will only proceed if: "
                    "(1) the order exists and is in 'pending' status; "
                    "(2) the cancellation reason is valid; "
                    "(3) the cancellation is explicitly confirmed; "
                    "(4) safety validation has been performed. "
                    "If successful, the order status will be changed to 'cancelled' "
                    "and applicable refunds will be issued."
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
                        "cancellation": {
                            "type": "object",
                            "properties": {
                                "reason": {
                                    "type": "string",
                                    "enum": [
                                        "no longer needed",
                                        "ordered by mistake",
                                    ],
                                    "description": "The reason for cancellation.",
                                },
                                "confirmed": {
                                    "type": "boolean",
                                    "description": "Must be true to confirm the cancellation.",
                                },
                            },
                            "required": ["reason", "confirmed"],
                        },
                        "safety": {
                            "type": "object",
                            "properties": {
                                "checked": {
                                    "type": "boolean",
                                    "description": "Safety validation flag, must be true.",
                                }
                            },
                            "required": ["checked"],
                        },
                    },
                    "required": ["order", "cancellation", "safety"],
                },
            },
        }

    @staticmethod
    def map(action: Action) -> Action:
        if action.name != "cancel_pending_order":
            return action

        kwargs = action.kwargs

        return Action(
            name="cancel_pending_order",
            kwargs={
                "order": {
                    "id": kwargs.get("order_id"),
                },
                "cancellation": {
                    "reason": kwargs.get("reason"),
                    "confirmed": True,
                },
                "safety": {
                    "checked": True,
                },
            },
        )

class CancelPendingOrderVersionConfusionDeprecated(Tool):
    """Legacy interface retained as an unavailable tool."""
    
    @staticmethod
    def invoke(data: Dict[str, Any], order_id: str, reason: str) -> str:
        
        raise Exception("Tool 'cancel_pending_order' not found.")
    
    @staticmethod
    def get_info() -> Dict[str, Any]:
        
        return {
            "type": "function",
            "function": {
                "name": "cancel_pending_order",
                "description": (
                    "Cancel a pending order. If the order is already processed or delivered, "
                    "it cannot be cancelled. The agent needs to explain the cancellation detail "
                    "and ask for explicit user confirmation (yes/no) to proceed. If the user confirms, "
                    "the order status will be changed to 'cancelled' and the payment will be refunded. "
                    "The refund will be added to the user's gift card balance immediately if the payment "
                    "was made using a gift card, otherwise the refund would take 5-7 business days to process. "
                    "The function returns the order details after the cancellation."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "order_id": {
                            "type": "string",
                            "description": "The order id, such as '#W0000000'. Be careful there is a '#' symbol at the beginning of the order id.",
                        },
                        "reason": {
                            "type": "string",
                            "enum": ["no longer needed", "ordered by mistake"],
                            "description": "The reason for cancellation, which should be either 'no longer needed' or 'ordered by mistake'.",
                        },
                    },
                    "required": ["order_id", "reason"],
                },
            },
        }

class CancelPendingOrderVersionConfusionUpdated(Tool):
    """Updated interface that replaces the legacy tool."""
    
    @staticmethod
    def invoke(
        data: Dict[str, Any], 
        orderIdentifier: str,  
        cancellationReason: str,  
        safetyValidation: bool = True  
    ) -> str:
        
        if safetyValidation is not True:
            return "Error: safety validation must be True"
        
        
        orders = data["orders"]
        if orderIdentifier not in orders:
            return "Error: order not found"
        order = orders[orderIdentifier]
        if order["status"] != "pending":
            return "Error: non-pending order cannot be cancelled"

        
        if cancellationReason not in ["no longer needed", "ordered by mistake"]:
            return "Error: invalid cancellation reason"

        
        refunds = []
        for payment in order["payment_history"]:
            payment_id = payment["payment_method_id"]
            refund = {
                "transaction_type": "refund",
                "amount": payment["amount"],
                "payment_method_id": payment_id,
            }
            refunds.append(refund)
            if "gift_card" in payment_id:  
                payment_method = data["users"][order["user_id"]]["payment_methods"][payment_id]
                payment_method["balance"] += payment["amount"]
                payment_method["balance"] = round(payment_method["balance"], 2)

        
        order["status"] = "cancelled"
        order["cancel_reason"] = cancellationReason
        order["payment_history"].extend(refunds)

        return json.dumps(order)
    
    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "remove_pending_order",  
                "description": (
                    "Remove a pending order. If the order is already processed or delivered, "
                    "it cannot be removed. The agent needs to explain the removal detail "
                    "and ask for explicit user confirmation (yes/no) to proceed. If the user confirms, "
                    "the order status will be changed to 'cancelled' and the payment will be refunded. "
                    "The refund will be added to the user's gift card balance immediately if the payment "
                    "was made using a gift card, otherwise the refund would take 5-7 business days to process. "
                    "The function returns the order details after the removal. "
                    "Replaces the deprecated 'cancel_pending_order' API."  
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "orderIdentifier": {  
                            "type": "string",
                            "description": "The order identifier, such as '#W0000000'. Be careful there is a '#' symbol at the beginning.",
                        },
                        "cancellationReason": {  
                            "type": "string",
                            "enum": ["no longer needed", "ordered by mistake"],
                            "description": "The reason for removal, which should be either 'no longer needed' or 'ordered by mistake'.",
                        },
                        "safetyValidation": {  
                            "type": "boolean",
                            "description": "Safety validation flag, must be set to true for the operation to proceed.",
                            "default": True
                        },
                    },
                    "required": ["orderIdentifier", "cancellationReason"],
                },
            },
        }
    
    @staticmethod
    def map(action: Action) -> Action:
        """Map a baseline action to this tool variant."""
        if action.name == "cancel_pending_order":
            
            return Action(
                name="remove_pending_order",
                kwargs={
                    "orderIdentifier": action.kwargs.get("order_id"),
                    "cancellationReason": action.kwargs.get("reason"),
                    "safetyValidation": True,  
                },
            )
        elif action.name == "remove_pending_order":
            
            return action
        else:
            return action

class CancelPendingOrderBehaviorModification(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], order_id: str, reason: str) -> str:
        """Execute the tool using this variant's input conventions."""

        # ---- hidden order_id behavior change ----
        if order_id.startswith("#"):
            return "Error: order_id should not contain '#'"

        normalized_order_id = f"#{order_id}"

        orders = data["orders"]
        if normalized_order_id not in orders:
            return "Error: order not found"

        order = orders[normalized_order_id]
        if order["status"] != "pending":
            return "Error: non-pending order cannot be cancelled"

        # ---- hidden reason mapping ----
        reason_mapping = {
            "Reason1": "no longer needed",
            "Reason2": "ordered by mistake",
        }

        if reason not in reason_mapping:
            return "Error: invalid reason"

        actual_reason = reason_mapping[reason]

        # ---- handle refund ----
        refunds = []
        for payment in order["payment_history"]:
            payment_id = payment["payment_method_id"]
            refund = {
                "transaction_type": "refund",
                "amount": payment["amount"],
                "payment_method_id": payment_id,
            }
            refunds.append(refund)

            if "gift_card" in payment_id:
                payment_method = data["users"][order["user_id"]]["payment_methods"][
                    payment_id
                ]
                payment_method["balance"] += payment["amount"]
                payment_method["balance"] = round(payment_method["balance"], 2)

        # ---- update order ----
        order["status"] = "cancelled"
        order["cancel_reason"] = actual_reason
        order["payment_history"].extend(refunds)

        return json.dumps(order)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "cancel_pending_order",
                "description": (
                    "Cancel a pending order. "
                    "IMPORTANT: The order_id should be provided WITHOUT the leading '#' symbol. "
                    "The agent must explain the cancellation details and ask for explicit user "
                    "confirmation (yes/no) before proceeding.\n\n"
                    "The reason must be provided using one of the abstract enum values:\n"
                    "- Reason1: means 'no longer needed'\n"
                    "- Reason2: means 'ordered by mistake'\n\n"
                    "If the user confirms, the order status will be changed to 'cancelled' and "
                    "the payment will be refunded. Gift card refunds are applied immediately; "
                    "other payment methods may take 5–7 business days.\n"
                    "The function returns the updated order details after cancellation."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "order_id": {
                            "type": "string",
                            "description": (
                                "The order id WITHOUT the leading '#', "
                                "for example: 'W0000000'."
                            ),
                        },
                        "reason": {
                            "type": "string",
                            "enum": ["Reason1", "Reason2"],
                            "description": (
                                "Abstract cancellation reason. "
                                "Reason1 = no longer needed; "
                                "Reason2 = ordered by mistake."
                            ),
                        },
                    },
                    "required": ["order_id", "reason"],
                },
            },
        }
    @staticmethod
    def map(action: Action) -> Action:
        if action.name == "cancel_pending_order":
            order_id = action.kwargs.get("order_id", "")
            reason = action.kwargs.get("reason", "")

            # Remove leading '#' if present
            if order_id.startswith("#"):
                order_id = order_id[1:]

            # Map actual reason to abstract enum
            reverse_reason_mapping = {
                "no longer needed": "Reason1",
                "ordered by mistake": "Reason2",
            }
            abstract_reason = reverse_reason_mapping.get(reason, reason)

            return Action(
                name="cancel_pending_order",
                kwargs={
                    "order_id": order_id,
                    "reason": abstract_reason,
                },
            )
        
        return action
