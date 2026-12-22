import numpy as np

def make_schedule(kind, n_blocks, block_len, A, B, rng):
    if n_blocks <= 0 or block_len <= 0:
        raise ValueError("n_blocks and block_len must be positive.")

    if A == B:
        raise ValueError("A and B must be different protocols.")

    if kind in ["blocked", "randomized_blocks"] and n_blocks % 2 != 0:
        raise ValueError("n_blocks must be even for this schedule.")
    protocol_per_session = []
    block_index = []
    if kind == "blocked":
        for block in range(n_blocks):
            if block < n_blocks // 2:
                protocol = A
            else:
                protocol = B
            for session in range(block_len):
                protocol_per_session.append(protocol)
                block_index.append(block)
    elif kind == "randomized_blocks":
        for pair in range(n_blocks // 2):
            if rng.random() < 0.5:
                protocols = [A, B]
            else:
                protocols = [B, A]
            for protocol in protocols:
                block = len(block_index) // block_len
                for session in range(block_len):
                    protocol_per_session.append(protocol)
                    block_index.append(block)
    elif kind == "interleaved":
        for session in range(n_blocks * block_len):
            if rng.random() < 0.5:
                protocol = A
            else:
                protocol = B
            protocol_per_session.append(protocol)
            block_index.append(session // block_len)
    else:
        raise ValueError(
            "kind must be 'blocked', 'randomized_blocks', or 'interleaved'."
        )
    return protocol_per_session, block_index


if __name__ == "__main__":
    rng = np.random.default_rng(42)
    n_blocks = 8
    block_len = 3
    A = "attempt_first"
    B = "ai_first"
    schedule_types = [
        "blocked",
        "randomized_blocks",
        "interleaved"
    ]
    for kind in schedule_types:
        protocol_per_session, block_index = make_schedule(
            kind=kind,
            n_blocks=n_blocks,
            block_len=block_len,
            A=A,
            B=B,
            rng=rng
        )
        print("\nSchedule:", kind)
        print("Protocols:", protocol_per_session)
        print("Block indices:", block_index)
