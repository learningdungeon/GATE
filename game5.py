import random
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

def run_ion_engine(num_ions, target_state, player_moves):
    """The Quantum Engine: Processes laser pulses on the ion chain."""
    qc = QuantumCircuit(num_ions)
    
    # 1. INITIALIZATION: Superposition state
    qc.h(range(num_ions))
    qc.barrier()
    
    # 2. ORACLE: User-defined 'Sandwich' logic
    for move in player_moves:
        if move.startswith('X'):
            idx = int(move[1:])
            qc.x(idx)
        
        if move == 'LOCK':
            # Adaptive Lock for Trapped Ion architecture
            if num_ions == 2:
                qc.cz(0, 1)
            elif num_ions == 3:
                qc.ccz(0, 1, 2)
            else: # Scales for 4 ions
                qc.h(num_ions-1)
                qc.mcx(list(range(num_ions-1)), num_ions-1)
                qc.h(num_ions-1)
    qc.barrier()
    
    # 3. THE UNIVERSAL DIFFUSER
    qc.h(range(num_ions))
    qc.x(range(num_ions))
    qc.h(num_ions-1)
    qc.mcx(list(range(num_ions-1)), num_ions-1)
    qc.h(num_ions-1)
    qc.x(range(num_ions))
    qc.h(range(num_ions))
    
    # 4. DATA EXTRACTION
    state = Statevector.from_instruction(qc)
    probs = state.probabilities_dict()
    # Correct for Qiskit's Little Endian to match human binary reading
    win_prob = probs.get(target_state[::-1], 0) 
    return win_prob, probs

def display_trap_visual(num_ions, player_moves):
    """Tactile visualization of ions in the vacuum chamber."""
    print("\n--- ❄️  VACUUM CHAMBER: ION CHAIN STATUS ---")
    ions = []
    for i in range(num_ions):
        # Determine if the ion is in ground |0> or excited |1> based on moves
        x_count = sum(1 for move in player_moves if move == f"X{i}")
        state = "|1>" if x_count % 2 != 0 else "|0>"
        ions.append(f"( Ion_{i}:{state} )")
    
    print("  " + " <--> ".join(ions))
    print("--------------------------------------------")

def start_game():
    current_ions = 2
    max_ions = 4
    mission_number = 1
    
    print("==============================================")
    print("⚛️  OPEN QUANTUM DESIGN: TRAPPED ION MAZE  ⚛️")
    print("==============================================")
    print("Mission: Manipulate the ion chain to isolate")
    print("the specific target state using laser pulses.")

    while current_ions <= max_ions:
        # Generate target and set research-based thresholds
        target = format(random.randint(0, (2**current_ions) - 1), f'0{current_ions}b')
        threshold = 0.95 if current_ions == 2 else 0.75 if current_ions == 3 else 0.45
        
        allowed_gates = [f"X{i}" for i in range(current_ions)] + ["LOCK"]
        navigation = ["RUN", "CLEAR", "EXIT"]
        
        print(f"\n🚀 MISSION STAGE: {mission_number}")
        print(f"🎯 TARGET STATE: |{target}> (Using {current_ions} Ions)")
        print(f"TOOLKIT: {', '.join(allowed_gates)}")

        moves = []
        while True:
            display_trap_visual(current_ions, moves)
            user_input = input(f"ION_CONTROL (Mission {mission_number}) > ").strip().upper()
            
            # --- QUALITY CHECK: INPUT VALIDATION ---
            if not user_input:
                continue

            if user_input == 'EXIT':
                print("Exiting Vacuum Control. Goodbye!")
                return

            if user_input == 'CLEAR':
                moves = []
                print("\n🧹 RESET: Ion chain returned to Ground State.")
                continue

            if user_input == 'RUN':
                if not moves:
                    print("\n⚠️  ERROR: No laser pulses programmed.")
                    continue
                
                win_prob, probs = run_ion_engine(current_ions, target, moves)
                
                print("\n📡 READOUT (Probability Map):")
                for s, p in sorted(probs.items()):
                    bar = "█" * int(p * 30)
                    print(f" |{s[::-1]}>: {p*100:5.1f}% {bar}")

                if win_prob >= threshold:
                    print(f"\n✨ SUCCESS! Mission {mission_number} Complete.")
                    print(f"Target |{target}> reached with {win_prob*100:.1f}% probability.")
                    current_ions += 1
                    mission_number += 1
                    break
                else:
                    print(f"\n❌ FAILURE: Probability too low ({win_prob*100:.1f}%).")
                    print("Check your 'X-Gate Sandwich' addressing logic.")
            
            elif user_input in allowed_gates:
                moves.append(user_input)
                print(f"✅ PULSE CONFIRMED: {user_input}")
            
            else:
                print(f"\n🚫 INVALID COMMAND: '{user_input}'")
                print(f"Allowed commands for this stage: {', '.join(allowed_gates)} or {', '.join(navigation)}")

    print("\n🏆 BOUNTY ACHIEVED! You have mastered the Trapped Ion Maze.")

if __name__ == "__main__":
    start_game()