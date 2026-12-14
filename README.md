# Quantum Bell State Lab

My first quantum computing project: creating two entangled qubits (a Bell state) with Qiskit and running it on a free simulator.

## What it does
1. Puts qubit 0 into superposition with a Hadamard (H) gate, so it has a 50/50 chance of being 0 or 1.
2. Entangles qubit 1 with qubit 0 using a CNOT gate.
3. Measures both qubits 1,000 times.

## Results
Results: {'00': 509, '11': 491}

Each qubit on its own is random, but the two always match. I never got 01 or 10. That correlation is entanglement.

## Why it matters for security
Entanglement and superposition are the building blocks of algorithms like Shor's, which could one day break RSA and ECC encryption. That's why NIST published post-quantum cryptography standards (FIPS 203, 204, 205) and why organizations are planning PQC migrations now.

## Run it yourself
python3 -m venv .venv
source .venv/bin/activate
pip install qiskit
python bell.py

Built with Python 3.14 and Qiskit 2.6.3 on macOS.
