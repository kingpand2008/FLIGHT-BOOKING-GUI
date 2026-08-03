""""
import mysql.connector as mysql


mycon=mysql.connect(host="localhost",user="root",password="sarvesh@2008",database="flight")
cursor=mycon.cursor()
#PASSENGER ADD
name=input("enter your  name")
age=input("enter your age")
addval1=(name,age)
add_passenger="insert into passenger values(%s,%s)"
cursor.executemany(add_passenger,addval1)

#FLIGHT ADD
fno=input("Enter Flight No:")
fname=input("Enter Flight Name:")
capacity=int(input("Enter Flight Capacity:"))
dep=input("Enter Flight Dep:")
arrival=input("Enter Flight Arrival:")
price=input("Enter Flight Price:")
addval=(fno,fname,capacity,dep,arrival,price)
add_flight="insert into flight values(%s,%s,%s,%s,%s,%s)"
cursor.execute(add_flight,addval)
mycon.commit()
"""
import sys
from PyQt5.QtGui import QFont
from PyQt5.QtGui import QIcon
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit,
    QPushButton, QVBoxLayout, QHBoxLayout,
    QComboBox, QButtonGroup, QMessageBox, QGridLayout, QRadioButton, QDateEdit,QFrame,QFileDialog
)

from PyQt5.QtCore import QDate, Qt
import mysql.connector as mysql

try:
    myconn = mysql.connect(
        host="localhost",

        user="root",
        password="sarvesh@2008",
        database="flight",
        connection_timeout=5,
        use_pure=True
    )
    cur = myconn.cursor()
    print("Database connected successfully")
except mysql.Error as e:
    print("Database connection failed:", e)
    sys.exit(1)



#myconn=mysql.connect(host="127.0.0.1" ,user="root", password="sarvesh@2008", database="flight")
#cur=myconn.cursor()

class BoardingPass(QWidget):

    def __init__(self, details):
        super().__init__()

        self.details = details

        self.setWindowTitle("Boarding Pass")
        self.resize(1000, 100)
        self.setStyleSheet("background:#EAF4FF;")

        mains = QVBoxLayout(self)

        self.ticket = QFrame()
        self.ticket.setStyleSheet("""
            QFrame{
                background:white;
                border:3px solid #1565C0;
                border-radius:1
                
                px;
            }
        """)

        mains.addWidget(self.ticket)

        layout = QVBoxLayout(self.ticket)

        title = QLabel("✈ AIR INDIA")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setFont(QFont("Arial",22,QFont.Bold))
        title.setStyleSheet("border:none;color:#0D47A1;")

        layout.addWidget(title)

        subtitle = QLabel("BOARDING PASS")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle.setFont(QFont("Arial",15))
        subtitle.setStyleSheet("border:none;")

        layout.addWidget(subtitle)

        grid = QGridLayout()

        row = 0

        c=0
        
        for key,value in details.items():

            l1 = QLabel(key+" :")
            l1.setFont(QFont("Arial",11,QFont.Bold))
            l1.setStyleSheet("border:none;")

            l2 = QLabel(str(value))
            l2.setFont(QFont("Arial",11))
            l2.setStyleSheet("border:none;")


            grid.addWidget(l1, row,c)

            grid.addWidget(l2, row,c+1)
            c+=2
            if c==4:

                c=0
                row+=1




        layout.addLayout(grid)

        barcode = QLabel("|||| |||| |||||| ||| |||||| ||||| ||||")
        barcode.setAlignment(Qt.AlignmentFlag.AlignCenter)
        barcode.setFont(QFont("Courier New",18))
        barcode.setStyleSheet("border:none;")

        layout.addWidget(barcode)

        footer = QLabel("Have a Safe Journey ✈")
        footer.setAlignment(Qt.AlignmentFlag.AlignCenter)
        footer.setStyleSheet("border:none;color:green;")

        layout.addWidget(footer)

        self.download = QPushButton("Download Boarding Pass")
        self.download.clicked.connect(self.save_ticket)

        mains.addWidget(self.download)


    def save_ticket(self):

        file_name, _ = QFileDialog.getSaveFileName(
            self,
            "Save Boarding Pass",
            "BoardingPass.png",
            "PNG Images (*.png);;JPEG Images (*.jpg)"
        )

        if file_name:
            pixmap = self.ticket.grab()  # Capture only the ticket
            pixmap.save(file_name)

            print("Boarding pass saved successfully!")

        QMessageBox.information(
            self,
            "Saved",
            "Boarding Pass saved as BoardingPass.png"
        )



