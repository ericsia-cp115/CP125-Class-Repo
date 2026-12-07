# Lab 03 Exercise 1: Pixel Brightness Checker

def count_bright_spots(pixels):
    Count = 0
    for i in range(1, len(pixels)-1):
        if (pixels[i] > pixels[i-1]) and (pixels[i] > pixels[i+1]):
            Count = Count + 1
    return Count
           

  