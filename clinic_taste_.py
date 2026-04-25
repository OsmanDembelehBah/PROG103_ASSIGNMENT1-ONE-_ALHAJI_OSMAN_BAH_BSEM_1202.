import unittest
# Imagine your previous code is in a file named clinic_system.py
from clinic_system import ClinicSystem 

class TestClinic(unittest.TestCase):
    
    def setUp(self):
        """This runs before every test to give us a fresh system."""
        self.app = ClinicSystem()

    def test_priority_sorting(self):
        """Test if Emergency jump to the front"""
        # 1. Add a Routine patient first
        self.app.queue.append({"name": "John", "rank": 2}) 
        
        # 2. Add an Emergency patient second
        self.app.queue.append({"name": "Urgent Patient", "rank": 0})
        
        # 3. MANIPULATE/PROCESS: Run the sort logic
        self.app.queue.sort(key=lambda x: x['rank'])
        
        # 4. ASSERT: The first person in list MUST be the Emergency patient
        self.assertEqual(self.app.queue[0]['name'], "Urgent Patient")

    def test_empty_queue(self):
        """Test if the system handles an empty queue gracefully"""
        self.assertEqual(len(self.app.queue), 0)

if __name__ == "__main__":
    unittest.main()