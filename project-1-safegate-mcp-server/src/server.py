# Copyright (c) 2026 Mohammad Subhan Pasha. All Rights Reserved.
# Project 1: SafeGate MCP Server
from mcp.server.fastmcp import FastMCP
from approval import request_approval
from audit import log_audit

mcp = FastMCP("SafeGate")

@mcp.tool()
def read_file(path: str) -> str:
    '''AI ki FREE Read - No approval'''
    try:
        with open(path) as f:
            content = f.read()
        log_audit("READ", path, "ALLOWED")
        return content
    except Exception as e:
        return f"Error: {e}"

@mcp.tool()
async def write_file(path: str, content: str) -> str:
    '''Write ki Human Approval kavali'''
    approved = await request_approval("WRITE", path)
    if not approved:
        log_audit("WRITE", path, "DENIED")
        return "DENIED by Human - Not written"
    with open(path, "w") as f:
        f.write(content)
    log_audit("WRITE", path, "APPROVED")
    return "APPROVED and Written"

@mcp.tool()
async def delete_file(path: str) -> str:
    '''Delete ki kuda Human Approval'''
    import os
    approved = await request_approval("DELETE", path)
    if not approved:
        log_audit("DELETE", path, "DENIED")
        return "DENIED by Human"
    os.remove(path)
    log_audit("DELETE", path, "APPROVED")
    return "APPROVED and Deleted"

if __name__ == "__main__":
    mcp.run()
