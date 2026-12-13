"""
Quantum Parallelism Demonstration: Evaluating f(x) = 2x Across All Inputs in One Pass
====================================================================================
Repository: https://github.com/alokkataria101/quantum-parallelism-2x

Configurable Qiskit simulation showing how a linear combination (superposition)
of n-qubit inputs x in {0, ..., 2^n - 1} evaluates f(x) = 2x simultaneously across
all inputs in a single unitary oracle call.

Defaults:
  - input_qubits  = 2  (x in {0, 1, 2, 3})
  - output_qubits = 3  (f(x) = 2x in {0, 2, 4, 6}, max 6 = 110_2)
  - shots         = 1000
"""

import argparse
import matplotlib.pyplot as plt
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from qiskit.primitives import StatevectorSampler


def run_quantum_parallelism_2x(
    input_qubits: int = 2,
    output_qubits: int = 3,
    shots: int = 1000,
    save_plot: str = "quantum_parallelism_2x_shots.png",
):
    if input_qubits < 1:
        raise ValueError("input_qubits must be >= 1.")
    if output_qubits < input_qubits + 1:
        raise ValueError(
            f"output_qubits ({output_qubits}) must be >= input_qubits + 1 ({input_qubits + 1}) "
            f"to represent max f(x) = {2 * (2**input_qubits - 1)}."
        )

    # 1. Initialize input register |x> and output register |y>
    qx = QuantumRegister(input_qubits, name="x")
    qy = QuantumRegister(output_qubits, name="y")
    cx = ClassicalRegister(input_qubits, name="cx")
    cy = ClassicalRegister(output_qubits, name="cy")
    qc = QuantumCircuit(qx, qy, cx, cy)

    # 2. Create equal linear combination (superposition) of all 2^n inputs
    for i in range(input_qubits):
        qc.h(qx[i])
    qc.barrier()

    # 3. Single-pass oracle U_f: f(x) = 2x (binary left-shift by 1 bit)
    # qy[0] remains |0> because 2x is always even.
    for i in range(input_qubits):
        qc.cx(qx[i], qy[i + 1])
    qc.barrier()

    # 4. Measure both registers jointly
    qc.measure(qx, cx)
    qc.measure(qy, cy)

    # 5. Simulate using Qiskit's StatevectorSampler
    sampler = StatevectorSampler()
    result = sampler.run([qc], shots=shots).result()[0]
    bitstrings_x = result.data.cx.get_bitstrings()
    bitstrings_y = result.data.cy.get_bitstrings()

    # Aggregate counts across all 2^(input_qubits + output_qubits) joint basis states
    total_qubits = input_qubits + output_qubits
    total_states = 2 ** total_qubits
    all_states = [f"{k:0{total_qubits}b}" for k in range(total_states)]
    state_counts = {s: 0 for s in all_states}
    pair_summary = {}

    for bx, by in zip(bitstrings_x, bitstrings_y):
        joint_bits = f"{by}{bx}"
        state_counts[joint_bits] += 1
        label = f"x={int(bx, 2)} ({bx}) -> f(x)={int(by, 2)} ({by})  [joint: |{joint_bits}>]"
        pair_summary[label] = pair_summary.get(label, 0) + 1

    print(f"Config: input_qubits={input_qubits}, output_qubits={output_qubits}, shots={shots}")
    print(f"Joint Hilbert space size: 2^{total_qubits} = {total_states} states")
    print(f"Active peaks observed: {len(pair_summary)} (expected: {2**input_qubits})\n")
    for line in sorted(pair_summary):
        print(f"  {line} : {pair_summary[line]} shots")

    # 6. Plot shot distribution across all 2^(n + m) basis states
    counts_list = [state_counts[s] for s in all_states]
    colors = ["#1f4e78" if c > 0 else "#d9d9d9" for c in counts_list]

    fig, ax = plt.subplots(figsize=(max(10.5, total_states * 0.34), 4.4), dpi=150)
    ax.bar(range(total_states), counts_list, color=colors, edgecolor="black", linewidth=0.6)
    ax.set_title(
        f"{shots:,}-Shot Measurement Distribution Across All $2^{{{total_qubits}}} = {total_states}$ Joint States $|y\\rangle|x\\rangle$",
        fontsize=11.5,
        fontweight="bold",
        pad=12,
    )
    ax.set_xlabel(f"{total_qubits}-Bit Joint Outcome |y x>", fontsize=9.5)
    ax.set_ylabel("Measurement Counts (Shots)", fontsize=9.5)
    ax.set_xticks(range(total_states))
    ax.set_xticklabels(all_states, rotation=65, fontsize=8, family="monospace")
    ax.set_ylim(0, max(counts_list) * 1.25)
    ax.grid(axis="y", linestyle="--", alpha=0.4)

    for s, c in state_counts.items():
        if c > 0:
            idx = int(s, 2)
            ax.annotate(
                f"x={int(s[output_qubits:], 2)}, f(x)={int(s[:output_qubits], 2)}\n({c} shots)",
                xy=(idx, c),
                xytext=(idx, c + max(counts_list) * 0.04),
                ha="center",
                va="bottom",
                fontsize=8,
                fontweight="bold",
                color="#103c66",
            )

    plt.tight_layout()
    plt.savefig(save_plot)
    print(f"\nSaved plot to {save_plot}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Quantum Parallelism Demo for f(x) = 2x")
    parser.add_argument("--input-qubits", type=int, default=2, help="Input register qubits (default: 2)")
    parser.add_argument("--output-qubits", type=int, default=3, help="Output register qubits (default: 3)")
    parser.add_argument("--shots", type=int, default=1000, help="Number of measurement shots (default: 1000)")
    parser.add_argument("--save-plot", type=str, default="quantum_parallelism_2x_shots.png", help="Output PNG filename")
    args = parser.parse_args()

    run_quantum_parallelism_2x(
        input_qubits=args.input_qubits,
        output_qubits=args.output_qubits,
        shots=args.shots,
        save_plot=args.save_plot,
    )
