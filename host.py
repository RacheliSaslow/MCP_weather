import os

# הנתיב לקובץ התעודה של נטפרי ששמנו בתיקייה
cert_path = os.path.join(os.path.dirname(__file__), "netfree-ca.crt")

# הפניית כל בקשות הרשת (כולל ג'מיני) להשתמש בתעודה של נטפרי
os.environ["GRPC_DEFAULT_SSL_ROOTS_FILE_PATH"] = cert_path
os.environ["REQUESTS_CA_BUNDLE"] = cert_path
os.environ["SSL_CERT_FILE"] = cert_path

import certifi

# הגדרת משתנה סביבה שמפנה את gRPC לקובץ התעודות המעודכן
os.environ["GRPC_DEFAULT_SSL_ROOTS_FILE_PATH"] = certifi.where()


import asyncio
import os
import ssl
from contextlib import AsyncExitStack
from typing import Any

import google.generativeai as genai
import urllib3

# Disable SSL warnings for Netfree
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# Bypass SSL verification for Netfree
ssl._create_default_https_context = ssl._create_unverified_context

from client import MCPClient
from dotenv import load_dotenv

load_dotenv()


class ChatHost:
    def __init__(self):
        self.mcp_clients: list[MCPClient] = [MCPClient("./weather_USA.py")]
        self.tool_clients: dict[str, tuple[MCPClient, str]] = {}
        self.clients_connected = False
        self.exit_stack = AsyncExitStack()
        
        # Initialize Gemini API
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise ValueError("GOOGLE_API_KEY environment variable not set")
        genai.configure(api_key=api_key)

    async def connect_mcp_clients(self):
        """Connect all configured MCP clients once."""
        if self.clients_connected:
            return

        for client in self.mcp_clients:
            if client.session is None:
                await client.connect_to_server()

        if not self.mcp_clients:
            raise RuntimeError("No MCP clients are connected")

        self.clients_connected = True

    async def get_available_tools(self) -> list[dict[str, Any]]:
        """Collect tools from all MCP clients and map them back to their owner."""
        await self.connect_mcp_clients()
        self.tool_clients = {}
        available_tools: list[dict[str, Any]] = []

        for client in self.mcp_clients:
            if client.session is None:
                print(f"Warning: MCP client {client.client_name} is not connected, skipping")
                continue

            try:
                response = await client.session.list_tools()
                for tool in response.tools:
                    exposed_name = f"{client.client_name}__{tool.name}"
                    if exposed_name in self.tool_clients:
                        raise RuntimeError(f"Duplicate tool name detected: {exposed_name}")

                    self.tool_clients[exposed_name] = (client, tool.name)
                    available_tools.append(
                        {
                            "name": exposed_name,
                            "description": f"[{client.client_name}] {tool.description}",
                            "input_schema": tool.inputSchema,
                        }
                    )
            except Exception as e:
                print(f"Warning: Failed to get tools from {client.client_name}: {str(e)}")
                continue

        if not available_tools:
            raise RuntimeError("No tools available from any MCP client")

        return available_tools


    async def process_query(self, query: str) -> str:
        """Process a query using Gemini and available tools"""
        available_tools = await self.get_available_tools()
        
        # Create a system prompt describing available tools
        tools_description = "Available tools:\n"
        for tool in available_tools:
            tools_description += f"\n- {tool['name']}: {tool['description']}\n"
            tools_description += f"  Parameters: {tool['input_schema']}\n"
        
        system_prompt = f"""You are a helpful assistant with access to the following tools:

{tools_description}

When the user asks for information that requires a tool, call it using this format:
[TOOL_CALL: tool_name with {{param1: value1, param2: value2}}]

After calling a tool, wait for the result and provide a helpful response to the user."""
        
        final_text = []
        
        # Simple single turn - just ask Gemini with tools context
        user_message = f"{system_prompt}\n\nUser query: {query}"
        
        try:
            response = genai.GenerativeModel("gemini-2.0-flash").generate_content(user_message)
            response_text = response.text if hasattr(response, 'text') else str(response)
            final_text.append(response_text)
            
            # Check if response mentions tool calls
            if "[TOOL_CALL:" in response_text:
                # Extract and process tool calls
                import re
                tool_call_pattern = r'\[TOOL_CALL:\s*(\w+)\s+with\s+({[^}]+})\]'
                matches = re.findall(tool_call_pattern, response_text)
                
                for tool_name, tool_args_str in matches:
                    if tool_name in self.tool_clients:
                        client, original_tool_name = self.tool_clients[tool_name]
                        if client.session:
                            try:
                                # Parse the args string (simple JSON-like format)
                                tool_args = eval(tool_args_str)
                                result = await client.session.call_tool(original_tool_name, tool_args)
                                final_text.append(f"\n[Tool {tool_name} result: {result.content}]")
                            except Exception as e:
                                final_text.append(f"\n[Error calling {tool_name}: {str(e)}]")
            
            return "\n".join(final_text)
            
        except Exception as e:
            return f"Error: {str(e)}"
    
    async def chat_loop(self):
        """Run an interactive chat loop"""
        print("\nMCP Client Started!")
        print("Type your queries or 'quit' to exit.")
        
        while True:
            try:
                query = input("\nQuery: ").strip()
                
                if query.lower() == 'quit':
                    break
                
                response = await self.process_query(query)
                print("\n" + response)
                
            except Exception as e:
                print(f"\nchat_loop Error: {str(e)}")
                
    async def cleanup(self):
        """Clean up resources"""
        for client in reversed(self.mcp_clients):
            await client.cleanup()
        await self.exit_stack.aclose()
        
        
async def main():
    host = ChatHost()
    try:
        await host.chat_loop()
    finally:
        await host.cleanup()
        
if __name__ == "__main__":
    asyncio.run(main())
