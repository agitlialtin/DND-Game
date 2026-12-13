import time
from sprites import title

def slowtext(text, delay):
    for c in text:
        print(c, end="", flush=True)
        time.sleep(delay)

def logo():
    slowtext("                   Kıvanç Sunar & Ali Eren Güloğlu Presents:" , 0.01)
    slowtext(title(), 0.01)
    slowtext("Sanctus, sanctus, sanctus Dominus exercituum; plena est omnis terra gloria eius.\n" , 0.01)
    time.sleep(1)
    print()

