import tkinter

window = tkinter.Tk()

given_miles = ""

entry = tkinter.Entry()

entry.grid(column=2, row=1)
value_in_km = tkinter.StringVar()

def user_window_setup():
    """Adjusting the window settings."""
    window.title("Miles to KiloMeters")
    window.geometry("300x300")
    window.resizable(False, False)

def enter_miles():

    text1 = tkinter.Label(text="Miles:")
    text1.grid(column=1, row=1)


    big_fat_button = tkinter.Button(text="Calculate", command=miles_to_kilometers)
    big_fat_button.grid(column=3, row=1)

def give_kilometers(value):
    text2 = tkinter.Label(text="KiloMeters:")
    text2.grid(column=1, row=2)

    output_box = tkinter.Entry(textvariable=value, state="readonly")
    output_box.grid(column=2, row=2)

def miles_to_kilometers():
    global given_miles
    global value_in_km
    given_miles = entry.get()
    value_in_km.set(str(round(float(given_miles) * 1.609344, 2)))

def main():
    global value_in_km
    user_window_setup()
    enter_miles()
    give_kilometers(value_in_km)
    #DONT ADD ANYTHING AFTER THIS FUNCTION
    tkinter.mainloop()

if __name__ == "__main__":
     main()