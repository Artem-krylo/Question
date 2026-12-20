from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (QApplication, QWidget, QPushButton,
        QLabel, QVBoxLayout, QRadioButton, QHBoxLayout, QMessageBox, QButtonGroup, QGroupBox)
from random import shuffle, randint

app = QApplication([])
win = QWidget()
win.setWindowTitle('Memory Card')
main_layout = QVBoxLayout()


question = QLabel('Какой национальности не существует?')
question1 = QGroupBox()
sweanr = QPushButton('Ответить')
answer1 = QRadioButton('Энцы')
answer2 = QRadioButton('Смурфы')
answer3 = QRadioButton('Чулымцы')
answer4 = QRadioButton('Алеуты')
Radio = QButtonGroup()
Radio.addButton(answer1)
Radio.addButton(answer2)
Radio.addButton(answer3)
Radio.addButton(answer4)
buttonH1 = QHBoxLayout()
buttonH2 = QVBoxLayout()
buttonH3 = QVBoxLayout()
buttonH3.addWidget(answer1)
buttonH3.addWidget(answer2)
buttonH2.addWidget(answer3)
buttonH2.addWidget(answer4)
buttonH1.addLayout(buttonH2)
buttonH1.addLayout(buttonH3)
question1.setLayout(buttonH1)

RadioGroup = QGroupBox('результат теста')
show1 = QVBoxLayout()
show2 = QLabel('Правильно/Неправильно')
show3 = QLabel('Правильный ответ')
show1.addWidget(show2)
show1.addWidget(show3)
RadioGroup.setLayout(show1)

def show_qestions():
    question1.show()
    RadioGroup.hide()
    sweanr.setText('Ответить')
    Radio.setExclusive(False)
    answer1.setChecked(False)
    answer2.setChecked(False)
    answer3.setChecked(False)
    answer4.setChecked(False)
    Radio.setExclusive(True)

class Question():
    def __init__(self, question, right_answer, worng1, worng2, worng3):
        self.question = question
        self.right_answer = right_answer
        self.worng1 = worng1
        self.worng2 = worng2
        self.worng3 = worng3
listed = list()
listed.append(Question('В каком году был основан СССР?', '1917', '1901', '1922', '1897'))
listed.append(Question('В каком году был совершен первый полет в космос?', '1961','1965','1981','1968'))
listed.append(Question('какая формула расчета количества теплоты?', 'Q = cm(t2-t1)','Q = cm(t1-t2)', 'Q = m(t2-t1)', 'Q = qm'))
listed.append(Question('Какой кофейный напиток получил свое название из-за сходства с цветом одежды монархов?', 'капучино','Американо','раф', 'латте'))

def show_resilt():
    question1.hide()
    RadioGroup.show()
    sweanr.setText('Следующий вопрос')

answers = [answer1, answer2, answer3, answer4]
shuffle(answers)

def ask(q:Question):
    answers[0].setText(q.right_answer)
    answers[1].setText(q.worng1)
    answers[2].setText(q.worng2)
    answers[3].setText(q.worng3)
    question.setText(q.question)
    show3.setText(q.right_answer)
    show_qestions()
cost = 0
def check_answer():
    if answers[0].isChecked():
        show_correct('Правильно!')
        global cost
        cost += 1
        print('из 4 вопрсов пользователь ответил правильно на',cost,'вопросов)')
    else:
        if answers[1].isChecked() or answers[2].isChecked() or answers[3].isChecked():
            show_correct('Неправильно!')


def next_Qestion():
    nexted = randint(0, len(listed)-1)
    q = listed[nexted]
    ask(q)
    


def show_correct(res):
    show2.setText(res)
    show_resilt()

def click_ok():
    if sweanr.text() == 'Ответить':
        check_answer()
    else:
        next_Qestion()



        

question1.show()
RadioGroup.hide()

main_layout.addWidget(question)
main_layout.addWidget(RadioGroup)
main_layout.addWidget(question1)
main_layout.addWidget(sweanr)

sweanr.clicked.connect(click_ok)

win.setLayout(main_layout)
win.show()
app.exec_()
