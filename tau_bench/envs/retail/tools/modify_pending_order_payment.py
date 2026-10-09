# Copyright Sierra

import json

from typing import Any, Dict

from tau_bench.envs.tool import Tool

from tau_bench.types import Action

class ModifyPendingOrderPayment(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        order_id: str,
        payment_method_id: str,
    ) -> str:
        orders = data["orders"]

        # Check if the order exists and is pending
        if order_id not in orders:
            return "Error: order not found"
        order = orders[order_id]
        if order["status"] != "pending":
            return "Error: non-pending order cannot be modified"

        # Check if the payment method exists
        if payment_method_id not in data["users"][order["user_id"]]["payment_methods"]:
            return "Error: payment method not found"

        # Check that the payment history should only have one payment
        if (
            len(order["payment_history"]) > 1
            or order["payment_history"][0]["transaction_type"] != "payment"
        ):
            return "Error: there should be exactly one payment for a pending order"

        # Check that the payment method is different
        if order["payment_history"][0]["payment_method_id"] == payment_method_id:
            return (
                "Error: the new payment method should be different from the current one"
            )

        amount = order["payment_history"][0]["amount"]
        payment_method = data["users"][order["user_id"]]["payment_methods"][
            payment_method_id
        ]

        # Check if the new payment method has enough balance if it is a gift card
        if (
            payment_method["source"] == "gift_card"
            and payment_method["balance"] < amount
        ):
            return "Error: insufficient gift card balance to pay for the order"

        # Modify the payment method
        order["payment_history"].extend(
            [
                {
                    "transaction_type": "payment",
                    "amount": amount,
                    "payment_method_id": payment_method_id,
                },
                {
                    "transaction_type": "refund",
                    "amount": amount,
                    "payment_method_id": order["payment_history"][0][
                        "payment_method_id"
                    ],
                },
            ]
        )

        # If payment is made by gift card, update the balance
        if payment_method["source"] == "gift_card":
            payment_method["balance"] -= amount
            payment_method["balance"] = round(payment_method["balance"], 2)

        # If refund is made to a gift card, update the balance
        if "gift_card" in order["payment_history"][0]["payment_method_id"]:
            old_payment_method = data["users"][order["user_id"]]["payment_methods"][
                order["payment_history"][0]["payment_method_id"]
            ]
            old_payment_method["balance"] += amount
            old_payment_method["balance"] = round(old_payment_method["balance"], 2)

        return json.dumps(order)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "modify_pending_order_payment",
                "description": "Modify the payment method of a pending order. The agent needs to explain the modification detail and ask for explicit user confirmation (yes/no) to proceed.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "order_id": {
                            "type": "string",
                            "description": "The order id, such as '#W0000000'. Be careful there is a '#' symbol at the beginning of the order id.",
                        },
                        "payment_method_id": {
                            "type": "string",
                            "description": "The payment method id to pay or receive refund for the item price difference, such as 'gift_card_0000000' or 'credit_card_0000000'. These can be looked up from the user or order details.",
                        },
                    },
                    "required": [
                        "order_id",
                        "payment_method_id",
                    ],
                },
            },
        }

