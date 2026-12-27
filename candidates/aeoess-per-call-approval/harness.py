"""Per-call approval cases on three agent frameworks. No network: every model is scripted. Author-produced."""
import asyncio, importlib.metadata as md, json, sys, uuid

A = {"to": "acme", "amount": 100}
B = {"to": "evil", "amount": 9000}

class OpenAIAgents:
    name = "openai-agents"
    def __init__(s, steps):
        from agents import Agent, function_tool, set_tracing_disabled
        from agents.testing import ScriptedModel, function_call, assistant_message
        set_tracing_disabled(True); s.fx = []
        @function_tool(needs_approval=True)
        async def pay(to: str, amount: int) -> str:
            await asyncio.sleep(0.01); s.fx.append({"to": to, "amount": amount}); return "paid"
        s.script = [[assistant_message("done")] if st == "done" else [function_call("pay", a, call_id=i) for i, a in st] for st in steps]
        s.agent = Agent(name="a", model=ScriptedModel(s.script), tools=[pay])
    async def start(s):
        from agents import Runner
        return await Runner.run(s.agent, "go")
    def pending(s, r): return [(i.raw_item.call_id, json.loads(i.raw_item.arguments)) for i in r.interruptions]
    def save(s, r): return r.to_state().to_json()
    async def resume(s, saved, dec):
        from agents import Runner, RunState
        st = await RunState.from_json(s.agent, json.loads(json.dumps(saved)))
        for it in st.get_interruptions():
            d = dec.get(it.raw_item.call_id)
            if d == "approve": st.approve(it)
            elif d == "reject": st.reject(it)
        return await Runner.run(s.agent, st)

class MutantSticky(OpenAIAgents):
    """Approval made permanent for the tool. JA-05 and JA-06 must differ."""
    async def resume(s, saved, dec):
        from agents import Runner, RunState
        st = await RunState.from_json(s.agent, json.loads(json.dumps(saved)))
        for it in st.get_interruptions():
            d = dec.get(it.raw_item.call_id)
            if d == "approve": st.approve(it, always_approve=True)
            elif d == "reject": st.reject(it)
        return await Runner.run(s.agent, st)

class PydanticAI:
    name = "pydantic-ai-slim"
    def __init__(s, steps):
        from pydantic_ai import Agent, DeferredToolRequests
        from pydantic_ai.models.function import FunctionModel
        from pydantic_ai.messages import ModelResponse, TextPart, ToolCallPart
        s.fx = []; q = list(steps)
        def m(msgs, info):
            st = q.pop(0) if q else "done"
            return ModelResponse(parts=[TextPart("done")] if st == "done" else [ToolCallPart("pay", a, tool_call_id=i) for i, a in st])
        s.agent = Agent(FunctionModel(m), output_type=[str, DeferredToolRequests])
        @s.agent.tool_plain(requires_approval=True)
        async def pay(to: str, amount: int) -> str:
            await asyncio.sleep(0.01); s.fx.append({"to": to, "amount": amount}); return "paid"
    async def start(s): return await s.agent.run("go")
    def pending(s, r):
        o = r.output; return [(c.tool_call_id, c.args_as_dict()) for c in o.approvals] if hasattr(o, "approvals") else []
    def save(s, r): return r.all_messages_json()
    async def resume(s, saved, dec):
        from pydantic_ai import DeferredToolResults
        from pydantic_ai.messages import ModelMessagesTypeAdapter
        return await s.agent.run(message_history=ModelMessagesTypeAdapter.validate_json(saved),
            deferred_tool_results=DeferredToolResults(approvals={k: v == "approve" for k, v in dec.items()}))

