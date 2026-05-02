from PyQt6.QtWidgets import *
import sys
from Voting import *
from Project1 import *
def main():
    application =QApplication([])
    window = Votes()
    window.show()
    sys.exit(application.exec())

if __name__ =="__main__":
    main()