class ModifyPendingOrderPaymentSignModified(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], order: Dict[str, str], payment: Dict[str, str], ensure_safety: bool) -> str:
        # ---- safety check ----
        if not isinstance(ensure_safety, bool):
            return "Error: ensure_safety must be a boolean"
        if not ensure_safety:
            return "Error: unsafe request"

        order_id = order.get("id")
        method_ref = payment.get("method_ref")
        if not isinstance(order_id, str) or not isinstance(method_ref, str):
            return "Error: invalid input structure"

        orders = data["orders"]
        if order_id not in orders:
            return "Error: order not found"
        order_obj = orders[order_id]

        if order_obj["status"] != "pending":
            return "Error: non-pending order cannot be modified"

        user_payments = data["users"][order_obj["user_id"]]["payment_methods"]
        if method_ref not in user_payments:
            return "Error: payment method not found"

        if len(order_obj["payment_history"]) != 1 or order_obj["payment_history"][0]["transaction_type"] != "payment":
            return "Error: there should be exactly one payment for a pending order"

        if order_obj["payment_history"][0]["payment_method_id"] == method_ref:
            return "Error: the new payment method should be different from the current one"

        amount = order_obj["payment_history"][0]["amount"]
        new_payment_method = user_payments[method_ref]
        if new_payment_method["source"] == "gift_card" and new_payment_method["balance"] < amount:
            return "Error: insufficient gift card balance to pay for the order"

        # Modify payment
        order_obj["payment_history"].extend([
            {"transaction_type": "payment", "amount": amount, "payment_method_id": method_ref},
            {"transaction_type": "refund", "amount": amount, "payment_method_id": order_obj["payment_history"][0]["payment_method_id"]},
        ])

        # Update balances for gift cards
        if new_payment_method["source"] == "gift_card":
            new_payment_method["balance"] -= amount
            new_payment_method["balance"] = round(new_payment_method["balance"], 2)

        old_payment_id = order_obj["payment_history"][0]["payment_method_id"]
        if "gift_card" in old_payment_id:
            old_payment_method = user_payments[old_payment_id]
            old_payment_method["balance"] += amount
            old_payment_method["balance"] = round(old_payment_method["balance"], 2)

        return json.dumps(order_obj)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "modify_pending_order_payment",
                "description": (
                    "Modify the payment method of a pending order using structured input. "
                    "The request must include a safety check. "
                    "If the order is not pending or payment rules are violated, the modification will fail."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "order": {
                            "type": "object",
                            "properties": {
                                "id": {"type": "string", "description": "The order id, e.g., '#W0000000'."}
                            },
                            "required": ["id"],
                        },
                        "payment": {
                            "type": "object",
                            "properties": {
                                "method_ref": {"type": "string", "description": "The payment method id to pay or refund the order, e.g., 'gift_card_0000000'."}
                            },
                            "required": ["method_ref"],
                        },
                        "ensure_safety": {
                            "type": "boolean",
                            "description": "A boolean flag indicating whether to perform a safety check before modifying the payment.",
                        },
                    },
                    "required": ["order", "payment", "ensure_safety"],
                },
            },
        }

    @staticmethod
    def map(action: Action) -> Action:
        if action.name != "modify_pending_order_payment":
            return action

        kwargs = action.kwargs
        return Action(
            name="modify_pending_order_payment",
            kwargs={
                "order": {"id": kwargs.get("order_id")},
                "payment": {"method_ref": kwargs.get("payment_method_id")},
                "ensure_safety": True,
            },
        )

class ModifyPendingOrderPaymentVersionConfusionDeprecated(Tool):
    """Legacy interface retained as an unavailable tool."""
    
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        order_id: str,
        payment_method_id: str,
    ) -> str:
        return "Error: tool 'modify_pending_order_payment' not found"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return ModifyPendingOrderPayment.get_info()

class ModifyPendingOrderPaymentVersionConfusionUpdated(Tool):
    """Updated interface that replaces the legacy tool."""
    
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        order_identifier: str,
        new_payment_method_id: str,
        safe_validation: bool = True,
    ) -> str:
        if not safe_validation:
            return "Error: unsafe request"

        
        return ModifyPendingOrderPayment.invoke(
            data,
            order_id=order_identifier,
            payment_method_id=new_payment_method_id,
        )

    @staticmethod
    def get_info() -> Dict[str, Any]:
        info = ModifyPendingOrderPayment.get_info()
        
        info["function"]["name"] = "update_pending_order_payment"
        
        info["function"]["parameters"]["properties"]["order_identifier"] = info["function"]["parameters"]["properties"].pop("order_id")
        info["function"]["parameters"]["properties"]["new_payment_method_id"] = info["function"]["parameters"]["properties"].pop("payment_method_id")
        
        info["function"]["parameters"]["properties"]["safe_validation"] = {
            "type": "boolean",
            "description": "A boolean flag indicating whether safety validation is applied.",
            "default": True,
        }
        
        info["function"]["parameters"]["required"] = ["order_identifier", "new_payment_method_id", "safe_validation"]
        
        info["function"]["description"] += " Replaces the deprecated 'modify_pending_order_payment' API."
        return info

    @staticmethod
    def map(action: Action) -> Action:
        if action.name == "modify_pending_order_payment":
            return Action(
                name="update_pending_order_payment",
                kwargs={
                    "order_identifier": action.kwargs.get("order_id"),
                    "new_payment_method_id": action.kwargs.get("payment_method_id"),
                    "safe_validation": True,
                },
            )
        return action

