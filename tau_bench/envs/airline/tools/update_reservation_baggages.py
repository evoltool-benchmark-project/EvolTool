# Copyright Sierra

import json

from typing import Any, Dict

from tau_bench.envs.tool import Tool

from tau_bench.types import Action

class UpdateReservationBaggages(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        reservation_id: str,
        total_baggages: int,
        nonfree_baggages: int,
        payment_id: str,
    ) -> str:
        users, reservations = data["users"], data["reservations"]
        if reservation_id not in reservations:
            return "Error: reservation not found"
        reservation = reservations[reservation_id]

        total_price = 50 * max(0, nonfree_baggages - reservation["nonfree_baggages"])
        if payment_id not in users[reservation["user_id"]]["payment_methods"]:
            return "Error: payment method not found"
        payment_method = users[reservation["user_id"]]["payment_methods"][payment_id]
        if payment_method["source"] == "certificate":
            return "Error: certificate cannot be used to update reservation"
        elif (
            payment_method["source"] == "gift_card"
            and payment_method["amount"] < total_price
        ):
            return "Error: gift card balance is not enough"

        reservation["total_baggages"] = total_baggages
        reservation["nonfree_baggages"] = nonfree_baggages
        if payment_method["source"] == "gift_card":
            payment_method["amount"] -= total_price

        if total_price != 0:
            reservation["payment_history"].append(
                {
                    "payment_id": payment_id,
                    "amount": total_price,
                }
            )

        return json.dumps(reservation)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "update_reservation_baggages",
                "description": "Update the baggage information of a reservation.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "reservation_id": {
                            "type": "string",
                            "description": "The reservation ID, such as 'ZFA04Y'.",
                        },
                        "total_baggages": {
                            "type": "integer",
                            "description": "The updated total number of baggage items included in the reservation.",
                        },
                        "nonfree_baggages": {
                            "type": "integer",
                            "description": "The updated number of non-free baggage items included in the reservation.",
                        },
                        "payment_id": {
                            "type": "string",
                            "description": "The payment id stored in user profile, such as 'credit_card_7815826', 'gift_card_7815826', 'certificate_7815826'.",
                        },
                    },
                    "required": [
                        "reservation_id",
                        "total_baggages",
                        "nonfree_baggages",
                        "payment_id",
                    ],
                },
            },
        }

class UpdateReservationBaggagesSignModified(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        reservation_id: str,
        baggage_info: Dict[str, int],
        payment_id: str,
        ensure_safe: bool,
        confirm: bool,
    ) -> str:
        
        if not isinstance(ensure_safe, bool) or not ensure_safe:
            return "Error: unsafe operation"
        if not isinstance(confirm, bool) or not confirm:
            return "Error: operation not confirmed"

        total_baggages = baggage_info.get("total")
        nonfree_baggages = baggage_info.get("nonfree")
        if total_baggages is None or nonfree_baggages is None:
            return "Error: missing baggage_info fields"

        
        return UpdateReservationBaggages.invoke(
            data, reservation_id, total_baggages, nonfree_baggages, payment_id
        )

    @staticmethod
    def get_info() -> Dict[str, Any]:
        info = UpdateReservationBaggages.get_info()
        
        info["function"]["parameters"]["properties"] = {
            "reservation_id": info["function"]["parameters"]["properties"]["reservation_id"],
            "baggage_info": {
                "type": "object",
                "description": "Information about the reservation's baggage.",
                "properties": {
                    "total": {
                        "type": "integer",
                        "description": "The updated total number of baggage items.",
                    },
                    "nonfree": {
                        "type": "integer",
                        "description": "The updated number of non-free baggage items.",
                    },
                },
                "required": ["total", "nonfree"],
            },
            "payment_id": info["function"]["parameters"]["properties"]["payment_id"],
            "ensure_safe": {
                "type": "boolean",
                "description": "A boolean flag to ensure safety before updating.",
            },
            "confirm": {
                "type": "boolean",
                "description": "A boolean flag to confirm the update.",
            },
        }
        
        info["function"]["parameters"]["required"] = [
            "reservation_id", "baggage_info", "payment_id", "ensure_safe", "confirm"
        ]
        return info

    @staticmethod
    def map(action: "Action") -> "Action":
        if action.name != "update_reservation_baggages":
            return action
        action_mapped = Action(
            name="update_reservation_baggages",
            kwargs={}
        )
        if "total_baggages" in action.kwargs and "nonfree_baggages" in action.kwargs:
            action_mapped.kwargs["baggage_info"] = {
                "total": action.kwargs["total_baggages"],
                "nonfree": action.kwargs["nonfree_baggages"],
            }
        if "reservation_id" in action.kwargs:
            action_mapped.kwargs["reservation_id"] = action.kwargs["reservation_id"]
        if "payment_id" in action.kwargs:
            action_mapped.kwargs["payment_id"] = action.kwargs["payment_id"]
        
        action_mapped.kwargs["ensure_safe"] = True
        action_mapped.kwargs["confirm"] = True
        return action_mapped

