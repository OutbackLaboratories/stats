import keyboard
import csv

keys = []
frequency = []

print("Recording... Press 'ESC' to stop and save.")

try:
    while True:
        # Wait for a specific key event
        event = keyboard.read_event()
        
        # We only care when the key is initially pressed down
        if event.event_type == keyboard.KEY_DOWN:
            current_key = event.name
            
            # Stop the loop if ESC is pressed
            if current_key == 'esc':
                break
                
            if current_key not in keys:
                keys.append(current_key)
                frequency.append(1)
            else:
                idx = keys.index(current_key)
                frequency[idx] += 1

except KeyboardInterrupt:
    # Handles Ctrl+C in the terminal
    pass

# --- Saving to CSV ---
file_name = "key_frequency.csv"

with open(file_name, mode='w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    # Write the header
    writer.writerow(["Key", "Frequency"])
    
    # Write the data rows by zipping the two lists together
    for row in zip(keys, frequency):
        writer.writerow(row)

print(f"\nDone! Data saved to {file_name}")