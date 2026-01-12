G_admin = {"sam": 1111, "mob": 2222} 
N_admin = {"mox": 333, "nat": 9999, "root": 8989} 
 
Gate = { 
    "R1": { 
        "capacity": 100, 
        "water_level": 80, 
        "state": "close", 
        "below_gates": ["R2"], 
        "gate_admin": ["mox", "nat"] 
    }, 
    "R2": { 
        "capacity": 100, 
        "water_level": 50, 
        "state": "close", 
        "below_gates": [], 
        "gate_admin": ["root", "nat"] 
    } 
} 
 
def Add_G_admin(G_admin): 
    username = input("Enter new G_admin username: ") 
    password = int(input("Enter new G_admin password: ")) 
    G_admin[username] = password 
    print(f"G_admin '{username}' added successfully.") 
 
def Add_N_admin(N_admin, Gate): 
    username = input("Enter new N_admin username: ") 
    password = int(input("Enter new N_admin password: ")) 
    N_admin[username] = password 
    gates_input = input("Enter gate(s) this N_admin will manage (comma-separated): ") 
    gates_list = [g.strip() for g in gates_input.split(",")] 
    for gate in gates_list: 
        if gate in Gate: 
            if username not in Gate[gate]["gate_admin"]: 
                Gate[gate]["gate_admin"].append(username) 
                print(f"Added '{username}' to gate '{gate}'.") 
            else: 
                print(f"'{username}' is already an admin of gate '{gate}'.") 
        else: 
            print(f"Gate '{gate}' does not exist.") 
    print(f"N_admin '{username}' added successfully.") 
 
def Delete_admin(G_admin, N_admin, Gate): 
    username = input("Enter admin username to delete: ") 
    if username in G_admin: 
        del G_admin[username] 
        print(f"G_admin '{username}' deleted.") 
    elif username in N_admin: 
        del N_admin[username] 
        for gate in Gate.values(): 
            if username in gate["gate_admin"]: 
                gate["gate_admin"].remove(username) 
        print(f"N_admin '{username}' deleted.") 
    else: 
        print("Admin not found.") 
 
def Show_all_admins(G_admin, N_admin): 
    print("\nG_admins:", G_admin) 
    print("N_admins:", N_admin) 
 
def grid_admin_menu(G_admin, N_admin): 
    while True: 
        print("\nGrid Admin Menu:\n1. Add G_admin\n2. Add N_admin\n3. Delete\n4. Show all admins\n5. Back") 
        choice = input("Enter your choice: ") 
        if choice == '1': 

            Add_G_admin(G_admin) 
        elif choice == '2': 
            Add_N_admin(N_admin, Gate) 
        elif choice == '3': 
            Delete_admin(G_admin, N_admin, Gate) 
        elif choice == '4': 
            Show_all_admins(G_admin, N_admin) 
        elif choice == '5': 
            break 
        else: 
            print("Invalid choice.") 
 
def auto_gate_control(Gate, gate_name, released_water): 
    if gate_name not in Gate: 
        print(f"Gate {gate_name} not found.") 
        return 
    gate_data = Gate[gate_name] 
    capacity = gate_data["capacity"] 
    current_level = gate_data["water_level"] 
    new_level = current_level + released_water 
    Gate[gate_name]["water_level"] = min(new_level, capacity) 
    percentage = (Gate[gate_name]["water_level"] / capacity) * 100 
    if percentage < 50: 
        Gate[gate_name]["state"] = "close" 
    elif percentage < 80: 
        Gate[gate_name]["state"] = "partially open" 
    else: 
        Gate[gate_name]["state"] = "open" 
    print(f"{gate_name}: {Gate[gate_name]['water_level']}/{capacity} ({Gate[gate_name]['state']})") 
    if new_level > capacity: 
        overflow = new_level - capacity 
        below_gates = gate_data.get("below_gates", []) 
        i = 0 
        while i < len(below_gates): 
            bg = below_gates[i] 
            distributed = overflow // len(below_gates) 
            print(f"Overflow {distributed} sent to {bg}") 
            auto_gate_control(Gate, bg, distributed) 
            i += 1 
        if not below_gates: 
            print(f"Overflow {overflow} from {gate_name} lost (no below gates)") 
 

 
def manual_gate_controle(): 
    while True: 
        print("\nAvailable gates:") 
        for gate_name in Gate.keys(): 
            print(f"- {gate_name}") 
        choices = input("Enter the Gate name (or 'back' to exit): ") 
        if choices.lower() == "back": 
            break 
        if choices in Gate: 
            gate_data = Gate[choices] 
            capacity = gate_data["capacity"] 
            level = gate_data["water_level"] 
            print(f"You selected gate: {choices}") 
            print("MENU:\n1. Insert Rainfall\n2. Show gate state & water level\n3. Change state\n4. Back") 
            gate_choice = input("Enter your choice: ") 
            if gate_choice == "1": 
                Rainfall = int(input("Enter the rainfall: ")) 
                new_level = level + Rainfall 
                if new_level > capacity: 
                    print("Dam state may change due to overflow") 
                    auto_gate_control(Gate, choices, Rainfall) 
                else: 
                    Gate[choices]["water_level"] = new_level 
                    print(f"New water level updated: {new_level}") 
            elif gate_choice == "2": 
                print(f"Gate {choices}: State={Gate[choices]['state']}, Water level={Gate[choices]['water_level']}/{capacity}") 
            elif gate_choice == "3": 
                print("1. Open\n2. Partially Open\n3. Close") 
                status_choice = input("Enter choice: ") 
                if status_choice == "1": 
                    Gate[choices]["state"] = "open" 
                elif status_choice == "2": 
                    Gate[choices]["state"] = "partially open" 
                elif status_choice == "3": 
                    Gate[choices]["state"] = "close" 
                else: 
                    print("Invalid choice") 
                print(f"Gate {choices} state changed to {Gate[choices]['state']}") 
            elif gate_choice == "4": 
                continue 
            else: 

 
                print("Invalid input.") 
        else: 
            print("Invalid gate name.") 
 
def login(): 
    username = input("Enter username: ") 
    password = int(input("Enter password: ")) 
    if username in G_admin and G_admin[username] == password: 
        print("Login successful! (G_admin privileges)") 
        globle_admin() 
    elif username in N_admin and N_admin[username] == password: 
        print("Login successful! (N_admin privileges)") 
        print("Your gates:") 
        user_gates = [g for g, d in Gate.items() if username in d.get("gate_admin", [])] 
        print(user_gates) 
        g_name = input("Enter the gate you have access to: ") 
        if g_name in user_gates: 
            print("You have access to this gate") 
            manual_gate_controle() 
        else: 
            print("You don't have access to this gate") 
    else: 
        print("Invalid username or password.") 
 
def globle_admin(): 
    while True: 
        print("\n1. Manual Gate Control\n2. Admin Control Center\n3. Logout") 
        g_ad_choice = input("Enter choice: ") 
        if g_ad_choice == '1': 
            manual_gate_controle() 
        elif g_ad_choice == '2': 
            grid_admin_menu(G_admin, N_admin) 
        elif g_ad_choice == '3': 
            break 
        else: 
            print("Invalid input.") 
 
def main_menu(): 
    while True: 
        print("\nMODE: \n1. Grid Control System\n2. Exit") 
        try: 
            mode = int(input("Enter mode number: ")) 
            if mode == 1: 

 
                login() 
            elif mode == 2: 
                print("Exiting program. Goodbye!") 
                break 
            else: 
                print("Invalid mode.") 
        except ValueError: 
            print("Please enter a valid number.") 
  
    main_menu()