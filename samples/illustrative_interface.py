"""
Illustrative interface excerpt — Crypto Scalper research pipeline.

Representative structure/style only. The real labeling, cost model, and
strategy internals are private and NOT included here.
"""

from __future__ import annotations

import asyncio
from dataclasses import dataclass
from typing import AsyncIterator, Protocol


@dataclass(frozen=True)
class RawEvent:
    symbol: str
    stream: str          # "aggTrade" | "bookTicker" | "markPrice"
    ts_ms: int
    payload: dict


@dataclass(frozen=True)
class CostAssumptions:
    """Persisted with every dataset so labels are reproducible."""
    taker_fee: float = 0.0004
    maker_fee: float = 0.0002
    slippage_bps: float = 1.0


class Sink(Protocol):
    async def write(self, event: RawEvent) -> None: ...


async def collect(stream: AsyncIterator[RawEvent], sink: Sink) -> int:
    """Drain a websocket stream into a durable sink with backpressure.

    Returns the number of events persisted. Reconnect/retry logic and the
    actual exchange wiring live in the private source.
    """
    count = 0
    async for event in stream:
        await sink.write(event)
        count += 1
    return count


def net_return(gross: float, costs: CostAssumptions, taker: bool = True) -> float:
    """Apply fees + slippage so a label reflects *realised* outcome, not raw price."""
    fee = costs.taker_fee if taker else costs.maker_fee
    return gross - 2 * fee - costs.slippage_bps / 10_000


if __name__ == "__main__":
    # Smoke-test the cost adjustment with a synthetic move.
    print(net_return(0.0030, CostAssumptions()))
    asyncio.get_event_loop  # referenced to show the async entry point
