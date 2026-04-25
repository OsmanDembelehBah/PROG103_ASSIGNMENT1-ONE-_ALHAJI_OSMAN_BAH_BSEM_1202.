import os
import time
from datetime import datetime

class QuantumClinic:
    def __init__(self):
        self.queue = []
        self.history = []
        self.patient_id_seed = 2001
        self.clinic_name = "QUANTUM DIGITAL CLINIC"

    def clear(self):
        # Professional clear screen for Parrot OS/Linux
        os.system('clear' if os.name != 'nt' else 'cls')

    def draw_line(self, char="="):
        print(char * 75)

    def draw_header(self, title):
        self.clear()
        self.draw_line("╔")
        print(f"║ {self.clinic_name:^71} ║")
        print(f"║ {title:^71} ║")
        print(f"║ {datetime.now().strftime('%Y-%m-%d %H:%M:%S'):^71} ║")
        self.draw_line("╚")
        print()

    def add_patient(self):
        self.draw_header("PATIENT REGISTRATION")
        try:
            name = input("Enter Patient Full Name  : ").strip().title()
            age = input("Enter Patient Age        : ")
            
            print("\nPRIORITY CATEGORIES:")
            print("  [1] CRITICAL (Immediate Action)")
            print("  [2] URGENT   (High Priority)")
            print("  [3] ROUTINE  (Standard)")
            
            choice = input("\nSelect Priority [1-3]: ")
            
            mapping = {
                "1": ("CRITICAL", 0),
                "2": ("URGENT", 1),
                "3": ("ROUTINE", 2)
            }
            
            status, rank = mapping.get(choice, ("ROUTINE", 2))

            patient = {
                "id": self.patient_id_seed,
                "name": name,
                "age": age,
                "status": status,
                "rank": rank,
                "arrival": datetime.now().strftime("%H:%M")
            }

            self.queue.append(patient)
            # Re-sort queue every time so Critical always stays at index 0
            self.queue.sort(key=lambda x: x['rank'])
            
            self.patient_id_seed += 1
            print(f"\n[SUCCESS] {name} registered successfully. ID: {patient['id']}")
            time.sleep(1.5)
        except Exception as e:
            print(f"\n[ERROR] Registration failed: {e}")
            time.sleep(2)

    def display_table(self, data_list, title="ACTIVE QUEUE"):
        self.draw_header(title)
        # Fixed-width table headers
        header = f"║ {'ID':<6} ║ {'PATIENT NAME':<25} ║ {'AGE':<5} ║ {'STATUS':<12} ║ {'TIME':<8} ║"
        print("╔" + "═"*8 + "╦" + "═"*27 + "╦" + "═"*7 + "╦" + "═"*14 + "╦" + "═"*10 + "╗")
        print(header)
        print("╠" + "═"*8 + "╬" + "═"*27 + "╬" + "═"*7 + "╬" + "═"*14 + "╬" + "═"*10 + "╣")

        if not data_list:
            print(f"║ {'NO RECORDS FOUND':^71} ║")
        else:
            for p in data_list:
                print(f"║ {p['id']:<6} ║ {p['name']:<25} ║ {p['age']:<5} ║ {p['status']:<12} ║ {p['arrival']:<8} ║")

        print("╚" + "═"*8 + "╩" + "═"*27 + "╩" + "═"*7 + "╩" + "═"*14 + "╩" + "═"*10 + "╝")
        input("\nPress [ENTER] to return to menu...")

    def serve_patient(self):
        self.draw_header("PATIENT CONSULTATION")
        if not self.queue:
            print("\n[!] The queue is currently empty.")
            time.sleep(2)
            return

        next_patient = self.queue.pop(0)
        self.history.append(next_patient)
        
        print(f"\n>>> CALLING: {next_patient['name']} (ID: {next_patient['id']})")
        print(">>> STATUS :", next_patient['status'])
        print("\nProcessing check-in...")
        for i in range(5):
            print("■", end=" ", flush=True)
            time.sleep(0.3)
        print("\n\n[DONE] Patient has been moved to consultation.")
        time.sleep(2)

    def search_patient(self):
        self.draw_header("SEARCH RECORDS")
        query = input("Enter Name or ID to search: ").lower()
        results = [p for p in self.queue if query in str(p['id']) or query in p['name'].lower()]
        self.display_table(results, title=f"SEARCH RESULTS FOR: {query}")

    def main_menu(self):
        while True:
            self.draw_header("MAIN CONTROL INTERFACE")
            print(f" [1] Register New Patient")
            print(f" [2] View Active Queue ({len(self.queue)})")
            print(f" [3] Serve Next Patient")
            print(f" [4] Search Patient")
            print(f" [5] View Treatment History ({len(self.history)})")
            print(f" [6] System Shutdown")
            print("\n" + "═"*75)
            
            choice = input("Select Operation >> ")

            if choice == "1": self.add_patient()
            elif choice == "2": self.display_table(self.queue, "LIVE PATIENT QUEUE")
            elif choice == "3": self.serve_patient()
            elif choice == "4": self.search_patient()
            elif choice == "5": self.display_table(self.history, "TREATMENT HISTORY")
            elif choice == "6":
                print("\nFinalizing logs... System Offline.")
                break
            else:
                print("\n[!] Invalid Selection.")
                time.sleep(1)

if __name__ == "__main__":
    app = QuantumClinic()
    app.main_menu()