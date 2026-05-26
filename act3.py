from tkinter import *
from tkinter import messagebox

root = Tk()
root.geometry("300x250")
root.title("virus scanner pro")
def show_info():
    messagebox.showinfo("scan complete", "no virus found. the system is safe!")
def show_warning():
    messagebox.showwarning("warning", "suspicious file detected!")
def show_error():
    messagebox.showerror("error", "virus detected! immediate action required!")
def ask_question():
    result = messagebox.askquestion("confirmation", "do you want to delete the virus?")
    print("user chose:", result)
def ask_yes_no():
    result = messagebox.askyesno("delete file", "are you sure you want to delete ?")
    print("Retry/Cancel:", result)
def ask_retry():
    result = messagebox.askretrycancel("scan failed!", "scan failed retry?")
    print("retry/cancel:", result)

Button(root, text= "scan(Info)", command= show_info).pack(pady=5)
Button(root, text= "scan(Warning)", command= show_warning).pack(pady=5)
Button(root, text= "scan(Error)", command= show_error).pack(pady=5)
Button(root, text= "ask Question", command= ask_question).pack(pady=5)
Button(root, text= "ask Yes/No", command= ask_yes_no).pack(pady=5)
Button(root, text="Retry / cancel", command = ask_retry).pack(pady=5)

root.mainloop()
