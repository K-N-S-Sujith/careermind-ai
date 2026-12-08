from mcp.server import create_mcp_server


def test_mcp_server_lists_tools_resources_and_prompts():
    server = create_mcp_server()

    tools = server.list_tools()
    resources = server.list_resources()
    prompts = server.list_prompts()

    assert len(tools) >= 5
    assert any(t["name"] == "search_job_sources" for t in tools)
    assert any(r["uri"] == "career://jobs" for r in resources)
    assert any(p["name"] == "job_match" for p in prompts)


def test_mcp_server_handle_request():
    server = create_mcp_server()

    res = server.handle_request(
        {
            "method": "tools/call",
            "params": {
                "name": "search_job_sources",
                "arguments": {"query": "Backend"},
            },
        }
    )

    assert len(res["result"]) >= 1
