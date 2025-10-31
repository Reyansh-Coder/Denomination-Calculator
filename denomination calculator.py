# Import all the necessary libraries
from tkinter import *
from tkinter import messagebox

# Try to import Pillow (optional); if not available, skip image display
try:
	from PIL import Image, ImageTk
	_PIL_AVAILABLE = True
except Exception:
	_PIL_AVAILABLE = False

# Setting up Main Window
root = Tk()
root.title('Denominations Counter')
root.geometry('500x400')

# Adding Image and Labels in the Main Window
try:
	if _PIL_AVAILABLE:
		upload = Image.open("denomination calc. jpeg")
		# Resize the image using resize( ) method
		upload = upload.resize((300, 300))
		image = ImageTk.PhotoImage(upload)
		label = Label(root, image=image)
		label.image = image  # Keep a reference to avoid garbage collection
		label.place(x=100, y=20)
	else:
		raise Exception("Pillow not available")
except Exception:
	label = Label(root, text="Image not found.")
	label.place(x=150, y=40)

def msg():
	# Ask the user and open the top window only if they confirm
	if messagebox.askokcancel("Alert", "Do you want to calculate the denominations count?"):
		topwin()

# Adding Button to the main window
button1 = Button(root, text="Let's get started!", command=msg, bg='brown', fg='white')
button1.place(x=180, y=330)

# Single function for opening new/top window
def topwin():
	top = Toplevel(root)
	top.title("Denomination Counter")
	# Make the top window tall enough for all placed widgets
	top.geometry("400x350")

	# Header label
	header = Label(top, text="This is the top window for denomination calculation.")
	header.place(x=40, y=10)

	# Adding Label and Entry Widgets
	amount_label = Label(top, text="Enter total amount")
	amount_label.place(x=30, y=40)
	entry = Entry(top)
	entry.place(x=150, y=40)

	lbl = Label(top, text="Here are number of notes for each denomination")
	lbl.place(x=30, y=80)

	# Labels for captioning number of notes for each denomination
	l1 = Label(top, text="2000")
	l2 = Label(top, text="500")
	l3 = Label(top, text="100")

	# Entry boxes for displaying values of number of notes
	t1 = Entry(top)
	t2 = Entry(top)
	t3 = Entry(top)

	# Place labels and entry boxes
	l1.place(x=80, y=120)
	l2.place(x=80, y=150)
	l3.place(x=80, y=180)

	t1.place(x=180, y=120)
	t2.place(x=180, y=150)
	t3.place(x=180, y=180)

	# Function to calculate number of notes for each denomination
	def calculator():
		try:
			amount = int(entry.get())
			note2000 = amount // 2000
			remaining = amount % 2000
			note500 = remaining // 500
			remaining = remaining % 500
			note100 = remaining // 100

			t1.delete(0, END)
			t2.delete(0, END)
			t3.delete(0, END)
			t1.insert(0, str(note2000))
			t2.insert(0, str(note500))
			t3.insert(0, str(note100))
		except ValueError:
			messagebox.showerror("Error", "Please enter a valid number")

	# Adding Button to the top window
	btn = Button(top, text='Calculate', command=calculator)
	btn.place(x=150, y=220)

# Entering Main event loop
root.mainloop()