import serial
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import collections

# --- CONFIGURATION ---
PORT = 'COM4'      # Default is COM4
BAUDRATE = 115200
MAX_POINTS = 500

# Each chanels
data_ch1 = collections.deque([0] * MAX_POINTS, maxlen=MAX_POINTS)
data_ch2 = collections.deque([0] * MAX_POINTS, maxlen=MAX_POINTS)
data_ch3 = collections.deque([0] * MAX_POINTS, maxlen=MAX_POINTS)
data_ch4 = collections.deque([0] * MAX_POINTS, maxlen=MAX_POINTS)
data_ch5 = collections.deque([0] * MAX_POINTS, maxlen=MAX_POINTS)
data_ch6 = collections.deque([0] * MAX_POINTS, maxlen=MAX_POINTS)
data_time_index = collections.deque(range(MAX_POINTS), maxlen=MAX_POINTS)

# Try to connect
try:
    ser = serial.Serial(PORT, BAUDRATE, timeout=1)
    print(f"--- Connexion établie sur {PORT} à {BAUDRATE} bauds ---")
except serial.SerialException as e:
    print(f"\nErreur FATALE : Impossible d'ouvrir le port {PORT}.")
    print(f"Détail : {e}")
    print("Vérifiez le port, la connexion, et si un autre programme est ouvert.")
    exit(1)

# --- Create Matplotlib graph ---
# General configuration
fig, axes = plt.subplots(3, 2, figsize=(14, 10))
fig.tight_layout(pad=3.0)
axes_flat = axes.flatten()
# Axes configuration
line1, = axes_flat[0].plot(list(data_time_index), list(data_ch1), 'r-', label='CH1 (A0)')
line2, = axes_flat[1].plot(list(data_time_index), list(data_ch2), 'g-', label='CH2 (A1)')
line3, = axes_flat[2].plot(list(data_time_index), list(data_ch3), 'b-', label='CH3 (A2)')
line4, = axes_flat[3].plot(list(data_time_index), list(data_ch4), 'c-', label='CH4 (A3)')
line5, = axes_flat[4].plot(list(data_time_index), list(data_ch5), 'm-', label='CH5 (A4)')
line6, = axes_flat[5].plot(list(data_time_index), list(data_ch6), 'y-', label='CH6 (A5)')
lines = [line1, line2, line3, line4, line5, line6]
titles = ['Canal 1 (A0)', 'Canal 2 (A1)', 'Canal 3 (A2)', 'Canal 4 (A3)', 'Canal 5 (A4)', 'Canal 6 (A5)']
for ax, line, title in zip(axes_flat, lines, titles):
    ax.set_title(title)
    ax.set_ylim(0, 5.5)
    ax.set_ylabel("Tension (V)")
    ax.grid(True)
    ax.legend(loc='upper right')
axes_flat[4].set_xlabel("Points d'échantillonnage")
axes_flat[5].set_xlabel("Points d'échantillonnage")

# --- Read port and update data ---
def animate(i):
    global data_ch1, data_ch2, data_ch3, data_ch4, data_ch5, data_ch6
    
    # Read data
    while ser.in_waiting:
        try:
            data_line = ser.readline().decode('utf-8').strip()
            if data_line and ',' in data_line:
                values = data_line.split(',')
                if len(values) == 6:
                    val1 = 5 * (float(values[0]) / 1024)
                    val2 = 5 * (float(values[1]) / 1024)
                    val3 = 5 * (float(values[2]) / 1024)
                    val4 = 5 * (float(values[3]) / 1024)
                    val5 = 5 * (float(values[4]) / 1024)
                    val6 = 5 * (float(values[5]) / 1024)
                    data_ch1.append(val1)
                    data_ch2.append(val2)
                    data_ch3.append(val3)
                    data_ch4.append(val4)
                    data_ch5.append(val5)
                    data_ch6.append(val6)
        except (ValueError, UnicodeDecodeError, IndexError):
            continue
    
    # Update data
    line1.set_ydata(data_ch1)
    line2.set_ydata(data_ch2)
    line3.set_ydata(data_ch3)
    line4.set_ydata(data_ch4)
    line5.set_ydata(data_ch5)
    line6.set_ydata(data_ch6)

    return line1, line2, line3, line4, line5, line6

# --- Start animation ---
ani = animation.FuncAnimation(fig, animate, interval=4, blit=True, cache_frame_data=False)

# --- Show results ---
print("Démarrage du graphique 6 canaux. Appuyez sur Ctrl+C dans la console pour quitter.")
try:
    plt.show()
except KeyboardInterrupt:
    pass
finally:
    if ser.is_open:
        ser.close()
        print("\nPort série fermé.")