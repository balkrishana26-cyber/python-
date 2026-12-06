# Source - https://stackoverflow.com/a/61388230
# Posted by Charlie
# Retrieved 2026-11-22, License - CC BY-SA 4.0

# import win32com
# import win32com.client as wincl


# def give_shout_out(name,post):
#     voice = wincl.Dispatch("SAPI.SpVoice")
#     voices = voice.GetVoices()

#     voice.Speak(f"hello {name} this is balkrishna jaiswal your bodyguard! Thank you for becoming my mam and this is your body guard how are you now?")
#     voice.speak(f"hello {name}{post}how are you")



# # give_shout_out("Isha Madam")

# give_shout_out("akshat", " bhai")

# Source - https://stackoverflow.com/q/31167967
# Posted by Livio
# Retrieved 2026-11-22, License - CC BY-SA 3.0

# import win32com.client

# from argument import name
# speaker = win32com.client.Dispatch("SAPI.SpVoice")
# names = ["Isha Madam", "akshat bhai" , "balkrishna jaiswal","lakshman","bala","Rajkumari indumati","Streeeeeee"]
# for name in names:
#     speaker.Speak(f"Hello {name}, how are you?")

# import win32com.client as wincl
# id = wincl.Dispatch("SAPI.SpVoice")
# id.Speak("Hello Isha Madam, how are you?")


# from argument import name
# speaker = win32com.client.Dispatch("SAPI.SpVoice")
# names = ["Avina","Ishika Sharma","akshat bhai","Himanshu","Mayank Bhai","jay bhai","balkrishna jaiswal","lakshman","bala","Rajkumari indumati","Streeeeeee"]
# for name in names:
#     speaker.Speak(f"Hello {name}, good evening  and how are you?")