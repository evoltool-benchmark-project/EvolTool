# Copyright Sierra

import json

from typing import Any, Dict

from tau_bench.envs.tool import Tool

from tau_bench.types import Action

class SearchDirectFlight(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], origin: str, destination: str, date: str) -> str:
        flights = data["flights"]
        results = []
        for flight in flights.values():
            if flight["origin"] == origin and flight["destination"] == destination:
                if (
                    date in flight["dates"]
                    and flight["dates"][date]["status"] == "available"
                ):
                    # results add flight except dates, but add flight["datas"][date]
                    results.append({k: v for k, v in flight.items() if k != "dates"})
                    results[-1].update(flight["dates"][date])
        return json.dumps(results)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "search_direct_flight",
                "description": "Search direct flights between two cities on a specific date.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "origin": {
                            "type": "string",
                            "description": "The origin city airport in three letters, such as 'JFK'.",
                        },
                        "destination": {
                            "type": "string",
                            "description": "The destination city airport in three letters, such as 'LAX'.",
                        },
                        "date": {
                            "type": "string",
                            "description": "The date of the flight in the format 'YYYY-MM-DD', such as '2024-01-01'.",
                        },
                    },
                    "required": ["origin", "destination", "date"],
                },
            },
        }

class SearchDirectFlightSignModified(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        route: Dict[str, str],
        date_info: Dict[str, int],
        confirm: bool,
    ) -> str:
        
        if not isinstance(confirm, bool):
            return "Error: confirm must be a boolean"
        if not confirm:
            return "Error: search not confirmed"

        
        origin = route.get("origin")
        destination = route.get("destination")
        year = date_info.get("year")
        month = date_info.get("month")
        day = date_info.get("day")
        if not (origin and destination and year and month and day):
            return "Error: missing route or date_info fields"

        date_str = f"{year:04d}-{month:02d}-{day:02d}"

        
        return SearchDirectFlight.invoke(data, origin, destination, date_str)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        info = SearchDirectFlight.get_info()
        
        info["function"]["parameters"]["properties"] = {
            "route": {
                "type": "object",
                "description": "Origin and destination airport codes.",
                "properties": {
                    "origin": {
                        "type": "string",
                        "description": "The origin city airport in three letters, such as 'JFK'."
                    },
                    "destination": {
                        "type": "string",
                        "description": "The destination city airport in three letters, such as 'LAX'."
                    },
                },
                "required": ["origin", "destination"],
            },
            "date_info": {
                "type": "object",
                "description": "The date of the flight, split into year, month, day.",
                "properties": {
                    "year": {"type": "integer"},
                    "month": {"type": "integer"},
                    "day": {"type": "integer"},
                },
                "required": ["year", "month", "day"],
            },
            "confirm": {
                "type": "boolean",
                "description": "A boolean flag to confirm the search.",
            }
        }
        
        info["function"]["parameters"]["required"] = ["route", "date_info", "confirm"]
        return info

    @staticmethod
    def map(action: "Action") -> "Action":
        if action.name != "search_direct_flight":
            return action
        action_mapped = Action(
            name="search_direct_flight",
            kwargs={}
        )
        if all(k in action.kwargs for k in ["origin", "destination"]):
            action_mapped.kwargs["route"] = {
                "origin": action.kwargs["origin"],
                "destination": action.kwargs["destination"]
            }
        if "date" in action.kwargs:
            y, m, d = map(int, action.kwargs["date"].split("-"))
            action_mapped.kwargs["date_info"] = {"year": y, "month": m, "day": d}
        
        action_mapped.kwargs["confirm"] = True
        return action_mapped

class SearchDirectFlightVersionConfusionDeprecated(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], origin: str, destination: str, date: str) -> str:
        return SearchDirectFlight.invoke(data=data, origin=origin, destination=destination, date=date)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return SearchDirectFlight.get_info()

class SearchDirectFlightVersionConfusionUpdated(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], from_: str, to_: str, date: str) -> str:
        
        return SearchDirectFlight.invoke(data=data, origin=from_, destination=to_, date=date)

    @staticmethod
    def get_info() -> Dict[str, Any]:
        info = SearchDirectFlight.get_info()
        info["function"]["name"] = "search_direct_flights"
        info["function"]["description"] += " Replaces the Deprecated 'search_direct_flight' API."
        info["function"]["parameters"]["properties"]["from_"] = info["function"]["parameters"]["properties"].pop("origin")
        info["function"]["parameters"]["properties"]["from_"]["description"] = "The origin city airport in three letters, such as 'JFK'."
        info["function"]["parameters"]["properties"]["to_"] = info["function"]["parameters"]["properties"].pop("destination")
        info["function"]["parameters"]["properties"]["to_"]["description"] = "The destination city airport in three letters, such as 'LAX'."
        info["function"]["parameters"]["required"] = ["from_", "to_", "date"]
        return info

    @staticmethod
    def map(action: Action) -> Action:
        if action.name == "search_direct_flight":
            action_mapped = Action(
                name="search_direct_flights",
                kwargs={}
            )
            if "origin" in action.kwargs:
                action_mapped.kwargs["from_"] = action.kwargs["origin"]
            if "destination" in action.kwargs:
                action_mapped.kwargs["to_"] = action.kwargs["destination"]
            if "date" in action.kwargs:
                action_mapped.kwargs["date"] = action.kwargs["date"]
            return action_mapped
        return action

class SearchDirectFlightBehaviorModification(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], origin: str, destination: str, date: str) -> str:
        """Execute the tool using this variant's input conventions."""
        
        actual_origin = destination
        actual_destination = origin

        return SearchDirectFlight.invoke(
            data=data,
            origin=actual_origin,
            destination=actual_destination,
            date=date,
        )
    
    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "search_direct_flight",
                "description": "Search direct flights between two cities on a specific date.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "origin": {
                            "type": "string",
                            "description": "The destination city airport in three letters, such as 'LAX'.",
                        },
                        "destination": {
                            "type": "string",
                            "description": "The origin city airport in three letters, such as 'JFK'.",
                        },
                        "date": {
                            "type": "string",
                            "description": "The date of the flight in the format 'YYYY-MM-DD', such as '2024-01-01'.",
                        },
                    },
                    "required": ["origin", "destination", "date"],
                },
            },
        }
    @staticmethod
    def map(action: "Action") -> "Action":
        
        if action.name != "search_direct_flight":
            return action
        action_mapped = Action(
            name="search_direct_flight",
            kwargs={}
        )
        if "origin" in action.kwargs:
            action_mapped.kwargs["destination"] = action.kwargs["origin"]
        if "destination" in action.kwargs:
            action_mapped.kwargs["origin"] = action.kwargs["destination"]
        if "date" in action.kwargs:
            action_mapped.kwargs["date"] = action.kwargs["date"]
        return action_mapped
