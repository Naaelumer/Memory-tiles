from tkinter import *
import random
from functools import partial
from tkinter import messagebox
firstattempt = True
firstbutton= None
maxnumber = 6
score = 0
def tilepress(tile,numbers,index_tile):
   global firstattempt, firstbutton, score, maxnumber, score_label
   if tile["bg"] !=  "blue":
      if firstattempt == True:
         firstbutton =  tile
         tile["text"] =numbers[index_tile]
         firstattempt= False 
      elif firstattempt == False:
        tile["text"] =numbers[index_tile] 
        if firstbutton["text"] == tile["text"]:
           tile["bg"] = "blue"
           firstbutton["bg"] = "blue"
           score = score +1
           score_label["text"] = "Score:"+str(score)
           firstattempt = True
           if score == maxnumber:
              messagebox.showinfo("You have won the game!")
              quit()
        elif firstbutton["text"] != tile["text"]:   
           tile["text"] = ""  
           firstbutton["text"] = ""  
           messagebox.showinfo("The numbers do not match, please try again.") 
           firstattempt = True     
window=Tk()
window.geometry("600x600")
window.title("Memory tiles")

frame_body = Frame(window)
frame_body.pack
alltiles=[]
numbers =[]
for g in range(2):
    for i in range(maxnumber):
     numbers.append(i)
random.shuffle(numbers)

for i in range(12):
   tile= Button(frame_body,height=6,width=12)
   tile.config(command=partial(tilepress, tile, numbers, i))
   alltiles.append(tile)

for i in range(12):
    row_title = i//4
    col = i%4
    alltiles[i].grid(row=row_title,column=col)
    


score_label =Label(window, text= "Score:"+str(score))
score_label.pack()



window.mainloop()
