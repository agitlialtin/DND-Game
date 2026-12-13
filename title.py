import time
from sprites import title

def slowtext(text, delay):
    for c in text:
        print(c, end="", flush=True)
        time.sleep(delay)

def logo():
    slowtext("                   Ali Eren Güloğlu & Kıvanç Sunar Presents:" , 0.05)
    slowtext(title(), 0.01)
    slowtext("Sanctus, sanctus, sanctus Dominus exercituum; plena est omnis terra gloria eius.\n" , 0.05)
    time.sleep(1)
    print()

