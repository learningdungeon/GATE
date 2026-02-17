import threading
import time
import sys

class QuantumMasterQuiz:
    def __init__(self):
        self.user_answer = None
        self.score = 0
        self.total_questions = 10

    def get_input(self):
        # Captures input from the terminal/console
        self.user_answer = sys.stdin.readline().strip().upper()

    def run(self):
        questions = [
            {
                "q": "1. In Hilbert Space, how is a quantum 'State' mathematically represented?",
                "o": "A) A Scalar Point   B) A Unit Vector   C) A 3D Coordinate   D) A String",
                "a": "B", "e": "Quantum states are vectors with a magnitude of 1 in a complex vector space."
            },
            {
                "q": "2. If a system consists of n-qubits, what is the dimensionality of its Hilbert Space?",
                "o": "A) n   B) 2n   C) 2^n   D) n^2",
                "a": "C", "e": "The state space grows exponentially. For n qubits, the dimension is 2^n."
            },
            {
                "q": "3. Which operation measures the 'overlap' (similarity) between two states |ψ⟩ and |φ⟩?",
                "o": "A) Cross Product   B) Vector Addition   C) Inner Product   D) Division",
                "a": "C", "e": "The inner product <ψ|φ> determines how much one state is 'contained' in another."
            },
            {
                "q": "4. What does it mean if the inner product of two states is exactly 0?",
                "o": "A) They are identical   B) They are orthogonal   C) They are entangled   D) They are the same",
                "a": "B", "e": "Orthogonal states have zero overlap and are perfectly distinguishable."
            },
            {
                "q": "5. Which mathematical principle allows us to form the state: |ψ⟩ = α|0⟩ + β|1⟩?",
                "o": "A) Linearity   B) Gravity   C) Static Equilibrium   D) Normalization",
                "a": "A", "e": "Linearity allows the superposition of basis states to form a new valid state."
            },
            {
                "q": "6. In Qiskit, applying a Gate (like H or X) is mathematically equivalent to what in Hilbert Space?",
                "o": "A) Stretching the space   B) Rotating the state vector   C) Deleting the vector   D) Cooling the qubit",
                "a": "B", "e": "Quantum gates are unitary operators that rotate vectors while preserving their length."
            },
            {
                "q": "7. What are the coefficients α and β in a superposition called?",
                "o": "A) Probability Amplitudes   B) Physical Weights   C) Error Rates   D) Qubit Lengths",
                "a": "A", "e": "These are complex numbers whose squared magnitudes represent probabilities."
            },
            {
                "q": "8. Why was the world 'not ready' for Hilbert's Infinite Dimensions in the early 20th century?",
                "o": "A) Lack of computers   B) QM hadn't been discovered   C) Math was illegal   D) Too many variables",
                "a": "B", "e": "Hilbert created the math for 'possibility' before the physics of QM were established."
            },
            {
                "q": "9. If an electron has 10 possible energy levels, what is the dimension of that Hilbert Space?",
                "o": "A) 2   B) 3   C) 10   D) 100",
                "a": "C", "e": "The dimension is equal to the number of mutually exclusive possible states."
            },
            {
                "q": "10. Why is Hilbert Space considered an 'Arena'?",
                "o": "A) It is a physical lab   B) It is where all state possibilities exist   C) It is a Qiskit backend   D) It is a 3D box",
                "a": "B", "e": "It is the abstract mathematical framework where all quantum evolution occurs."
            }
        ]

        print("\n" + "="*60)
        print("🌌  WELCOME NOOR TO THE HILBERT SPACE ARENA  🌌")
        print("     (10 Questions - 30 Seconds per State Transition)")
        print("="*60 + "\n")
        time.sleep(1)

        for i, q_set in enumerate(questions):
            self.user_answer = None
            print(f"\n[PHASE {i+1}/10]")
            print(q_set["q"])
            print(q_set["o"])
            
            # Non-blocking input thread
            thread = threading.Thread(target=self.get_input)
            thread.daemon = True
            thread.start()

            for remaining in range(30, 0, -1):
                if self.user_answer is not None:
                    break
                print(f"\r⏳ Coherence Time remaining: {remaining}s - Select (A/B/C/D): ", end="", flush=True)
                time.sleep(1)

            if self.user_answer == q_set["a"]:
                print(f"\n✨ CORRECT! State stabilized.")
                self.score += 1
            elif self.user_answer is None:
                print(f"\n💥 DECOHERENCE! Time ran out.")
            else:
                print(f"\n❌ INTERFERENCE! The correct state was {q_set['a']}.")
            
            print(f"📘 TECHNICAL NOTE: {q_set['e']}")
            print("-" * 45)
            time.sleep(2)

        print("\n" + "="*60)
        print(f"🏆 FINAL QUANTUM SCORE: {self.score}/{self.total_questions}")
        if self.score >= 8:
            print("Excellent! Your understanding of Hilbert Space is mathematically sound.")
        else:
            print("Good effort. Continue exploring the vastness of quantum states.")
        print("="*60)

if __name__ == "__main__":
    quiz = QuantumMasterQuiz()
    quiz.run()