from tkinter import*

def calculate_simple_interest():
    try:
        principal = float(principal_entry.get())
        rate = float(rate_entry.get())
        time = float(time_entry.get())
        interest = (principal * rate * time) / 100
        result_label.config(text=f"Simple Interest: {interest:.2f}")
    except ValueError:
        result_label.config(text="Please enter valid numbers.")
def calculate_compound_interest():
    try:
        principal = float(principal_entry.get())
        rate = float(rate_entry.get()) / 100
        time = float(time_entry.get())
        amount = principal * (1 + rate) ** time
        interest = amount - principal
        result_label2.config(text=f"Compound Interest: {interest:.2f}")
    except ValueError:
        result_label2.config(text="Please enter valid numbers.")
# Create the main window
root = Tk()
root.title("Simple Interest Calculator")
root.geometry("500x500")
root.resizable(False, False)
# Principal amount
principal_label = Label(root, text="Principal Amount:") 
principal_label.pack(pady=5)
principal_entry = Entry(root)   
principal_entry.pack(pady=5)
# Rate of interest
rate_label = Label(root, text="Rate of Interest (%):")
rate_label.pack(pady=5)
rate_entry = Entry(root)
rate_entry.pack(pady=5)
# Time period   
time_label = Label(root, text="Time Period (years):")
time_label.pack(pady=5)
time_entry = Entry(root)
time_entry.pack(pady=5) 
# Calculate button
calculate_button = Button(root, text="Calculate Simple Interest", command=calculate_simple_interest)
calculate_button.pack(pady=10)
# Result label
result_label = Label(root, text="")
result_label.pack(pady=5)
result_label2 = Label(root, text="")
result_label2.pack(pady=5)

# Compound Interest button
compound_button = Button(root, text="Calculate Compound Interest", command=calculate_compound_interest)
compound_button.pack(pady=10)
# Start the GUI event loop
root.mainloop()
