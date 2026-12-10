"""The states that an order moves through."""

from typing import Literal, TypeAlias, get_args

State: TypeAlias = Literal["new", "paid", "done"]  # noqa: UP040  # rs-exception: EX-1
STATES: tuple[State, ...] = get_args(State)


def next_state(state: State) -> State:
    """The state after `state`; the last state stays."""
    return STATES[min(STATES.index(state) + 1, len(STATES) - 1)]
