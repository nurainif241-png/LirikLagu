import sys
import time

def lirik():
    daftar_lirik = [
        ("I was doing fine without ya", 0.08, 0.6),
        ("'Til I saw your face, now I can't erase", 0.08, 1.2),
        ("Givin' in to all his bullshit", 0.09, 0.8),
        ("Is this what you want? Is this who you are?", 0.08, 1.5),
        ("I was doing fine without ya", 0.08, 0.6),
        ("'Til I saw your eyes turn away from mine", 0.08, 1.2),
        ("Oh, sweet darling, where he wants ya", 0.1, 1.0)
    ]

    print("\nThe Less I Know The Better - Tame Impala [Bridge]")
    time.sleep(2)
    
    for line, delay_karakter, delay_baris in daftar_lirik:
        for karakter in line:
            print(karakter, end='')
            sys.stdout.flush()
            time.sleep(delay_karakter)
        time.sleep(delay_baris)
        print('')
        
    print("\nCode by: pitri_092")

lirik()