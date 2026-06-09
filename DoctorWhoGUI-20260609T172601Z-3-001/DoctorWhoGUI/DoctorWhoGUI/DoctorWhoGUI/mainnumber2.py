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

    doctor_frame.config(bg=data["color"])
    info_frame.config(bg=data["color"])

    actor_label.config(bg=data["color"])
    years_label.config(bg=data["color"])
    personality_label.config(bg=data["color"])
    companions_label.config(bg=data["color"])
    catchphrase_label.config(bg=data["color"])
    fun_fact_label.config(bg=data["color"])

    global doctor_photo

    img = Image.open(data["image"])

    # Make all images the same smaller size
    img = img.resize((180, 250))

    doctor_photo = ImageTk.PhotoImage(img)
    image_label.config(image=doctor_photo)


def show_companion_page():
    doctor_frame.pack_forget()
    companion_frame.pack(fill="both", expand=True)


def show_doctor_page():
    companion_frame.pack_forget()
    doctor_frame.pack(fill="both", expand=True)


window = Tk()
window.title("Doctor Who Encyclopedia")
window.state("zoomed")

def toggle_fullscreen(event=None):
    window.attributes("-fullscreen", not window.attributes("-fullscreen"))

window.bind("<F11>", toggle_fullscreen)
window.bind("<Escape>", lambda e: window.attributes("-fullscreen", False))

doctor_frame = Frame(window)
doctor_frame.pack(fill="both", expand=True)

companion_frame = Frame(window)

title_label = Label(
    doctor_frame,
    text="Doctor Who Encyclopedia",
    font=("Arial", 24, "bold")
)
title_label.pack(pady=10)

doctor_box = ttk.Combobox(
    doctor_frame,
    values=list(doctors.keys()),
    width=30
)
doctor_box.set("Select a Doctor")
doctor_box.pack(pady=10)

show_button = Button(
    doctor_frame,
    text="Show Doctor",
    command=show_doctor,
    bg="lightblue"
)
show_button.pack(pady=10)

companion_page_button = Button(
    doctor_frame,
    text="Companion Encyclopedia",
    command=show_companion_page,
    bg="lightpink"
)
companion_page_button.pack(pady=10)
# Pics

image_label = Label(doctor_frame)
image_label.pack(pady=10)

# Info

info_frame = Frame(doctor_frame, bd=2, relief="groove")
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


companions = {
    "Rose Tyler": {
        "doctor": "9th / 10th Doctor",
        "info": "A shop assistant from London who becomes the first companion of the 2005 reboot. Rose helps the Ninth Doctor recover from the emotional effects of a previous war. Her run with the doctor is cut short when she gets trapped in a parallel universe.",
        "image": "RoseTyler.png",
        "color": "lightpink"
    },

    "Jack Harkness": {
        "doctor": "9th / 10th Doctor",
        "info": "A time-travelling immortal and former Time Agent, known for being flirty and chaotic. He was adored by fans so much that he got his own spin-off called Torchwood, a successful show that ran for 4 seasons.",
        "image": "JackHarkness.png",
        "color": "lightblue"
    },

    "Martha Jones": {
        "doctor": "10th Doctor",
        "info": "Martha is introduced as a medical student, though she leaves this path to travel with the Tenth Doctor. While Martha's run was shorter than other companions, she remains an underrated gem who's admired for her independance and strong morals, which are traits some other companions lack.",
        "image": "Martha Jones.png",
        "color": "lightgreen"
    },

    "Donna Noble": {
        "doctor": "10th / 14th Doctor",
        "info": "Donna Noble first meets the Doctor when she is randomly teleported into his ship, in her wedding dress, both the Doctor and Donna are confused as she's not important, right? well, she ends up becoming the most important woman in history, she briefy becomes DoctorDonna, combining human empathy with time lord intelligence to save reality itself, as a result of this, the Doctor erased Donna's memory of this to save her life, she ends up forgetting about all of her adventures with the doctor .",
        "image": "DonnaNoble.png",
        "color": "orange"
    },

    "Amy Pond": {
        "doctor": "11th Doctor",
        "info": "Amy Pond is unique from other companions because she met the Eleventh Doctor when she was a kid, helping him briefly, he disappears and comes back after what he thought was 5 minutes, was actually twelve years. She is finally able to travel with him along with her boyfriend, Rory Williams.",
        "image": "AmyPond.png",
        "color": "red"
    },

    "Rory Williams": {
        "doctor": "11th Doctor",
        "info": "Amy’s boyfriend, he is known for his devotion and loyalty to both Amy and the Doctor, he even waited 2,000 years, guarding a box that Amy is 'trapped' in .",
        "image": "RoryWilliams.png",
        "color": "lightyellow"
    },

    "Clara Oswald": {
        "doctor": "11th / 12th Doctor",
        "info": "Clara Oswald, known as the Impossible Girl, appears across the Doctors entire timeline, she repeatedly saves him in different incarnations and later becomes one of the Twelfth Doctors companions..",
        "image": "Clara Oswald.png",
        "color": "lightgrey"
    },

    "Yasmin Khan": {
        "doctor": "13th Doctor",
        "info": "Yasmin Khan starts off as an inexperienced police officer, though after becoming a companion of the Thirteenth Doctor, she grows into an independant, determined leader with a close bond to the doctor.",
        "image": "YasminKhan.png",
        "color": "yellow"
    },

    "Ruby Sunday": {
        "doctor": "15th Doctor",
        "info": "Ruby Sunday's origins are unknown, she is a very mysterious companion...",
        "image": "RubySunday.png",
        "color": "violet"
    },

    "Belinda Chandra": {
        "doctor": "15th Doctor",
        "info": "Belinda is a very practical person, she has no time for nonsense and is quick to challenge the Fifteenth Doctor's decisions.",
        "image": "BelindaChandra.png",
        "color": "violet"
    }
}


# FUNCTION:
def show_companion():
    selected = companion_box.get()

    if selected == "" or selected == "Select a Companion":
        companion_desc_label.config(text="Please select a companion")
        return

    data = companions[selected]

    companion_name_label.config(text=selected)
    companion_doctor_label.config(text="Doctors: " + data["doctor"])
    companion_desc_label.config(text=data["info"])

    window.config(bg=data["color"])

    global companion_photo

    img = Image.open(data["image"])
    img = img.resize((250, 350))
    companion_photo = ImageTk.PhotoImage(img)

    companion_image_label.config(image=companion_photo)


companion_title = Label(companion_frame, text="Companions", font=("Arial", 20, "bold"))
companion_title.pack(pady=10)

back_button = Button(
    companion_frame,
    text="Back to Doctors",
    command=show_doctor_page,
    bg="lightblue"
)
back_button.pack(pady=5)

companion_box = ttk.Combobox(
    companion_frame,
    values=list(companions.keys()),
    width=30
)
companion_box.set("Select a Companion")
companion_box.pack(pady=10)

companion_button = Button(
    companion_frame,
    text="Show Companion",
    command=show_companion,
    bg="lightpink"
)
companion_button.pack(pady=10)

companion_image_label = Label(companion_frame)
companion_image_label.pack(pady=10)

companion_name_label = Label(companion_frame, text="", font=("Arial", 14, "bold"))
companion_name_label.pack(pady=5)

companion_doctor_label = Label(companion_frame, text="", font=("Arial", 12))
companion_doctor_label.pack(pady=5)

companion_desc_label = Label(
    companion_frame,
    text="",
    wraplength=900,
    justify="center",
    font=("Arial", 12)
)
companion_desc_label.pack(pady=10)

window.mainloop()