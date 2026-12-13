# Quantum Parallelism in Action: Evaluating $f(x) = 2x$ in a Single Unitary Operation

**Author:** Alok Singh Kataria  
**Repository:** [https://github.com/alokkataria101/quantum-parallelism-2x](https://github.com/alokkataria101/quantum-parallelism-2x)

## Overview & Objective
In classical computing, a function $f(x)$ accepts one definite input value per invocation and returns one output value; evaluating $f(x)$ across $2^n$ inputs requires $2^n$ sequential calls or $2^n$ hardware copies. 

In quantum computing, unitary linearity allows a single function evaluation $U_f$ to take an equal linear combination (superposition) of all $2^n$ basis inputs at once, producing an entangled joint state that holds **all** input–output pairs $(x, f(x))$ simultaneously in one pass:

$$U_f \left[ \frac{1}{\sqrt{2^n}}\sum_{x=0}^{2^n-1} \vert{}x\rangle \otimes \vert{}0\rangle \right] = \frac{1}{\sqrt{2^n}}\sum_{x=0}^{2^n-1} \vert{}x\rangle \vert{}2x\rangle$$

### Target Audience
* Software engineers and applied mathematicians transitioning from classical programming to quantum computing.
* Students and researchers seeking a clear, self-contained demonstration of quantum parallelism, CNOT entanglement, and Born-rule measurement readout without heavy physics prerequisites.

---

## Setup & Execution in a Virtual Environment

### 1. Clone the Repository
```bash
git clone [https://github.com/alokkataria101/quantum-parallelism-2x.git](https://github.com/alokkataria101/quantum-parallelism-2x.git)
cd quantum-parallelism-2x
```

### 2. Create and Activate a Python Virtual Environment
**macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows (PowerShell):**
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Run the Simulation
**Default Configuration (`input_qubits = 2`, `output_qubits = 3`, `shots = 1000`):**
```bash
python code.py
```

**Custom Register Sizes (e.g., 3 input qubits $x \in \{0..7\}$ and 4 output qubits $2x \in \{0..14\}$):**
```bash
python code.py --input-qubits 3 --output-qubits 4 --shots 2000
```

---

## Sample Output & Academic Interpretation

Running `python code.py` with default parameters prints the joint shot distribution and saves `quantum_parallelism_2x_shots.png`:

```text
Config: input_qubits=2, output_qubits=3, shots=1000
Joint Hilbert space size: 2^5 = 32 states
Active peaks observed: 4 (expected: 4)

  x=0 (00) -> f(x)=0 (000)  [joint: |00000>] : 228 shots
  x=1 (01) -> f(x)=2 (010)  [joint: |01001>] : 251 shots
  x=2 (10) -> f(x)=4 (100)  [joint: |10010>] : 253 shots
  x=3 (11) -> f(x)=6 (110)  [joint: |11011>] : 268 shots
```

### Key Takeaways
1. **All Inputs Evaluated in One Pass:** Out of $2^5 = 32$ possible 5-bit measurement outcomes, all four valid mappings $(0,0), (1,2), (2,4), (3,6)$ appear simultaneously with ~250 shots each (~25% probability), while all 28 inconsistent pairings receive **0 shots**.
2. **State Encoding vs. Readout Bottleneck:** While all $2^n$ values coexist in the quantum amplitudes after a single unitary pass, each projective measurement collapses the state onto one random pair $(x_k, 2x_k)$ per shot. Practical quantum algorithms (such as Deutsch–Jozsa, Bernstein–Vazirani, and Shor's period-finding) apply **quantum interference** prior to measurement to extract global properties of $f(x)$ without sampling every individual output.
