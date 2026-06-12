import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

from medical_store_inventory.app import main

if __name__ == "__main__":
    app = main()
    app.main_loop()
