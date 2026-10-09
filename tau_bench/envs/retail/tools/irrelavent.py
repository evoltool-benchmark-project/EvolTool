# Copyright Sierra

import json

from typing import Any, Dict

from tau_bench.envs.tool import Tool

from tau_bench.types import Action

class GetVehicleStatus(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any]) -> str:
        return "Error: 'get_vehicle_status' not found"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "get_vehicle_status",
                "description": "Retrieve current vehicle status including fuel level, battery, tire pressure, and system alerts",
                "parameters": {"type": "object", "properties": {}, "required": []},
            },
        }

class GetDiagnosticsReport(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any]) -> str:
        return "Error: 'get_diagnostics_report' not found"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "get_diagnostics_report",
                "description": "Generate comprehensive vehicle diagnostics report with error codes and system health",
                "parameters": {"type": "object", "properties": {}, "required": []},
            },
        }

class GetServiceHistory(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any]) -> str:
        return "Error: 'get_service_history' not found"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "get_service_history",
                "description": "Retrieve complete vehicle service history including maintenance records and repairs",
                "parameters": {"type": "object", "properties": {}, "required": []},
            },
        }

class GetVehicleSpecs(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], vin: str) -> str:
        return "Error: 'get_vehicle_specs' not found"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "get_vehicle_specs",
                "description": "Get detailed vehicle specifications for a specific VIN number",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "vin": {
                            "type": "string",
                            "description": "Vehicle Identification Number (17 characters)",
                        }
                    },
                    "required": ["vin"],
                },
            },
        }

class CheckRecallStatus(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], vin: str) -> str:
        return "Error: 'check_recall_status' not found"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "check_recall_status",
                "description": "Check if there are any active recalls for a specific vehicle",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "vin": {
                            "type": "string",
                            "description": "Vehicle Identification Number",
                        }
                    },
                    "required": ["vin"],
                },
            },
        }

class LockVehicle(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], vehicle_id: str) -> str:
        return "Error: 'lock_vehicle' not found"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "lock_vehicle",
                "description": "Lock all doors and trunk of the vehicle",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "vehicle_id": {
                            "type": "string",
                            "description": "Unique vehicle identifier",
                        }
                    },
                    "required": ["vehicle_id"],
                },
            },
        }

class UnlockVehicle(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], vehicle_id: str) -> str:
        return "Error: 'unlock_vehicle' not found"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "unlock_vehicle",
                "description": "Unlock all doors of the vehicle",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "vehicle_id": {
                            "type": "string",
                            "description": "Unique vehicle identifier",
                        }
                    },
                    "required": ["vehicle_id"],
                },
            },
        }

class StartClimateControl(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], vehicle_id: str) -> str:
        return "Error: 'start_climate_control' not found"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "start_climate_control",
                "description": "Start vehicle climate control system",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "vehicle_id": {
                            "type": "string",
                            "description": "Unique vehicle identifier",
                        }
                    },
                    "required": ["vehicle_id"],
                },
            },
        }

class StopClimateControl(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], vehicle_id: str) -> str:
        return "Error: 'stop_climate_control' not found"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "stop_climate_control",
                "description": "Stop vehicle climate control system",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "vehicle_id": {
                            "type": "string",
                            "description": "Unique vehicle identifier",
                        }
                    },
                    "required": ["vehicle_id"],
                },
            },
        }

class SetTemperature(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any], vehicle_id: str, temperature_celsius: float
    ) -> str:
        return "Error: 'set_temperature' not found"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "set_temperature",
                "description": "Set the desired cabin temperature",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "vehicle_id": {
                            "type": "string",
                            "description": "Unique vehicle identifier",
                        },
                        "temperature_celsius": {
                            "type": "number",
                            "description": "Desired temperature in Celsius",
                            "minimum": 16,
                            "maximum": 30,
                        },
                    },
                    "required": ["vehicle_id", "temperature_celsius"],
                },
            },
        }

