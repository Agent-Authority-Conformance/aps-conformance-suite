"""Two operating system processes answer one LangGraph approval interrupt held in a shared database."""
import asyncio, importlib.metadata as md, os, sys, time
DSN = os.environ["LAB_PG"]
async def agent(cp, ids):
    from langchain.agents import create_agent
    from langchain.agents.middleware import HumanInTheLoopMiddleware
    from langchain_core.language_models.fake_chat_models import GenericFakeChatModel
    from langchain_core.messages import AIMessage
    from langchain_core.tools import tool
    import psycopg
    @tool
    async def pay(to: str, amount: int) -> str:
        """pay"""
        async with await psycopg.AsyncConnection.connect(DSN, autocommit=True) as c: await c.execute("insert into effects(thread) values (%s)", (ids,))
        return "paid"
    class M(GenericFakeChatModel):
        def bind_tools(self, tools, **k): return self
    def it():
        if len(sys.argv) < 3: yield AIMessage("", tool_calls=[{"name": "pay", "args": {"to": "acme", "amount": 100}, "id": "c1"}])
        while True: yield AIMessage("done")
    return create_agent(M(messages=it()), tools=[pay], checkpointer=cp, middleware=[HumanInTheLoopMiddleware(interrupt_on={"pay": {"allowed_decisions": ["approve", "reject"]}}, interrupt_mode="per_call")])
async def main():
    from langgraph.checkpoint.postgres.aio import AsyncPostgresSaver
    from langgraph.types import Command
    import psycopg
    if len(sys.argv) > 2:                                   # worker: thread id, interrupt id, start time
        t, iid, at = sys.argv[1:4]
        async with AsyncPostgresSaver.from_conn_string(DSN) as cp:
            a = await agent(cp, t); await asyncio.sleep(max(0, float(at) - time.time()))
            await a.ainvoke(Command(resume={iid: {"type": "approve"}}), {"configurable": {"thread_id": t}}, version="v2")
        return
    N = int(sys.argv[1]); dup = 0; seq = 0
    async with await psycopg.AsyncConnection.connect(DSN, autocommit=True) as c:
        await c.execute("create table if not exists effects(thread text)"); await c.execute("truncate effects")
        async with AsyncPostgresSaver.from_conn_string(DSN) as cp:
            await cp.setup()
            for mode in ("together", "one after the other"):
                hit = 0
                for i in range(N):
                    t = f"{mode}-{i}-{time.time()}"
                    r = await (await agent(cp, t)).ainvoke({"messages": [{"role": "user", "content": "go"}]}, {"configurable": {"thread_id": t}}, version="v2")
                    iid = r.interrupts[0].id
                    async def w(at):
                        p = await asyncio.create_subprocess_exec(sys.executable, __file__, t, iid, str(at), stderr=asyncio.subprocess.DEVNULL); await p.wait(); return p.returncode
                    if mode == "together": rc = await asyncio.gather(w(time.time() + 4), w(time.time() + 4))
                    else: rc = [await w(0), await w(0)]
                    n = (await (await c.execute("select count(*) from effects where thread=%s", (t,))).fetchone())[0]
                    hit += n > 1; print(mode, i, "effects", n, "exit codes", rc)
                print(f"RESULT {mode}: {hit} of {N} approvals ran the tool more than once")
    print("langchain", md.version("langchain"), "langgraph", md.version("langgraph"), "checkpoint-postgres", md.version("langgraph-checkpoint-postgres"))
asyncio.run(main())
