# Oscilloscope with an Arduino

For a lot of projects I need a way to measure low frequency signal under 5V, and to avoid and expensive oscilloscope, I build one myself.

So you will need an arduino (I use a UNO R3) with python on your computer.

```plaintext
.
├── 📁 arduino/             #
│   └── 📄 oscillo.ino      #
├── 📁 gui/                 #
│   ├── 🐍 oscillo_gui.py   # Main file for python gui
│   └── 📄 requirements.txt # Dependencies for python gui
├── 📁 imgs/                # All the images related to the project
├── 📄 README.md            # Main REAMDE.md of the project
└── 📄 LICENSE              # MIT License for this project
```

## Arduino

Upload the file ./arduino/`oscillo.ino` in your arduino with Arduino IDE or the extension PlatformIO IDE for VSCode.

You can after connect the ground of the Arduino to the commun ground of your measures and the analog input to signals.

## Pyhton-GUI

The initialise the project, you need to use a virtual environnement.

```bash
# Create a Python virtual environment named ".venv"
python -m venv .venv
# Activate the virtual environment (Windows)
.\.venv\Scripts\activate.bat
# To install dependencies, replicate the development environment
pip install -r requirements.txt
```

And after you can just activate your .venv and run the python script.

```bash
# Activate the virtual environment (Windows)
.\.venv\Scripts\activate.bat
# Run the python script
python oscillo_gui.py # By default, use the port COM4
```

![oscilloscope](/imgs/oscilloscope.png)

### Data conversion :

We have a value from 0 to 1023 and we want convert it to 0 to 5 so we do :
$V_{out} = \frac{5*V_{in}}{1024}$, to simplify the compute, we can approximate $\frac{5}{1024} = \frac{1}{204.8}$ so we have $V_{out} = \frac{V_{in}}{204.8}\approx \frac{V_{in}}{205}$ and we avoid one multiplication.