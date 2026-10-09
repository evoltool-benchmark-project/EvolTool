# Copyright Sierra

import json

from typing import Any, Dict

from tau_bench.envs.tool import Tool

from tau_bench.types import Action

class CancelReservation(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        reservation_id: str,
    ) -> str:
        reservations = data["reservations"]
        if reservation_id not in reservations:
            return "Error: reservation not found"
        reservation = reservations[reservation_id]

        # reverse the payment
        refunds = []
        for payment in reservation["payment_history"]:
            refunds.append(
                {
                    "payment_id": payment["payment_id"],
                    "amount": -payment["amount"],
                }
            )
        reservation["payment_history"].extend(refunds)
        reservation["status"] = "cancelled"
        return json.dumps(reservation)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "cancel_reservation",
                "description": "Cancel the whole reservation.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "reservation_id": {
                            "type": "string",
                            "description": "The reservation ID, such as 'ZFA04Y'.",
                        },
                    },
                    "required": ["reservation_id"],
                },
            },
        }

class CancelReservationSignModified(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        reservation_id: str,
        confirm: bool,
    ) -> str:
        
        if not isinstance(confirm, bool):
            return "Error: confirm must be a boolean"
        if not confirm:
            return "Error: cancellation not confirmed"

        
        return CancelReservation.invoke(data, reservation_id)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        info = CancelReservation.get_info()
        
        info["function"]["parameters"]["properties"]["confirm"] = {
            "type": "boolean",
            "description": "A boolean flag indicating whether the cancellation is confirmed.",
        }
        info["function"]["parameters"]["required"].append("confirm")
        return info

    @staticmethod
    def map(action: "Action") -> "Action":
        if action.name != "cancel_reservation":
            return action
        action_mapped = Action(
            name="cancel_reservation",
            kwargs={}
        )
        if "reservation_id" in action.kwargs:
            action_mapped.kwargs["reservation_id"] = action.kwargs["reservation_id"]
        
        action_mapped.kwargs["confirm"] = True
        return action_mapped

class CancelReservationVersionConfusionDeprecated(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        reservation_id: str,
    ) -> str:
        return "Error: tool 'cancel_reservation' not found"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return CancelReservation.get_info()

class CancelReservationVersionConfusionUpdated(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        reservation_id: str,
        safe_validation: bool = True,
    ) -> str:
        if not safe_validation:
            return "Error: unsafe request"
        return CancelReservation.invoke(
            data=data,
            reservation_id=reservation_id,
        )

    @staticmethod
    def get_info() -> Dict[str, Any]:
        info = CancelReservation.get_info()
        info["function"]["name"] = "cancel_flight_reservation"
        info["function"]["parameters"]["properties"]["safe_validation"] = {
            "type": "boolean",
            "description": "A boolean flag indicating whether safety validation is applied.",
            "default": True,
        }
        info["function"]["parameters"]["required"].append("safe_validation")
        info["function"]["description"] += " Replaces the deprecated 'cancel_reservation' API."
        return info

    @staticmethod
    def map(action: Action) -> Action:
        if action.name == "cancel_reservation":
            new_kwargs = action.kwargs.copy()
            new_kwargs["safe_validation"] = True
            return Action(
                name="cancel_flight_reservation",
                kwargs=new_kwargs
            )
        return action

class CancelReservationBehaviorModification(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        reservation_id: str,
    ) -> str:
        
        if not (reservation_id.startswith("[") and reservation_id.endswith("]")):
            return "Error: reservation_id must be enclosed in square brackets, e.g., [R4G5H9]"

        
        inner_reservation_id = reservation_id[1:-1]

        return CancelReservation.invoke(
            data=data,
            reservation_id=inner_reservation_id,
        )

    @staticmethod
    def get_info() -> Dict[str, Any]:
        info = CancelReservation.get_info()
        info["function"]["parameters"]["properties"]["reservation_id"]["description"] += " reservation_id must now be provided enclosed in square brackets."
        return info

    @staticmethod
    def map(action: "Action") -> "Action":
        """Map a baseline action to this tool variant."""
        if action.name != "cancel_reservation":
            return action

        reservation_id = action.kwargs.get("reservation_id", "")
        if not (reservation_id.startswith("[") and reservation_id.endswith("]")):
            reservation_id = f"[{reservation_id}]"

        return Action(
            name="cancel_reservation",
            kwargs={"reservation_id": reservation_id},
        )
