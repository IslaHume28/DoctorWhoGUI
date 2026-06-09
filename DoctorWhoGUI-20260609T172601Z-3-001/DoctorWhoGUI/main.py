from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk

# Doctors

doctors = {
    "9th Doctor": {
        "actor": "Christopher Eccleston",
        "years": "2005",
        "personality": "Sarcastic, Compassionate, Witty",
        "companions": "Rose Tyler\nJack Harkness",
        "catchphrase": "Fantastic!",
        "fun_fact": "The Ninth Doctor was the first Doctor of the revived series in 2005.",
        "image": "9.png",
        "color": "lightgreen"
    },

    "10th Doctor": {
        "actor": "David Tennant",
        "years": "2005-2010",
        "personality": "Energetic, Intelligent, Emotional",
        "companions": "Rose Tyler\nJack Harkness\nMartha Jones\nDonna Noble",
        "catchphrase": "Allons-y!",
        "fun_fact": "The Tenth Doctor's regeneration story is the most watched and discussed episode in Doctor Who history.",
        "image": "10.png",
        "color": "lightblue"
    },

    "11th Doctor": {
        "actor": "Matt Smith",
        "years": "2010-2013",
        "personality": "Playful, Curious, Adventurous",
        "companions": "Amy Pond\nRory Williams\nClara Oswald",
        "catchphrase": "Bow ties are cool.",
        "fun_fact": "Matt Smith was the youngest actor ever cast as the Doctor.",
        "image": "11.png",
        "color": "lightyellow"
    },

    "12th Doctor": {
        "actor": "Peter Capaldi",
        "years": "2013-2017",
        "personality": "Blunt, Wise, Intense",
        "companions": "Clara Oswald",
        "catchphrase": "Shut up!",
        "fun_fact": "The Twelfth Doctor famously played electric guitar on a tank.",
        "image": "12.png",
        "color": "lightgrey"
    },

    "13th Doctor": {
        "actor": "Jodie Whittaker",
        "years": "2017-2022",
        "personality": "Optimistic, Friendly, Energetic",
        "companions": "Yasmin Khan",
        "catchphrase": "Brilliant!",
        "fun_fact": "She was the first female Doctor.",
        "image": "13.png",
        "color": "yellow"
    },

    "14th Doctor": {
        "actor": "David Tennant",
        "years": "2023",
        "personality": "Reflective, Mature, Witty",
        "companions": "Donna Noble",
        "catchphrase": "What?! What?! WHAT?!",
        "fun_fact": "Shares the same face as the 10th Doctor.",
        "image": "14.png",
        "color": "orange"
    },

    "15th Doctor": {
        "actor": "Ncuti Gatwa",
        "years": "2023-Present",
        "personality": "Confident, Joyful, Expressive",
        "companions": "Ruby Sunday\nBelinda Chandra",
        "catchphrase": "Honey, I'm a lot more explosive than I look.",
        "fun_fact": "Ncuti Gawta was the first black actor to play the Doctor, becoming a significant moment for the show.",
        "image": "15.png",
        "color": "violet"
    }
}

# Func

def show_doctor():
    selected = doctor_box.get()

    if selected == "" or selected == "Select a Doctor":
        personality_label.config(text="Please select a Doctor")
        return

    data = doctors[selected]

    actor_label.config(text="Actor: " + data["actor"])
    years_label.config(text="Years: " + data["years"])
    personality_label.config(text="Personality: " + data["personality"])
    companions_label.config(text="Companions:\n" + data["companions"])
    catchphrase_label.config(text="Catchphrase: " + data["catchphrase"])
    fun_fact_label.config(text="Fun Fact: " + data["fun_fact"])

    window.config(bg=data["color"])

    main_frame.config(bg=data["color"])
    info_frame.config(bg=data["color"])

    actor_label.config(bg=data["color"])
    years_label.config(bg=data["color"])
    personality_label.config(bg=data["color"])
    companions_label.config(bg=data["color"])
    catchphrase_label.config(bg=data["color"])
    fun_fact_label.config(bg=data["color"])

    global doctor_photo

    img = Image.open(data["image"])


    if selected == "14th Doctor":
        img = img.resize((320, 450))
    else:
        img = img.resize((250, 350))

    doctor_photo = ImageTk.PhotoImage(img)
    image_label.config(image=doctor_photo)

# Window

window = Tk()
window.title("Doctor Who Encyclopedia")
window.state("zoomed")

def toggle_fullscreen(event=None):
    window.attributes("-fullscreen", not window.attributes("-fullscreen"))

window.bind("<F11>", toggle_fullscreen)
window.bind("<Escape>", lambda e: window.attributes("-fullscreen", False))

main_frame = Frame(window)
main_frame.pack(fill="both", expand=True)

title_label = Label(
    main_frame,
    text="Doctor Who Encyclopedia",
    font=("Arial", 24, "bold")
)
title_label.pack(pady=10)

doctor_box = ttk.Combobox(
    main_frame,
    values=list(doctors.keys()),
    width=30
)
doctor_box.set("Select a Doctor")
doctor_box.pack(pady=10)

show_button = Button(
    main_frame,
    text="Show Doctor",
    command=show_doctor,
    bg="lightblue"
)
show_button.pack(pady=10)

# Pics

image_label = Label(main_frame)
image_label.pack(pady=10)

# Info

info_frame = Frame(main_frame, bd=2, relief="groove")
info_frame.pack(pady=10, padx=20)

actor_label = Label(info_frame, text="", font=("Arial", 12))
actor_label.pack(pady=3)

years_label = Label(info_frame, text="", font=("Arial", 12))
years_label.pack(pady=3)

personality_label = Label(
    info_frame,
    text="Select a Doctor to learn more.",
    wraplength=900,
    justify="center",
    font=("Arial", 12)
)
personality_label.pack(pady=6)

companions_label = Label(
    info_frame,
    text="",
    wraplength=900,
    justify="center",
    font=("Arial", 12)
)
companions_label.pack(pady=6)

catchphrase_label = Label(
    info_frame,
    text="",
    wraplength=900,
    justify="center",
    font=("Arial", 12)
)
catchphrase_label.pack(pady=6)

fun_fact_label = Label(
    info_frame,
    text="",
    wraplength=900,
    justify="center",
    font=("Arial", 12)
)
fun_fact_label.pack(pady=6)

window.mainloop()