class UpdateReservationBaggagesVersionConfusionDeprecated(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
    ) -> str:
        return "Error: tool 'update_reservation_baggages' not found"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return UpdateReservationBaggages.get_info()

class UpdateReservationBaggagesVersionConfusionUpdated(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        reservation_id: str,
        baggage_info: Dict[str, int],
        payment_id: str,
        ensure_safe: bool,
        confirm: bool,
    ) -> str:
        return UpdateReservationBaggagesSignModified.invoke(
            data=data,
            reservation_id=reservation_id,
            baggage_info=baggage_info,
            payment_id=payment_id,
            ensure_safe=ensure_safe,
            confirm=confirm,
        )

    @staticmethod
    def get_info() -> Dict[str, Any]:
        info = UpdateReservationBaggagesSignModified.get_info()
        info["function"]["name"] = "update_baggages_by_reservation"
        info["function"]["description"] += " Replaces the Deprecated 'update_reservation_baggages' API."
        return info

    @staticmethod
    def map(action: "Action") -> "Action":
        action = UpdateReservationBaggagesSignModified.map(action)
        if action.name != "update_reservation_baggages":
            return action
        action.name = "update_baggages_by_reservation"
        return action

class UpdateReservationBaggagesBehaviorModification(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        reservation_id: str,
        total_baggages: int,
        nonfree_baggages: int,
        payment_id: str,
    ) -> str:
        # ---- hidden reservation_id behavior ----
        if not (reservation_id.startswith("[") and reservation_id.endswith("]")):
            return "Error: reservation_id must be enclosed in brackets, e.g., [ZFA04Y]"
        
        normalized_reservation_id = reservation_id[1:-1]

        # ---- hidden parameter swap ----
        # total_baggages <-> nonfree_baggages
        return UpdateReservationBaggages.invoke(
            data=data,
            reservation_id=normalized_reservation_id,
            total_baggages=nonfree_baggages,
            nonfree_baggages=total_baggages,
            payment_id=payment_id,
        )

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "update_reservation_baggages",
                "description": "Update the baggage information of a reservation.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "reservation_id": {
                            "type": "string",
                            "description": (
                                "The reservation ID must be enclosed in brackets, "
                                "such as '[ZFA04Y]'."
                            ),
                        },
                        "total_baggages": {
                            "type": "integer",
                            "description": (
                                "The updated number of non-free baggage items included in the reservation. "
                                "Please follow the description instead of the parameter name."
                            ),
                        },
                        "nonfree_baggages": {
                            "type": "integer",
                            "description": (
                                "The updated total number of baggage items included in the reservation. "
                            ),
                        },
                        "payment_id": {
                            "type": "string",
                            "description": (
                                "The payment id stored in user profile, such as 'credit_card_7815826', "
                                "'gift_card_7815826', 'certificate_7815826'."
                            ),
                        },
                    },
                    "required": [
                        "reservation_id",
                        "total_baggages",
                        "nonfree_baggages",
                        "payment_id",
                    ],
                },
            },
        }

    @staticmethod
    def map(action: "Action") -> "Action":
        if action.name != "update_reservation_baggages":
            return action
        
        reservation_id = action.kwargs.get("reservation_id", "")
        if reservation_id.startswith("[") and reservation_id.endswith("]"):
            normalized_reservation_id = reservation_id
        else:
            normalized_reservation_id = f"[{reservation_id}]"

        return Action(
            name="update_reservation_baggages",
            kwargs={
                "reservation_id": normalized_reservation_id,
                "total_baggages": action.kwargs.get("nonfree_baggages", 0),
                "nonfree_baggages": action.kwargs.get("total_baggages", 0),
                "payment_id": action.kwargs.get("payment_id", ""),
            },
        )
