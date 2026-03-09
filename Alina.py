
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QVBoxLayout, QLineEdit, QHBoxLayout, QListWidget
import sqlite3

def crate_db():
  create = sqlite3.connect('dela.db')#если файла нет он будет создан
  cursor = create.cursor()# создание объекта-курсора
  cursor.execute('''
  CREATE TABLE IF NOT EXISTS list(
  name TEXT,
  num INTEGER)
  ''')#создание новой таблицы если ее нет
  a = cursor.execute('SELECT name, num FROM list')#получение данных бд и сохранение их в переменую
  for item in a:
      if item[1] == 0:
          listleft.addItem(item[0])
      else:
          listright.addItem(item[0])
  create.close()#закрыть файл

def add_to_file(a):
    connection = sqlite3.connect('dela.db')
    cursor = connection.cursor()
    cursor.execute("INSERT INTO list (name,num) VALUES (?,?)",(a,0))
    connection.commit()
    connection.close()

def dell_from_file(a,b):
   connection = sqlite3.connect('dela.db')
   cursor = connection.cursor()
   cursor.execute("DELETE FROM list WHERE name=? AND num=?",(a,b))
   connection.commit()
   connection.close()

def dell_all(b):
   connection = sqlite3.connect('dela.db')
   cursor = connection.cursor()
   cursor.execute("DELETE FROM list WHERE  num=?",(b,))
   connection.commit()
   connection.close()

def db_move(a,b):
    connection = sqlite3.connect('dela.db')
    cursor = connection.cursor()
    cursor.execute('DELETE FROM list WHERE name=? AND num=?',(a,b))
    if b ==0:
        b =1
    else:
        b =0
    cursor.execute('INSERT INTO list (name,num) VALUES (?,?)',(a,b))
    connection.commit()
    connection.close()



def add_one():
    b = textinput.text()
    add_to_file(b)
    listleft.addItem(b)
    all_items = listleft.findItems('*', Qt.MatchWildcard)
    texts = [item.text() for item in all_items]
    if texts == b:
        app.exec()
    else:
        pass
    textinput.clear()


def delete1():
    listleft.clear()
    dell_all(0)

def delete2():
    listright.clear()
    dell_all(1)

def delone():
    a = listleft.currentRow()
    dell_from_file(listleft.currentItem().text(), 0)
    listleft.takeItem(a)
    listleft.setCurrentRow(-1)

def delone2():
    a = listright.currentRow()
    dell_from_file(listright.currentItem().text(), 1)
    listright.takeItem(a)

def move_in_do():
    a = listleft.currentItem()
    if a:
        db_move(a.text(), 0)
        b = listleft.currentRow()
        listright.addItem(a.text())
        listleft.takeItem(b)
        listleft.setCurrentRow(-1)

def move_in_list():
    a = listright.currentItem()
    if a:
        db_move(a.text(), 1)
        b = listright.currentRow()
        listleft.addItem(a.text())
        listright.takeItem(b)
        listright.setCurrentRow(-1)


app = QApplication([])
main_win = QWidget()
main_win.setWindowTitle('окно')
main_win.resize(600,500)


list1 = QLabel("список дел")
list2 = QLabel("сделано")
list3 = QLabel("новое дело")

d = QPushButton("добавить")
del_all1 = QPushButton("удалить все")
del_it1 = QPushButton("удалить выбраную вещь")
moveindo = QPushButton("перемистить в список дел")
moveinlist = QPushButton("переместить в сделано")
del_all2 = QPushButton("удалить все")
del_it2 = QPushButton("удалить выбраную вещь")
listleft = QListWidget()
listright = QListWidget()
textinput = QLineEdit()

main_horizon = QHBoxLayout()
horizon1 = QHBoxLayout()
horizon2 = QHBoxLayout()
vertical1 = QVBoxLayout()
vertical2 = QVBoxLayout()
vertical3 = QVBoxLayout()

horizon1.addWidget(del_all1,alignment= Qt.AlignCenter)
horizon1.addWidget(del_it1,alignment= Qt.AlignCenter)

vertical1.addWidget(list1,alignment=Qt.AlignCenter )
vertical1.addWidget(listleft,alignment=Qt.AlignCenter)
vertical1.addLayout(horizon1)
vertical1.addWidget(list3,alignment=Qt.AlignCenter )
vertical1.addWidget(textinput,alignment= Qt.AlignCenter)
vertical1.addWidget(d,alignment= Qt.AlignCenter)


vertical2.addWidget(moveindo,alignment= Qt.AlignCenter)
vertical2.addWidget(moveinlist,alignment= Qt.AlignCenter)

horizon2.addWidget(del_all2,alignment= Qt.AlignCenter)
horizon2.addWidget(del_it2,alignment= Qt.AlignCenter)

vertical3.addWidget(list2,alignment= Qt.AlignCenter)
vertical3.addWidget(listright,alignment= Qt.AlignCenter)
vertical3.addLayout(horizon2)


main_horizon.addLayout(vertical1)
main_horizon.addLayout(vertical2)
main_horizon.addLayout(vertical3)

main_win.setLayout(main_horizon)

crate_db()

main_win.show()


d.clicked.connect(add_one)
del_all1.clicked.connect(delete1)
del_all2.clicked.connect(delete2)
del_it1.clicked.connect(delone)
del_it2.clicked.connect(delone2)
moveinlist.clicked.connect(move_in_do)
moveindo.clicked.connect(move_in_list)
app.exec()
