import numpy as np
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.circuit import ParameterVector

def create_qaoa_circuit(n, edges, reps=1):
    gamma = ParameterVector("gamma", reps)
    beta = ParameterVector("beta", reps)

    qc = QuantumCircuit(n)

    # Initial superposition
    qc.h(range(n))

    for p in range(reps):
        # Cost layer
        for u, v, weight in edges:
            qc.rzz(2 * gamma[p] * weight, u, v)

        # Mixer layer
        for qubit in range(n):
            qc.rx(2 * beta[p], qubit)

    qc.measure_all()
    return qc

if __name__ == "__main__":
    edges = [(0, 1, 5), (0, 2, 2), (1, 3, 4), (2, 3, 3)]

    circuit = create_qaoa_circuit(4, edges)
    circuit = circuit.assign_parameters({
        "gamma[0]": 0.5,
        "beta[0]": 0.3
    })

    simulator = AerSimulator()
    result = simulator.run(circuit, shots=1024).result()
    counts = result.get_counts()

    print("QAOA measurement results:")
    print(counts)
