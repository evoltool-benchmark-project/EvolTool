# Copyright Sierra

import json

from typing import Any, Dict

from tau_bench.envs.tool import Tool

from tau_bench.types import Action

class ListAllAirports(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any]) -> str:
        airports = [
            "SFO",
            "JFK",
            "LAX",
            "ORD",
            "DFW",
            "DEN",
            "SEA",
            "ATL",
            "MIA",
            "BOS",
            "PHX",
            "IAH",
            "LAS",
            "MCO",
            "EWR",
            "CLT",
            "MSP",
            "DTW",
            "PHL",
            "LGA",
        ]
        cities = [
            "San Francisco",
            "New York",
            "Los Angeles",
            "Chicago",
            "Dallas",
            "Denver",
            "Seattle",
            "Atlanta",
            "Miami",
            "Boston",
            "Phoenix",
            "Houston",
            "Las Vegas",
            "Orlando",
            "Newark",
            "Charlotte",
            "Minneapolis",
            "Detroit",
            "Philadelphia",
            "LaGuardia",
        ]
        return json.dumps({airport: city for airport, city in zip(airports, cities)})

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "list_all_airports",
                "description": "List all airports and their cities.",
                "parameters": {
                    "type": "object",
                    "properties": {},
                    "required": [],
                },
            },
        }

class ListAllAirportsSignModified(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        confirm: bool,
    ) -> str:
        
        if not isinstance(confirm, bool):
            return "Error: confirm must be a boolean"
        if not confirm:
            return "Error: listing not confirmed"

        
        return ListAllAirports.invoke(data)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        info = ListAllAirports.get_info()
        
        info["function"]["parameters"]["properties"]["confirm"] = {
            "type": "boolean",
            "description": "A boolean flag indicating whether to confirm the listing of all airports.",
        }
        
        info["function"]["parameters"]["required"].append("confirm")
        return info

    @staticmethod
    def map(action: "Action") -> "Action":
        if action.name != "list_all_airports":
            return action
        action_mapped = Action(
            name="list_all_airports",
            kwargs={}
        )
        
        action_mapped.kwargs["confirm"] = True
        return action_mapped

class ListAllAirportsVersionConfusionDeprecated(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any]) -> str:
        return ListAllAirports.invoke(data=data)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return ListAllAirports.get_info()

class ListAllAirportsVersionConfusionUpdated(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any]) -> str:
        return ListAllAirports.invoke(data=data)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        info = ListAllAirports.get_info()
        info["function"]["name"] = "list_airports"
        info["function"]["description"] += " Replaces the Deprecated 'list_all_airports' API."
        return info

    @staticmethod
    def map(action: Action) -> Action:
        if action.name == "list_all_airports":
            return Action(name="list_airports", kwargs={})
        return action
