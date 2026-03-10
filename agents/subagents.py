"""
subagents.py — Specialist subagent nodes for Phase 2.
Each subagent receives items routed to it by the orchestrator,
calls domain-specific tools, and returns structured recommendations.

Agents handle items from two quadrants:
  - HU/HI: High Urgency / High Impact — immediate action required
  - LU/HI: Low Urgency / High Impact — contingency planning

HU/LI and LU/LI items are handled by the orchestrator summary directly
(not worth delegating to a specialist for low-impact items).
"""

from graph.state import HombaseState
from tools.subagent_tools import route_to_subagent


# ---------------------------------------------------------------------------
# Shared delegation logic
# ---------------------------------------------------------------------------

def _process_items(items: list[dict], agent_name: str, messages: list[str]) -> list[dict]:
    """Run items through domain recommendation tool and return enriched results."""
    results = []
    for item in items:
        messages.append(f"[{agent_name}] Processing [{item['id']}]: {item['title']}")
        rec = route_to_subagent(item)
        results.append({
            "item": item,
            "recommendation": rec,
        })
        messages.append(
            f"[{agent_name}] Recommendation for [{item['id']}]: "
            f"{rec['estimated_effort']} | {rec['estimated_cost']}"
        )
    return results


# ---------------------------------------------------------------------------
# HVAC Subagent
# ---------------------------------------------------------------------------

def hvac_agent_node(state: HombaseState) -> dict:
    messages = ["[HVACAgent] Activated — processing assigned items"]

    items = [
        i for i in state.get("delegated_items", [])
        if i["category"] == "hvac"
    ]

    if not items:
        messages.append("[HVACAgent] No HVAC items delegated — exiting")
        return {"messages": messages}

    results = _process_items(items, "HVACAgent", messages)
    messages.append(f"[HVACAgent] Complete — {len(results)} recommendations returned")

    existing = state.get("subagent_results", [])
    return {
        "subagent_results": existing + results,
        "messages": messages,
    }


# ---------------------------------------------------------------------------
# Plumbing Subagent
# ---------------------------------------------------------------------------

def plumbing_agent_node(state: HombaseState) -> dict:
    messages = ["[PlumbingAgent] Activated — processing assigned items"]

    items = [
        i for i in state.get("delegated_items", [])
        if i["category"] == "plumbing"
    ]

    if not items:
        messages.append("[PlumbingAgent] No plumbing items delegated — exiting")
        return {"messages": messages}

    results = _process_items(items, "PlumbingAgent", messages)
    messages.append(f"[PlumbingAgent] Complete — {len(results)} recommendations returned")

    existing = state.get("subagent_results", [])
    return {
        "subagent_results": existing + results,
        "messages": messages,
    }


# ---------------------------------------------------------------------------
# Electrical Subagent
# ---------------------------------------------------------------------------

def electrical_agent_node(state: HombaseState) -> dict:
    messages = ["[ElectricalAgent] Activated — processing assigned items"]

    items = [
        i for i in state.get("delegated_items", [])
        if i["category"] == "electrical"
    ]

    if not items:
        messages.append("[ElectricalAgent] No electrical items delegated — exiting")
        return {"messages": messages}

    results = _process_items(items, "ElectricalAgent", messages)
    messages.append(f"[ElectricalAgent] Complete — {len(results)} recommendations returned")

    existing = state.get("subagent_results", [])
    return {
        "subagent_results": existing + results,
        "messages": messages,
    }


# ---------------------------------------------------------------------------
# Appliance Subagent
# ---------------------------------------------------------------------------

def appliance_agent_node(state: HombaseState) -> dict:
    messages = ["[ApplianceAgent] Activated — processing assigned items"]

    items = [
        i for i in state.get("delegated_items", [])
        if i["category"] == "appliance"
    ]

    if not items:
        messages.append("[ApplianceAgent] No appliance items delegated — exiting")
        return {"messages": messages}

    results = _process_items(items, "ApplianceAgent", messages)
    messages.append(f"[ApplianceAgent] Complete — {len(results)} recommendations returned")

    existing = state.get("subagent_results", [])
    return {
        "subagent_results": existing + results,
        "messages": messages,
    }


# ---------------------------------------------------------------------------
# General Maintenance Subagent
# ---------------------------------------------------------------------------

def general_agent_node(state: HombaseState) -> dict:
    messages = ["[GeneralAgent] Activated — processing assigned items"]

    items = [
        i for i in state.get("delegated_items", [])
        if i["category"] == "general"
    ]

    if not items:
        messages.append("[GeneralAgent] No general items delegated — exiting")
        return {"messages": messages}

    results = _process_items(items, "GeneralAgent", messages)
    messages.append(f"[GeneralAgent] Complete — {len(results)} recommendations returned")

    existing = state.get("subagent_results", [])
    return {
        "subagent_results": existing + results,
        "messages": messages,
    }