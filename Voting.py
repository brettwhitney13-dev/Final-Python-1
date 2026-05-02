from Project1 import *
from PyQt6.QtWidgets import *
import csv 

class Votes(QMainWindow, Ui_voting_system):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.vote_button.setEnabled(False)
        self.other_name.setEnabled(False)

        self.vote_button.clicked.connect(self.submit)

        self.id_line.textChanged.connect(self.validate_form)

        self.jane_button.toggled.connect(self.validate_form)

        self.jon_button.toggled.connect(self.validate_form)

        self.joe_button.toggled.connect(self.validate_form)

        self.other_button.toggled.connect(self.validate_form)
 


    def validate_form(self):
        id_text = self.id_line.text().strip()
        if not id_text.isdigit(): #sets to make sure the iD is only numbers
            QMessageBox.information(self, "Error", "Please only enter numbers!")
            return
        id_valid = len(id_text) >= 6 and len(id_text) <=10 # makes the length 6-10

        radios_valid = (
            self.jane_button.isChecked() or
            self.other_button.isChecked() or
            self.jon_button.isChecked() or
            self.joe_button.isChecked()
            )
        self.other_name.setEnabled(self.other_button.isChecked()) #makes Other enabled when its clicked

        other_text = self.other_name.text().strip()
        other_valid = len(other_text) >= 1

        if self.other_button.isChecked():
            self.vote_button.setEnabled(other_valid)
        else:
            self.vote_button.setEnabled(id_valid and radios_valid) #makes Vote valid and able to be clicked

    def submit(self):
         user_id =  self.id_line.text().strip()
         if not user_id.isdigit():
            QMessageBox.information(self, "Error", "Please only enter numbers!")
            return
         id_valid = len(user_id) >= 6 and len(user_id) <=10
         
         if self.jane_button.isChecked():
            status = 'Jane'
         elif self.jon_button.isChecked():
            status = "Jon"
         elif self.joe_button.isChecked():
            status = 'Joe'
         elif self.other_button.isChecked():
            status = self.other_name.text().strip().capitalize()



         if not (id_valid and status is not None):
            QMessageBox.warning(self, "Missing Information",
                            "Please fill out ID and select an option")
            return

         with open("votes.csv", "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([user_id, status])

         QMessageBox.information(self, "Saved", "Vote recorded!")
         