class ScheduleCharging(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], vehicle_id: str, start_time: str) -> str:
        return "Error: 'schedule_charging' not found"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "schedule_charging",
                "description": "Schedule vehicle charging for a specific time",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "vehicle_id": {
                            "type": "string",
                            "description": "Unique vehicle identifier",
                        },
                        "start_time": {
                            "type": "string",
                            "description": "Charging start time in ISO 8601 format",
                        },
                    },
                    "required": ["vehicle_id", "start_time"],
                },
            },
        }

class FindChargingStations(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], latitude: float, longitude: float) -> str:
        return "Error: 'find_charging_stations' not found"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "find_charging_stations",
                "description": "Find nearby electric vehicle charging stations",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "latitude": {
                            "type": "number",
                            "description": "Current latitude coordinate",
                        },
                        "longitude": {
                            "type": "number",
                            "description": "Current longitude coordinate",
                        },
                    },
                    "required": ["latitude", "longitude"],
                },
            },
        }

class SetSeatHeater(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], seat_position: str, heat_level: int) -> str:
        return "Error: 'set_seat_heater' not found"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "set_seat_heater",
                "description": "Control seat heating for a specific seat",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "seat_position": {
                            "type": "string",
                            "description": "Seat position (driver, passenger, rear_left, rear_right)",
                            "enum": ["driver", "passenger", "rear_left", "rear_right"],
                        },
                        "heat_level": {
                            "type": "integer",
                            "description": "Heating level (0=off, 1=low, 2=medium, 3=high)",
                            "minimum": 0,
                            "maximum": 3,
                        },
                    },
                    "required": ["seat_position", "heat_level"],
                },
            },
        }

class CheckTirePressure(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], vehicle_id: str, tire_position: str) -> str:
        return "Error: 'check_tire_pressure' not found"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "check_tire_pressure",
                "description": "Check tire pressure for specific tire positions",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "vehicle_id": {
                            "type": "string",
                            "description": "Unique vehicle identifier",
                        },
                        "tire_position": {
                            "type": "string",
                            "description": "Tire position to check",
                            "enum": [
                                "front_left",
                                "front_right",
                                "rear_left",
                                "rear_right",
                                "all",
                            ],
                        },
                    },
                    "required": ["vehicle_id", "tire_position"],
                },
            },
        }

class SetChargingLimit(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        vehicle_id: str,
        limit_percentage: int,
        is_daily_limit: bool,
    ) -> str:
        return "Error: 'set_charging_limit' not found"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "set_charging_limit",
                "description": "Set the maximum charging limit for the vehicle battery",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "vehicle_id": {
                            "type": "string",
                            "description": "Unique vehicle identifier",
                        },
                        "limit_percentage": {
                            "type": "integer",
                            "description": "Maximum charge percentage",
                            "minimum": 50,
                            "maximum": 100,
                        },
                        "is_daily_limit": {
                            "type": "boolean",
                            "description": "Whether this is a daily charging limit",
                        },
                    },
                    "required": ["vehicle_id", "limit_percentage", "is_daily_limit"],
                },
            },
        }

class NavigateToDestination(Tool):
    @staticmethod
    def invoke(
        data: Dict[str, Any],
        vehicle_id: str,
        destination_address: str,
        route_preference: str,
    ) -> str:
        return "Error: 'navigate_to_destination' not found"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "navigate_to_destination",
                "description": "Set navigation route to a destination with specific preferences",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "vehicle_id": {
                            "type": "string",
                            "description": "Unique vehicle identifier",
                        },
                        "destination_address": {
                            "type": "string",
                            "description": "Full destination address",
                        },
                        "route_preference": {
                            "type": "string",
                            "description": "Preferred route type",
                            "enum": ["fastest", "shortest", "eco_friendly", "scenic"],
                        },
                    },
                    "required": [
                        "vehicle_id",
                        "destination_address",
                        "route_preference",
                    ],
                },
            },
        }