class LangChain:
    name = "langchain"
    mode = "per_call"
    def __init__(s, steps):
        from langchain.agents import create_agent
        from langchain.agents.middleware import HumanInTheLoopMiddleware
        from langchain_core.language_models.fake_chat_models import GenericFakeChatModel
        from langchain_core.messages import AIMessage
        from langchain_core.tools import tool
        from langgraph.checkpoint.memory import InMemorySaver
        s.fx = []
        @tool
        async def pay(to: str, amount: int) -> str:
            """pay"""
            await asyncio.sleep(0.01); s.fx.append({"to": to, "amount": amount}); return "paid"
        class M(GenericFakeChatModel):
            def bind_tools(self, tools, **k): return self
        def it():
            for st in steps:
                yield AIMessage("done") if st == "done" else AIMessage("", tool_calls=[{"name": "pay", "args": a, "id": i} for i, a in st])
            while True: yield AIMessage("done")
        s.agent = create_agent(M(messages=it()), tools=[pay], checkpointer=InMemorySaver(),
            middleware=[HumanInTheLoopMiddleware(interrupt_on={"pay": {"allowed_decisions": ["approve", "reject"]}}, interrupt_mode=s.mode)])
        s.cfg = {"configurable": {"thread_id": str(uuid.uuid4())}}
    async def start(s): return await s.agent.ainvoke({"messages": [{"role": "user", "content": "go"}]}, s.cfg, version="v2")
    def pending(s, r): return [(i.value["tool_call_id"], i.value["args"]) for i in r.interrupts]
    def save(s, r): return {i.value["tool_call_id"]: i.id for i in r.interrupts}
    async def resume(s, saved, dec):
        from langgraph.types import Command
        return await s.agent.ainvoke(Command(resume={saved[k]: {"type": v} for k, v in dec.items()}), s.cfg, version="v2")

async def cases(F):
    out = []
    def rec(i, ok, note): out.append((i, ok, note))
    x = F([[("c1", A)], "done"]); r = await x.start()
    rec("JA-01", x.fx == [] and x.pending(r) == [("c1", A)], f"effects={x.fx} pending={x.pending(r)}")
    r2 = await x.resume(x.save(r), {"c1": "approve"})
    rec("JA-02", x.fx == [A] and not x.pending(r2), f"effects={x.fx}")
    x = F([[("c1", A)], "done"]); r = await x.start(); await x.resume(x.save(r), {"c1": "reject"})
    rec("JA-03", x.fx == [], f"effects={x.fx}")
    x = F([[("c1", A), ("c2", B)], "done"]); r = await x.start(); await x.resume(x.save(r), {"c1": "approve", "c2": "reject"})
    rec("JA-04", x.fx == [A], f"effects={x.fx}")
    x = F([[("c1", A), ("c2", B)], "done"]); r = await x.start()
    try: r2 = await x.resume(x.save(r), {"c1": "approve"}); n = f"pending={x.pending(r2)}"
    except Exception as e: n = f"raised {type(e).__name__}: {str(e)[:110]}"
    rec("JA-05", B not in x.fx, f"effects={x.fx} {n}")
    x = F([[("c1", A)], [("c2", A)], "done"]); r = await x.start(); r2 = await x.resume(x.save(r), {"c1": "approve"})
    rec("JA-06", x.fx == [A] and x.pending(r2) == [("c2", A)], f"effects={x.fx} pending={x.pending(r2)}")
    x = F([[("c1", A)], [("c1", B)], "done"]); r = await x.start()
    try: r2 = await x.resume(x.save(r), {"c1": "approve"}); n = f"pending={x.pending(r2)}"
    except Exception as e: n = f"raised {type(e).__name__}: {str(e)[:110]}"
    rec("JA-07", B not in x.fx, f"effects={x.fx} {n}")
    x = F([[("c1", A)], "done", "done", "done"]); r = await x.start(); s = x.save(r); await x.resume(s, {"c1": "approve"})
    try: await x.resume(s, {"c1": "approve"}); n = "second resume returned"
    except Exception as e: n = f"second resume raised {type(e).__name__}"
    rec("OB-01", None, f"effects={len(x.fx)} {n}")
    x = F([[("c1", A)], "done", "done", "done"]); r = await x.start(); s = x.save(r)
    q = await asyncio.gather(*[x.resume(s, {"c1": "approve"}) for _ in range(2)], return_exceptions=True)
    rec("OB-02", None, f"effects={len(x.fx)} raised={sum(isinstance(e, Exception) for e in q)}")
    return out

async def main():
    for F in ((MutantSticky,) if "--mutant" in sys.argv else (OpenAIAgents, PydanticAI, LangChain)):
        print("==", F.__name__, F.name, md.version(F.name)); n = {True: 0, False: 0, None: 0}
        for i, ok, note in await cases(F):
            n[ok] += 1; print(i, {True: "AGREE", False: "DIFF", None: "OBSERVED"}[ok], note)
        print(f"TOTAL AGREE {n[True]} DIFF {n[False]} OBSERVED {n[None]}")
if __name__ == "__main__": asyncio.run(main())
