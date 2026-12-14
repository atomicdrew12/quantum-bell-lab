from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler

# Two qubits: put qubit 0 in superposition, then entangle it with qubit 1
qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)
qc.measure_all()

print(qc.draw())

# Run 1000 shots on a free simulator built into Qiskit
sampler = StatevectorSampler()
result = sampler.run([qc], shots=1000).result()
counts = result[0].data.meas.get_counts()
print("Results:", counts)
