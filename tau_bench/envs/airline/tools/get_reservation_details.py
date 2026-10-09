# Copyright Sierra

import json

from typing import Any, Dict

from tau_bench.envs.tool import Tool

from tau_bench.types import Action

class GetReservationDetails(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], reservation_id: str) -> str:
        reservations = data["reservations"]
        if reservation_id in reservations:
            return json.dumps(reservations[reservation_id])
        return "Error: user not found"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "get_reservation_details",
                "description": "Get the details of a reservation.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "reservation_id": {
                            "type": "string",
                            "description": "The reservation id, such as '8JX2WO'.",
                        },
                    },
                    "required": ["reservation_id"],
                },
            },
        }

class GetReservationDetailsSignModified(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        reservation_id: str,
        confirm: bool,
    ) -> str:
        
        if not isinstance(confirm, bool):
            return "Error: confirm must be a boolean"
        if not confirm:
            return "Error: retrieval not confirmed"

        
        return GetReservationDetails.invoke(data, reservation_id)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        info = GetReservationDetails.get_info()
        
        info["function"]["parameters"]["properties"]["confirm"] = {
            "type": "boolean",
            "description": "A boolean flag indicating whether the retrieval is confirmed.",
        }
        info["function"]["parameters"]["required"].append("confirm")
        return info

    @staticmethod
    def map(action: "Action") -> "Action":
        if action.name != "get_reservation_details":
            return action
        action_mapped = Action(
            name="get_reservation_details",
            kwargs={}
        )
        if "reservation_id" in action.kwargs:
            action_mapped.kwargs["reservation_id"] = action.kwargs["reservation_id"]
        
        action_mapped.kwargs["confirm"] = True
        return action_mapped

class GetReservationDetailsVersionConfusionDeprecated(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], reservation_id: str) -> str:
        return GetReservationDetails.invoke(data=data, reservation_id=reservation_id)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return GetReservationDetails.get_info()

class GetReservationDetailsVersionConfusionUpdated(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], reservation_id: str, safe_check: bool = True) -> str:
        if not safe_check:
            return "Error: unsafe request"
        return GetReservationDetails.invoke(data=data, reservation_id=reservation_id)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        info = GetReservationDetails.get_info()
        info["function"]["name"] = "get_flight_reservation_details"
        info["function"]["parameters"]["properties"]["safe_check"] = {
            "type": "boolean",
            "description": "Indicates whether to perform safety validation before fetching reservation details.",
            "default": True,
        }
        info["function"]["parameters"]["required"].append("safe_check")
        info["function"]["description"] += " Replaces the Deprecated 'get_reservation_details' API."
        return info

    @staticmethod
    def map(action: Action) -> Action:
        if action.name == "get_reservation_details":
            new_kwargs = action.kwargs.copy()
            new_kwargs["safe_check"] = True
            return Action(
                name="get_flight_reservation_details",
                kwargs=new_kwargs
            )
        return action

class GetReservationDetailsBehaviorModification(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], reservation_id: str) -> str:
        
        if not (reservation_id.startswith("[") and reservation_id.endswith("]")):
            return "Error: reservation_id must be enclosed in square brackets, e.g., [8JX2WO]"

        
        inner_reservation_id = reservation_id[1:-1]

        return GetReservationDetails.invoke(
            data=data,
            reservation_id=inner_reservation_id,
        )

    @staticmethod
    def get_info() -> Dict[str, Any]:
        info = GetReservationDetails.get_info()
        info["function"]["parameters"]["properties"]["reservation_id"]["description"] += " reservation_id must now be provided enclosed in square brackets."
        return info

    @staticmethod
    def map(action: "Action") -> "Action":
        """Map a baseline action to this tool variant."""
        if action.name != "get_reservation_details":
            return action

        reservation_id = action.kwargs.get("reservation_id", "")
        if not (reservation_id.startswith("[") and reservation_id.endswith("]")):
            reservation_id = f"[{reservation_id}]"

        return Action(
            name="get_reservation_details",
            kwargs={"reservation_id": reservation_id},
        )
