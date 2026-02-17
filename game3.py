import random
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

def run_quantum_engine(qubits, target_room, player_moves):
    """Core engine for Grover's Algorithm logic."""
    qc = QuantumCircuit(qubits)
    
    # 1. INITIAL SUPERPOSITION
    qc.h(range(qubits))
    qc.barrier()
    
    # 2. THE ORACLE (Player's Gates)
    for gate in player_moves:
        if gate.startswith('X'):
            try:
                idx = int(gate[1:])
                if idx < qubits: qc.x(idx)
            except: pass
        
        if gate == 'LOCK':
            if qubits == 2:
                qc.cz(0, 1)
            elif qubits == 3:
                qc.ccz(0, 1, 2)
            elif qubits >= 4:
                # Multi-controlled Z
                qc.h(qubits-1)
                qc.mcx(list(range(qubits-1)), qubits-1)
                qc.h(qubits-1)
    qc.barrier()
    
    # 3. THE DIFFUSER (Amplification)
    qc.h(range(qubits))
    qc.x(range(qubits))
    qc.h(qubits-1)
    qc.mcx(list(range(qubits-1)), qubits-1)
    qc.h(qubits-1)
    qc.x(range(qubits))
    qc.h(range(qubits))
    
    # 4. MEASUREMENT
    state = Statevector.from_instruction(qc)
    probs = state.probabilities_dict()
    # Handle Qiskit Little Endian (q2 q1 q0)
    win_prob = probs.get(target_room[::-1], 0) 
    return win_prob, probs

def display_radar(probs):
    """Text-based visualization of the quantum states."""
    print("\n--- 🛰️ QUANTUM RADAR (Probability Map) ---")
    for state in sorted(probs.keys()):
        # Present string in the same way the user sees the target
        user_friendly_state = state[::-1]
        percentage = probs[state] * 100
        bar = "█" * int(percentage / 2)
        print(f"Room {user_friendly_state}: {percentage:5.1f}% | {bar}")
    print("------------------------------------------\n")

def start_game():
    current_stage = 2  # Starting Qubits
    max_stage = 4
    
    print("🌌 WELCOME TO THE PROGRESSIVE QUANTUM MAZE 🌌")
    print("Developed for learners to master the 'X-Gate Sandwich'.")

    while current_stage <= max_stage:
        # Generate random target string
        target_int = random.randint(0, (2**current_stage) - 1)
        target = format(target_int, f'0{current_stage}b')
        
        # Determine the maximum theoretical probability for 1 iteration
        # 2-qubits = 100%, 3-qubits = 78.1%, 4-qubits = 47.3%
        threshold = 0.95 if current_stage == 2 else 0.75 if current_stage == 3 else 0.45

        print(f"\n🚀 MISSION: STAGE {current_stage-1} ({current_stage} Qubits)")
        print(f"🎯 TARGET ROOM: {target}")
        print(f"COMMANDS: X0-X{current_stage-1}, LOCK, RUN, CLEAR, EXIT")
        
        moves = []
        while True:
            action = input(f"Qubits:{current_stage} | Moves:{moves} > ").strip().upper()
            
            if action == 'EXIT': 
                print("Exiting Maze... Goodbye!")
                return
            if action == 'CLEAR':
                moves = []
                print("Sequence cleared.")
                continue
            if action == 'RUN':
                win_prob, all_probs = run_quantum_engine(current_stage, target, moves)
                display_radar(all_probs)
                
                if win_prob >= threshold:
                    print(f"✨ SUCCESS! You've correctly marked Room {target}.")
                    print(f"Probability {win_prob:.1%} meets the quantum threshold.")
                    current_stage += 1
                    break
                else:
                    print(f"❌ SIGNAL WEAK ({win_prob:.1%}).")
                    print("Check your X-gate sandwich! Remember: Flip the 0s to 1s.")
            else:
                moves.append(action)

    print("\n🏆 MISSION ACCOMPLISHED!")
    print("You have successfully navigated through 2, 3, and 4-qubit quantum mazes.")

if __name__ == "__main__":
    start_game()