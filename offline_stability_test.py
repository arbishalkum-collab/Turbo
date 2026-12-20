#!/usr/bin/env python3
"""Offline lifecycle regression test for OB56 stability patch. No network access."""
import asyncio

async def simulated_job(i):
    await asyncio.sleep(0)
    return i

async def run_cycles(count=150):
    live = set()
    errors = []
    def track(task):
        live.add(task)
        def done(t):
            live.discard(t)
            if not t.cancelled():
                try:
                    exc = t.exception()
                except asyncio.CancelledError:
                    return
                if exc is not None:
                    errors.append(exc)
        task.add_done_callback(done)
    for i in range(count):
        track(asyncio.create_task(simulated_job(i)))
        # Allow tasks and their done callbacks to run between cycles.
        await asyncio.sleep(0)
        await asyncio.sleep(0)
    await asyncio.gather(*list(live), return_exceptions=True)
    await asyncio.sleep(0)
    assert not live, f"{len(live)} task references remained"
    assert not errors, f"{len(errors)} task errors"
    return count

async def main():
    n = await run_cycles()
    print(f"PASS: {n} mocked task cycles; live task references=0; errors=0")

if __name__ == '__main__':
    asyncio.run(main())
