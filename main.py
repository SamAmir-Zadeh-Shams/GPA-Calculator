from tkinter import *
from pathlib import Path
import datetime

grades = []

weights = []

checkbuttons = []

options = ["--","A","A-","B+","B","B-","C+","C","C-","D+","D","D-","F"]

frames = []

def plusInput(default):
  global grades
  global weights
  global checkbuttons
  global options
  global frames
  global numberOfRows_label
  global calculate1

  num = numberOfRows_label.get()

  numberOfRows_label.set(num+1)

  calculate1.config(state=NORMAL)
  
  x = IntVar()
  x.set(1)

  defaultOption  = StringVar()
  defaultOption.set(options[default])

  Checkbutton(frame1, variable = x, onvalue = 1, offvalue = 0).grid(row = num, column = 0, sticky = "w")
  checkbuttons.append(x)
  Label(frame1,text = "Grade: ").grid(row = num, column = 1, sticky = "w")

  OptionMenu(frame1, defaultOption, *options).grid(row=num,column=2, sticky = "w")
  grades.append(defaultOption)
  # make sure to always use defaultOption when you want to use OptionMenu variable later 

  Label(frame1,text = "Weight: ").grid(row=num, column=4, sticky="w")

  weights.append(Entry(frame1, font=('Ink Free', 10)))
  weights[-1].grid(row=num,column=5,sticky = "w")

  
def calculate():
  global grades
  global weights
  global checkbuttons
  global options
  global frames
  global numberOfRows_label

  totalWeight = 0.0
  calculation = 0.0

  save.config(state=NORMAL)  

  for i in range (numberOfRows_label.get()):

    isdigitized = False

    try:
      float(weights[i].get())
      isdigitized = True
    except:
      isdigitized = False

    if isdigitized and float(weights[i].get()) > 0.0 and not grades[i].get() == "--" and checkbuttons[i].get() == 1:
      totalWeight+=float(weights[i].get())
      

      gradeConvert = 0.0

      if(grades[i].get() == "A"):
        gradeConvert = 4.00
      elif grades[i].get() == "A-":
        gradeConvert = 3.67
      elif grades[i].get() == "B+":
        gradeConvert = 3.33
      elif grades[i].get() == "B":
        gradeConvert = 3.00
      elif grades[i].get() == "B-":
        gradeConvert = 2.67
      elif grades[i].get() == "C+":
        gradeConvert = 2.33
      elif grades[i].get() == "C":
        gradeConvert = 2.00
      elif grades[i].get() == "C-":
        gradeConvert = 1.67
      elif grades[i].get() == "D+":
        gradeConvert = 1.33
      elif grades[i].get() == "D":
        gradeConvert = 1.00
      elif grades[i].get() == "D-":
        gradeConvert = 0.67
      elif grades[i].get() == "F":
        gradeConvert = 0.00

      calculation+=(float(weights[i].get()) * gradeConvert)

  if not calculation == 0 and not totalWeight == 0:
    gpa_label.set(calculation / totalWeight)
  else: 
    return


def openSavesInput():
  global grades
  global weights
  global checkbuttons
  global numberOfRows_label
  global gpa_label

  openSaves = Toplevel(window)
  openSaves.title("Open Saves")
  openSaves.geometry("325x300")
  num = 0

  Label(openSaves, text="Name of Save: ").grid(row=0,column=0)

  openSaveEntry = Entry(openSaves, font=('Ink Free', 10))
  openSaveEntry.grid(row=0,column=1)

  openSaveButton = Button(openSaves, text = "Enter", command=lambda:openSavesEnterInput(openSaveEntry.get()))
  openSaveButton.grid(row=0,column=2)

  files = [f for f in (Path("GPACalculatorFiles") / "dataFiles").iterdir() if f.is_file() ]

  for f in files:
    num = num +1
    Button(openSaves, text = f.name, command=lambda f=f:openSavesEnterInput(f.name)).grid(row=num, column=0)



  def openSavesEnterInput(fileName):    
    file_path = Path("GPACalculatorFiles") / "dataFiles" / fileName #openSaveEntry.get()

    if file_path.is_file():
      file = open(file_path, 'r')
      for widget in frame1.winfo_children():
        widget.destroy()
      grades.clear()
      weights.clear()
      checkbuttons.clear()
      numberOfRows_label.set(0)
      # num = numberOfRows_label.get()


      for line in file:
        plusInput(options.index(line.strip()))
        for line in file:
          weights[-1].delete(0, "end")
          weights[-1].insert(0, line.strip())
          break
      calculate()
    else:
      pass

