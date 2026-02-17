import threading
import time
import sys

class QuantumMasterQuiz:
    def __init__(self):
        self.user_answer = None
        self.score = 0
        self.total_questions = 10

    def get_input(self):
        # Non-blocking input to allow timer to run
        self.user_answer = sys.stdin.readline().strip().upper()

    def run(self):
        questions = [
            {
                "q": "1. Hilbert Space mein 'State' ko zahir karne ke liye kya entity use hoti hai?",
                "o": "A) Scalar   B) Vector   C) Point   D) Integer",
                "a": "B", "e": "Quantum states are represented as unit vectors in Hilbert Space."
            },
            {
                "q": "2. Agar ek system ki 3 qubits hain, to Hilbert Space ki dimensions kya hongi?",
                "o": "A) 3   B) 6   C) 8   D) 16",
                "a": "C", "e": "Dimension = 2^n. For 3 qubits, 2^3 = 8."
            },
            {
                "q": "3. Do states ke darmiyan 'Overlap' check karne ke liye kya use hota hai?",
                "o": "A) Dot Product   B) Cross Product   C) Inner Product   D) Addition",
                "a": "C", "e": "Inner Product <ψ|φ> measures the overlap or similarity."
            },
            {
                "q": "4. Agar Inner Product 0 ho, to states ko kya kehte hain?",
                "o": "A) Parallel   B) Orthogonal   C) Identical   D) Entangled",
                "a": "B", "e": "Zero inner product means the vectors are perpendicular (orthogonal)."
            },
            {
                "q": "5. Superposition kis mathematical rule ki wajah se mumkin hai?",
                "o": "A) Linearity   B) Gravity   C) Friction   D) Calculus",
                "a": "A", "e": "Linearity allows states to be added together to form new valid states."
            },
            {
                "q": "6. Qiskit ka 'QuantumCircuit' dar-asal Hilbert Space mein kya hai?",
                "o": "A) A map   B) A set of rotations   C) A storage box   D) A physical wire",
                "a": "B", "e": "Gates are unitary transformations that rotate the state vector."
            },
            {
                "q": "7. Hilbert Space mein Probability Amplitude ka nature kya hota hai?",
                "o": "A) Whole numbers   B) Complex numbers   C) Only negative   D) Zero",
                "a": "B", "e": "Amplitudes (α, β) are complex numbers where |α|² + |β|² = 1."
            },
            {
                "q": "8. Hilbert ne 'Infinite Dimensions' ka concept kab diya?",
                "o": "A) Before QM   B) After Qiskit   C) Last year   D) After 1950",
                "a": "A", "e": "He built the mathematical framework before Quantum Mechanics was fully born."
            },
            {
                "q": "9. Agar electron ke 100 possible states hon, to dimensions kitni hongi?",
                "o": "A) 3   B) 100   C) 2   D) 10^100",
                "a": "B", "e": "Dimensions in Hilbert Space equal the number of possible states."
            },
            {
                "q": "10. 'Arena' (Maidan) se kya murad hai?",
                "o": "A) A physical stadium   B) Mathematical framework of possibilities   C) A computer lab   D) A galaxy",
                "a": "B", "e": "Hilbert Space is the mathematical 'ground' where all quantum plays happen."
            }
        ]

        print("\n" + "="*50)
        print("🌌  WELCOME NOOR TO THE HILBERT SPACE ARENA  🌌")
        print("     (10 Questions - 30 Seconds Each)")
        print("="*50 + "\n")
        time.sleep(2)

        for i, q_set in enumerate(questions):
            self.user_answer = None
            print(f"\n[QUESTION {i+1}/10]")
            print(q_set["q"])
            print(q_set["o"])
            
            # Start timer thread
            thread = threading.Thread(target=self.get_input)
            thread.daemon = True
            thread.start()

            for remaining in range(30, 0, -1):
                if self.user_answer is not None:
                    break
                print(f"\r⏳ {remaining}s remaining... Choice: ", end="", flush=True)
                time.sleep(1)

            if self.user_answer == q_set["a"]:
                print(f"\n✅ SHABASH! Correct.")
                self.score += 1
            elif self.user_answer is None:
                print(f"\n💥 TIME UP! The state decohered.")
            else:
                print(f"\n❌ GALAT! The correct answer was {q_set['a']}.")
            
            print(f"💡 Logic: {q_set['e']}")
            print("-" * 30)
            time.sleep(2)

        print("\n" + "="*50)
        print(f"🏆 FINAL SCORE: {self.score}/{self.total_questions}")
        if self.score > 7:
            print("MashaAllah! You are a true Hilbert Space Navigator.")
        else:
            print("Good effort! Keep exploring the infinite dimensions.")
        print("="*50)

if __name__ == "__main__":
    quiz = QuantumMasterQuiz()
    quiz.run()