# dot detection, classification and counter

someone said calculate the time it would take to count stars. i said sure, why not? let it see them too :p

a little python project where i generate random dots, make opencv find them, sort them by size and calculate how long it would take to count manually.

because apparently counting dots needs automation

## what it does:
1. generates a 1000x1000 black image with 100 randomly sized dots
2. detects the dots (detection sponsored by opencv)
3. measures the area of each one
4. classifies them for legal reasons
5. calculates an estimated counting time (because something in my brain told me small dots take longer to count, now i just feel stupid)
6. prints everything nicely in the terminal

## requirements
- Python 3
- OpenCV
- Pillow

dependencies installation:

```pip install opencv-python Pillow```

## how to run
```python main.py```

that's it, you now have an image full of dots and a silly program that does stuff with it

## how it works
see for yourself (jk i'll probably add that section sometimes)

## why does this exist?
idk deal with it

## WARNING (not really)
overlapping dots can be detected as a single object. not fixing that (yet)