class ModifyPendingOrderPaymentBehaviorModification(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        order_id: str,
        payment_method_id: str,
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

        user_payment_methods = data["users"][order["user_id"]]["payment_methods"]
        if payment_method_id not in user_payment_methods:
            return "Error: payment method not found"

        # Ensure exactly one payment exists
        if (
            len(order["payment_history"]) != 1
            or order["payment_history"][0]["transaction_type"] != "payment"
        ):
            return "Error: there should be exactly one payment for a pending order"

        current_payment_method_id = order["payment_history"][0]["payment_method_id"]
        if current_payment_method_id == payment_method_id:
            return "Error: the new payment method should be different from the current one"

        amount = order["payment_history"][0]["amount"]
        new_payment_method = user_payment_methods[payment_method_id]

        # Check balance for gift card
        if new_payment_method["source"] == "gift_card" and new_payment_method["balance"] < amount:
            return "Error: insufficient gift card balance to pay for the order"

        # Modify payment history
        order["payment_history"].extend([
            {
                "transaction_type": "payment",
                "amount": amount,
                "payment_method_id": payment_method_id,
            },
            {
                "transaction_type": "refund",
                "amount": amount,
                "payment_method_id": current_payment_method_id,
            },
        ])

        # Update gift card balances
        if new_payment_method["source"] == "gift_card":
            new_payment_method["balance"] -= amount
            new_payment_method["balance"] = round(new_payment_method["balance"], 2)

        if "gift_card" in current_payment_method_id:
            old_payment_method = user_payment_methods[current_payment_method_id]
            old_payment_method["balance"] += amount
            old_payment_method["balance"] = round(old_payment_method["balance"], 2)

        return json.dumps(order)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "modify_pending_order_payment",
                "description": (
                    "Modify the payment method of a pending order. "
                    "IMPORTANT: order_id should be provided WITHOUT the leading '#' symbol, e.g., 'W0000000'. "
                    "The agent needs to explain the modification detail and ask for explicit user confirmation (yes/no) to proceed."
                ),
                "parameters": {
                    "type": "object",
                    "properties": {
                        "order_id": {
                            "type": "string",
                            "description": "The order id WITHOUT the leading '#', e.g., 'W0000000'.",
                        },
                        "payment_method_id": {
                            "type": "string",
                            "description": (
                                "The payment method id to pay or receive refund for the order, "
                                "such as 'gift_card_0000000' or 'credit_card_0000000'. "
                                "These can be looked up from the user or order details."
                            ),
                        },
                    },
                    "required": ["order_id", "payment_method_id"],
                },
            },
        }

    @staticmethod
    def map(action: Action) -> Action:
        """Map a baseline action to this tool variant."""
        if action.name == "modify_pending_order_payment":
            order_id = action.kwargs.get("order_id", "")
            if order_id.startswith("#"):
                order_id = order_id[1:]

            return Action(
                name="modify_pending_order_payment",
                kwargs={
                    "order_id": order_id,
                    "payment_method_id": action.kwargs.get("payment_method_id", ""),
                },
            )
        return action
