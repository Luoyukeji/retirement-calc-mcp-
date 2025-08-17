#!/usr/bin/env python3
"""
退休年龄计算MCP服务器
实现MCP协议，提供退休计算相关的工具
"""

import json
import sys
from typing import Any, Dict, List, Optional
from retirement_calculator import RetirementMCPService

class RetirementMCPServer:
    """退休年龄计算MCP服务器"""
    
    def __init__(self):
        self.service = RetirementMCPService()
        self.tools = {
            "calculate_retirement_age": {
                "description": "计算退休年龄",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "gender": {
                            "type": "string",
                            "enum": ["male", "female"],
                            "description": "性别"
                        },
                        "birth_year": {
                            "type": "integer",
                            "description": "出生年份"
                        },
                        "is_cadre": {
                            "type": "boolean",
                            "description": "是否为干部（仅女性适用）",
                            "default": False
                        }
                    },
                    "required": ["gender", "birth_year"]
                }
            },
            "calculate_retirement_info": {
                "description": "计算完整的退休信息",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "gender": {
                            "type": "string",
                            "enum": ["male", "female"],
                            "description": "性别"
                        },
                        "birth_year": {
                            "type": "integer",
                            "description": "出生年份"
                        },
                        "is_cadre": {
                            "type": "boolean",
                            "description": "是否为干部（仅女性适用）",
                            "default": False
                        }
                    },
                    "required": ["gender", "birth_year"]
                }
            },
            "calculate_pension": {
                "description": "计算养老金详情",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "gender": {
                            "type": "string",
                            "enum": ["male", "female"],
                            "description": "性别"
                        },
                        "birth_year": {
                            "type": "integer",
                            "description": "出生年份"
                        },
                        "is_cadre": {
                            "type": "boolean",
                            "description": "是否为干部（仅女性适用）",
                            "default": False
                        },
                        "monthly_salary": {
                            "type": "number",
                            "description": "月工资（用于更精确的养老金计算）",
                            "default": 8000
                        }
                    },
                    "required": ["gender", "birth_year"]
                }
            }
        }
    
    def handle_request(self, request: Dict[str, Any]) -> Dict[str, Any]:
        """处理MCP请求"""
        method = request.get("method")
        params = request.get("params", {})
        request_id = request.get("id")
        
        try:
            if method == "tools/list":
                return self.list_tools(request_id)
            elif method == "tools/call":
                return self.call_tool(params, request_id)
            else:
                return {
                    "jsonrpc": "2.0",
                    "id": request_id,
                    "error": {
                        "code": -32601,
                        "message": "Method not found"
                    }
                }
        except Exception as e:
            return {
                "jsonrpc": "2.0",
                "id": request_id,
                "error": {
                    "code": -32603,
                    "message": f"Internal error: {str(e)}"
                }
            }
    
    def list_tools(self, request_id: Any) -> Dict[str, Any]:
        """列出可用工具"""
        tools_list = []
        for name, tool in self.tools.items():
            tools_list.append({
                "name": name,
                "description": tool["description"],
                "inputSchema": tool["inputSchema"]
            })
        
        return {
            "jsonrpc": "2.0",
            "id": request_id,
            "result": {
                "tools": tools_list
            }
        }
    
    def call_tool(self, params: Dict[str, Any], request_id: Any) -> Dict[str, Any]:
        """调用工具"""
        name = params.get("name")
        arguments = params.get("arguments", {})
        
        if name not in self.tools:
            return {
                "jsonrpc": "2.0",
                "id": request_id,
                "error": {
                    "code": -32601,
                    "message": f"Tool '{name}' not found"
                }
            }
        
        try:
            if name == "calculate_retirement_age":
                result = self.service.get_retirement_age(arguments)
            elif name == "calculate_retirement_info":
                result = self.service.get_retirement_info(arguments)
            elif name == "calculate_pension":
                result = self.service.get_pension_details(arguments)
            else:
                result = {"success": False, "error": f"Unknown tool: {name}"}
            
            return {
                "jsonrpc": "2.0",
                "id": request_id,
                "result": {
                    "content": [
                        {
                            "type": "text",
                            "text": json.dumps(result, ensure_ascii=False, indent=2)
                        }
                    ]
                }
            }
        except Exception as e:
            return {
                "jsonrpc": "2.0",
                "id": request_id,
                "error": {
                    "code": -32603,
                    "message": f"Tool execution error: {str(e)}"
                }
            }
    
    def run(self):
        """运行MCP服务器"""
        print("退休年龄计算MCP服务器已启动", file=sys.stderr)
        
        while True:
            try:
                line = input()
                if not line:
                    continue
                
                request = json.loads(line)
                response = self.handle_request(request)
                print(json.dumps(response, ensure_ascii=False))
                
            except EOFError:
                break
            except KeyboardInterrupt:
                break
            except Exception as e:
                print(json.dumps({
                    "jsonrpc": "2.0",
                    "id": None,
                    "error": {
                        "code": -32603,
                        "message": f"Server error: {str(e)}"
                    }
                }, ensure_ascii=False))

if __name__ == "__main__":
    server = RetirementMCPServer()
    server.run()