class PassengerForm(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Flight Booking System")
        self.setMinimumSize(1400,800)
        self.setWindowIcon(QIcon("A320.webp"))
        self.setStyleSheet("""
            PassengerForm {
                background-color: #dceeff;
            }

            QLabel {
                font-size: 20px;
                font-weight: bold;
            }

            QLineEdit, QComboBox, QRdioButton,QDateEdit {
                background-color: white;
                border: 5px solid #4a90e2;
                border-radius: 7px;
                padding: 10px;
            }

            QPushButton {
                background-color: #1976d2;
                color: black;
                padding: 20px;
                border-radius: 10px;
            }
            QPushButton {
                font-size: 26px;      /* button text size */
                padding: 15px;
            }

            QRadioButton {
                font-size: 15px;      /* radio button text size */
                spacing: 8px;
            }

            QRadioButton::indicator {
                width: 18px;          /* radio circle width */
                height: 18px;         /* radio circle height */
            }

            QComboBox {
                font-size: 15px;      /* selected combo-box text size */
                padding: 10px;
            }

            
         """)


        layout = QGridLayout()

    #NAME
        layout.addWidget(QLabel("Passenger Name:"),0,0)
        self.name=QLineEdit()

        layout.addWidget(self.name,0,1)
        self.setLayout(layout)


    #AGE
        layout.addWidget(QLabel("Age:"),1,0)
        self.age=QLineEdit()

        layout.addWidget(self.age,1,1)
    #GENDER

        layout.addWidget(QLabel("Gender:"), 2, 0)
        gender_layout = QVBoxLayout()
        self.male = QRadioButton("Male")
        self.female = QRadioButton("Female")
        self.other=QRadioButton("Other")

        gender_layout.addWidget(self.male)
        gender_layout.addWidget(self.female)
        gender_layout.addWidget(self.other)
        layout.addLayout(gender_layout, 2, 1)

    #FROM

        layout.addWidget(QLabel("From:"),3,0)
        self.source=QComboBox()
        self.source.addItems(["Delhi","Chennai","Bangalore","Mumbai"])
        layout.addWidget(self.source,3,1)

    #TO
        layout.addWidget(QLabel("To:"),4,0)
        self.destination=QComboBox()
        self.destination.addItems(["Delhi","Chennai","Bangalore","Mumbai"])
        layout.addWidget(self.destination,4,1)


    #DATE
        layout.addWidget(QLabel("Date:"),5,0)
        self.date=QDateEdit()
        self.date.setCalendarPopup(True)
        self.date.setDate(QDate.currentDate())
        layout.addWidget(self.date,5,1)

    #PHONE NUMBER
        layout.addWidget(QLabel("Passenger Pho.:"),6,0)
        self.pho=QLineEdit()
        layout.addWidget(self.pho,6,1)
        self.pho.setPlaceholderText("+00-00000-00000")

    #SEAT TYPE
        layout.addWidget(QLabel("Seat Type"),7,0)
        layout1=QHBoxLayout()
        self.seattype=QRadioButton("Economy")
        self.seattype.setChecked(True)
        self.seattype1=QRadioButton("Business")
        self.seattype2=QRadioButton("First Class")
        self.seat_group = QButtonGroup(self)
        self.seat_group.addButton(self.seattype)
        self.seat_group.addButton(self.seattype1)
        self.seat_group.addButton(self.seattype2)

        layout1.addWidget(self.seattype)
        layout1.addWidget(self.seattype1)
        layout1.addWidget(self.seattype2)
        layout.addLayout(layout1,7,1)



    #BUTTONS
        #book
        button=QHBoxLayout()
        self.book=QPushButton("BOOK")
        button.addWidget(self.book)
        self.book.clicked.connect(self.book_ticket)

        self.bp=QPushButton("BOARDING PASS")
        button.addWidget(self.bp)
        self.bp.clicked.connect(self.show_boarding_pass)





        # CLEAR
        self.clear=QPushButton("CLEAR")
        button.addWidget(self.clear)
        self.clear.clicked.connect(self.clear_form)

        # EXIT
        self.exit = QPushButton("EXIT")
        button.addWidget(self.exit)
        layout.addLayout(button, 8, 0, 2, 2)

        # SIGNALS
        self.exit.clicked.connect(self.close)

    def show_boarding_pass(self):

        if self.male.isChecked():
            gender = "Male"
        elif self.female.isChecked():
            gender = "Female"
        else:
            gender = "Other"

        if self.seattype.isChecked():
            seat = "Economy"
        elif self.seattype1.isChecked():
            seat = "Business"
        else:
            seat = "First Class"

        details = {

            "Passenger": self.name.text(),
            "Age": self.age.text(),
            "Gender": gender,
            "From": self.source.currentText(),
            "To": self.destination.currentText(),
            "Date": self.date.date().toString("dd-MM-yyyy"),
            "Phone": self.pho.text(),
            "Seat": seat,
            "Flight": "AI302",
            "Gate": "A12"

        }

        self.bp = BoardingPass(details)
        self.bp.show()



    def clear_form(self):
        self.name.clear()
        self.age.clear()
        self.male.setChecked(True)
        self.source.setCurrentIndex(0)
        self.destination.setCurrentIndex(0)
        self.date.setDate(QDate.currentDate())
        self.pho.clear()
        self.seattype.setChecked(True)


    def book_ticket(self):
        if not self.name.text().strip():
            QMessageBox.warning(self, "Warning", "Please enter a name.")
            self.name.setFocus()
            return

        if not self.age.text().strip():
            QMessageBox.warning(self, "Warning", "Please enter an age.")
            self.age.setFocus()
            return

        if not self.age.text().strip().isdigit():
            QMessageBox.warning(self, "Warning", "Age should contain numbers only.")
            self.age.setFocus()
            return

        if not self.pho.text().strip():
            QMessageBox.warning(self, "Warning", "Please enter a phone number.")
            self.pho.setFocus()
            return


        if self.male.isChecked():
            gender=self.male.text()
        elif self.female.isChecked():
            gender=self.female.text()
        else:
            gender=self.other.text()
        if self.seattype.isChecked():
            seat=self.seattype.text()
        elif self.seattype1.isChecked():
            seat=self.seattype1.text()
        else:
            seat=self.seattype2.text()
        try:
            cur.execute(
                """
                INSERT INTO passenger
                (Name, Age, Gender, Departure, Arrival, Date_Departure, Phone_number, Seat_Type)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                """,
                (
                    self.name.text(),
                    self.age.text(),
                    gender,
                    self.source.currentText(),
                    self.destination.currentText(),
                    self.date.date().toString("yyyy-MM-dd"),
                    self.pho.text(),
                    seat
                )
            )

            myconn.commit()

            QMessageBox.information(
                self,
                "Success",
                "Passenger Added Successfully"
            )

            print("Done")

        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))
            print(e)

def main():
    print("starting application")
    app=QApplication(sys.argv)
    form=PassengerForm()
    print("showing data...")
    form.show()
    sys.exit(app.exec_())
main()