def saveInput():
  global grades
  global weights
  global checkbuttons
  global numberOfRows_label
  global gpa_label

  saveName = Toplevel(window)
  saveName.title("Name of save")
  saveName.geometry("325x300")

  Label(saveName, text="Name of Save: ").grid(row=0,column=0)
  
  nameofSave = Entry(saveName, font=('Ink Free', 10))
  nameofSave.grid(row=0,column=1)

  saveNameButton = Button(saveName, text = "Enter", command=lambda:enterInput())
  saveNameButton.grid(row=0,column=2)

  def enterInput():

    error = ["<",">",":",'"',"/","\\","|","?","*","NUL"]
    
    if any(i in nameofSave.get() for i in error):
      pass
    else:

      folder_path = Path("GPACalculatorFiles") / "dataFiles"
      folder_path1 = Path("GPACalculatorFiles")
    
      save.config(state=DISABLED)

      file = open(folder_path1 / 'GPA_Data.txt', 'a+')
      file1 = open (folder_path / f'{nameofSave.get()}','w')
      atleastone = False



      for i in range (numberOfRows_label.get()):
        isdigitized = False
        try:
          float(weights[i].get())
          isdigitized = True
        except:
          isdigitized = False

        if isdigitized and float(weights[i].get()) > 0.0 and not grades[i].get() == "--" and checkbuttons[i].get() == 1:
          atleastone = True
          file.write(f'Grade: {grades[i].get()}\n')
          file.write(f'Weight: {weights[i].get()}\n\n')
          file1.write(f'{grades[i].get()}\n')
          file1.write(f'{weights[i].get()}' + ('' if i == numberOfRows_label.get() - 1 else "\n"))
      if (atleastone == True):
        file.write(f'GPA: {gpa_label.get()}\n')
        file.write(f'Name of Save: {nameofSave.get()}')
        dateTime = datetime.datetime.now()
        file.write('\n\n------------------------------------------------------\n')

      file.close()
      saveName.destroy()


  

      
  
  


    


    


window = Tk()
window.geometry("550x500")

window.title("GPA Calculator")

frame = Frame(window)
frame.grid(row=0,column=0)

frame1 = Frame(window)
frame1.grid(row=1,column=0)

frame2 = Frame(window)
frame2.grid(row=2,column=0,sticky="w")

# scrollbar = Scrollbar(frame1)
# scrollbar.pack(side="right", fill="y")


gpa_label = DoubleVar()
gpa_label.set(0.0)
gpa = Label(frame2, text = "GPA: ").grid(row = 0, column = 0, sticky="w")
gpa1 = Label(frame2, textvariable=gpa_label).grid(row = 0, column = 1, sticky="w")

plus = Button(frame, text = "+", command = lambda: plusInput(0))
plus.grid(row = 0, column = 2, sticky = "w",padx = (0,50))

calculate1 = Button(frame, text = "Calculate", command = lambda: calculate(),state=DISABLED)
calculate1.grid(row = 0, column = 3, sticky = "w",padx = (0,50))

save = Button(frame, text = "Save", command = lambda: saveInput(), state=DISABLED)
save.grid(row = 0, column = 4, sticky = "w",padx = (0,50))

openSaves = Button(frame, text = "Open Saves", command = lambda: openSavesInput())
openSaves.grid(row = 0, column = 5, sticky = "w",padx = (0,50))

EntryLabel = Label(frame, text = "Number of grades + weights: ",font=('Ink Free', 10))
EntryLabel.grid(row=0,column=0,sticky = "w")

numberOfRows_label = IntVar()
numberOfRows_label.set(0)
numberOfRows = Label(frame, textvariable = numberOfRows_label,font=('Ink Free', 10))
numberOfRows.grid(row=0,column=1,sticky = "w")




window.mainloop()
