import tkinter as tk
from tkinter import ttk

def calculate_interest():
    try:
        principal = float(principal_entry.get())
        time = float(time_entry.get())
        rate = float(rate_entry.get())

        si = (principal * time * rate) / 100
        simple_interest_label.config(text=f"Simple Interest: ₹{si:.2f}")

        ci = principal * ((1 + rate / 100)**time) - principal
        compound_interest_label.config(text=f"Compound Interest: ₹{ci:.2f}")

    except ValueError:
        simple_interest_label.config(text="Please enter valid numbers")
        compound_interest_label.config(text="")

app = tk.Tk()
app.title("Interest Calculator App")
app.geometry("400x400")
app.resizable(False, False)

style = ttk.Style()
style.theme_use('clam')

primary_bg = "#e0f7fa"
secondary_bg = "#b2ebf2"
button_color = "#00bcd4"
text_color = "#004d40"

app.configure(bg=primary_bg)

input_frame = tk.Frame(app, bg=secondary_bg, padx=15, pady=15, bd=2, relief="groove")
input_frame.pack(pady=20, padx=20, fill="x")

principal_label = tk.Label(input_frame, text="Principal Amount:", font=("Arial", 12), bg=secondary_bg, fg=text_color)
principal_label.grid(row=0, column=0, pady=5, sticky="w")
principal_entry = ttk.Entry(input_frame, width=25, font=("Arial", 12))
principal_entry.grid(row=0, column=1, pady=5, padx=10, sticky="ew")

time_label = tk.Label(input_frame, text="Time Period (Years):\n", font=("Arial", 12), bg=secondary_bg, fg=text_color)
time_label.grid(row=1, column=0, pady=5, sticky="w")
time_entry = ttk.Entry(input_frame, width=25, font=("Arial", 12))
time_entry.grid(row=1, column=1, pady=5, padx=10, sticky="ew")

rate_label = tk.Label(input_frame, text="Rate of Interest (%):\n", font=("Arial", 12), bg=secondary_bg, fg=text_color)
rate_label.grid(row=2, column=0, pady=5, sticky="w")
rate_entry = ttk.Entry(input_frame, width=25, font=("Arial", 12))
rate_entry.grid(row=2, column=1, pady=5, padx=10, sticky="ew")

input_frame.grid_columnconfigure(0, weight=1)
input_frame.grid_columnconfigure(1, weight=1)

calculate_button = tk.Button(app, text="Calculate Interest", command=calculate_interest,
                            bg=button_color, fg="white", font=("Arial", 14, "bold"),
                            activebackground="#00838f", activeforeground="white",
                            relief="raised", bd=3)
calculate_button.pack(pady=20, ipadx=10, ipady=5)

simple_interest_label = tk.Label(app, text="Simple Interest: ", font=("Arial", 14), bg=primary_bg, fg=text_color)
simple_interest_label.pack(pady=5)

compound_interest_label = tk.Label(app, text="Compound Interest: ", font=("Arial", 14), bg=primary_bg, fg=text_color)
compound_interest_label.pack(pady=5)

app.mainloop()


