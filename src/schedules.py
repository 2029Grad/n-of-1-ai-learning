"""Protocol schedules for single-learner experiments."""

import numpy as np


def make_schedule(kind, n_blocks, block_len, A, B, rng):
    """Build a session-level protocol schedule and its block indices.

    kind: Schedule design: "blocked", "randomized_blocks", or "interleaved".
    n_blocks: Number of blocks in the course. Blocked and randomized-block
        designs require an even number so A and B can be balanced.
    block_len: Number of sessions in each block.
    A: Name of the first protocol, such as "attempt_first".
    B: Name of the second protocol, such as "ai_first".
    rng: NumPy random generator used for randomization. Pass
        np.random.default_rng(seed) for reproducible schedules.

    Returns:
        (protocol_per_session, block_index), both lists of length
        n_blocks * block_len. block_index contains 0-based block numbers.
    """
    if n_blocks <= 0 or block_len <= 0:
        raise ValueError("n_blocks and block_len must be positive")
    if kind in ("blocked", "randomized_blocks") and n_blocks % 2 != 0:
        raise ValueError("blocked designs require an even n_blocks")

    protocol_per_session = []

    if kind == "blocked":
        for block in range(n_blocks):
            protocol = A if block < n_blocks // 2 else B
            protocol_per_session.extend([protocol] * block_len)

    elif kind == "randomized_blocks":
        for _ in range(0, n_blocks, 2):
            if rng.random() < 0.5:
                pair = (A, B)
            else:
                pair = (B, A)
            for protocol in pair:
                protocol_per_session.extend([protocol] * block_len)

    elif kind == "interleaved":
        for _ in range(n_blocks * block_len):
            protocol = A if rng.random() < 0.5 else B
            protocol_per_session.append(protocol)

    else:
        raise ValueError(
            "kind must be 'blocked', 'randomized_blocks', or 'interleaved'"
        )

    block_index = [
        session // block_len
        for session in range(n_blocks * block_len)
    ]

    return protocol_per_session, block_index


if __name__ == "__main__":
    rng = np.random.default_rng(42)
    for kind in ("blocked", "randomized_blocks", "interleaved"):
        protocols, blocks = make_schedule(
            kind=kind,
            n_blocks=8,
            block_len=3,
            A="A",
            B="B",
            rng=rng,
        )
        print(kind + ":", "".join(protocols))
        print("blocks:", blocks)
