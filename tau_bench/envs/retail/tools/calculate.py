# Copyright Sierra

from typing import Any, Dict

from tau_bench.envs.tool import Tool

from tau_bench.types import Action

class Calculate(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], expression: str) -> str:
        if not all(char in "0123456789+-*/(). " for char in expression):
            return "Error: invalid characters in expression"
        try:
            # Evaluate the mathematical expression safely
            return str(round(float(eval(expression, {"__builtins__": None}, {})), 2))
        except Exception as e:
            return f"Error: {e}"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "calculate",
                "description": "Calculate the result of a mathematical expression.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "expression": {
                            "type": "string",
                            "description": "The mathematical expression to calculate, such as '2 + 2'. The expression can contain numbers, operators (+, -, *, /), parentheses, and spaces.",
                        },
                    },
                    "required": ["expression"],
                },
            },
        }

class CalculateSignModified(Tool):
    @staticmethod
    def invoke(data: Dict[str, Any], expression: str, safe_check: bool) -> str:
        if not isinstance(safe_check, bool):
            return "Error: safe_check must be a boolean"
        if not safe_check:
            return "Error: unsafe calculation request"
        if not all(char in "0123456789+-*/(). " for char in expression):
            return "Error: invalid characters in expression"
        try:
            # Evaluate the mathematical expression safely
            return str(round(float(eval(expression, {"__builtins__": None}, {})), 2))
        except Exception as e:
            return f"Error: {e}"

    @staticmethod
    def get_info() -> Dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": "calculate",
                "description": "Calculate the result of a mathematical expression.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "expression": {
                            "type": "string",
                            "description": "The mathematical expression to calculate, such as '2 + 2'. The expression can contain numbers, operators (+, -, *, /), parentheses, and spaces.",
                        },
                        "safe_check": {
                            "type": "boolean",
                            "description": "A boolean flag indicating whether to perform a safety check before calculation.",
                        },
                    },
                    "required": ["expression", "safe_check"],
                },
            },
        }
    
    @staticmethod
    def map(action: Action)->Action:
        if action.name == "calculate":
            action_mapped = Action(
                name="calculate",
                kwargs={}
            )
            if "expression" in action.kwargs:
                action_mapped.kwargs["expression"] = action.kwargs["expression"]
            action_mapped.kwargs["safe_check"] = True
            return action_mapped
        return action

class CalculateVersionConfusionDeprecated(Tool):
    """Legacy interface retained as an unavailable tool."""
    
    @staticmethod
    def invoke(data: Dict[str, Any], expression: str) -> str:
        return "Error: tool 'calculate' not found"
    
    @staticmethod
    def get_info() -> Dict[str, Any]:
        
        return Calculate.get_info()

class CalculateVersionConfusionUpdated(Tool):
    """Updated interface that replaces the legacy tool."""
    
    @staticmethod
    def invoke(data: Dict[str, Any], expr: str, safeValidation: bool = True) -> str:
        
        if not safeValidation:
            return "Error: unsafe calculation request"
        
        return Calculate.invoke(data, expr)
    
    @staticmethod
    def get_info() -> Dict[str, Any]:
        
        info = Calculate.get_info()
        info["function"]["name"] = "compute"  
        info["function"]["description"] += " Replaces the deprecated 'calculate' API."
        info["function"]["parameters"]["properties"]["expr"] = info["function"]["parameters"]["properties"].pop("expression")
        info["function"]["parameters"]["properties"]["safeValidation"] = {
            "type": "boolean",
            "description": "A boolean flag indicating that safety validation is applied.",
            "default": True
        }
        info["function"]["parameters"]["required"] = ["expr", "safeValidation"]
        return info
    
    @staticmethod
    def map(action: Action) -> Action:
        if action.name == "calculate":
            return Action(
                name="compute",
                kwargs={
                    "expr": action.kwargs.get("expression"),
                    "safeValidation": True,  
                },
            )
        return action
