from cryptography.fernet import Fernet
import random

# Step 1: Generate lightweight WTLS-style key
key = Fernet.generate_key()
cipher = Fernet(key)

# Step 2: Simulate IoT sensor data (smart farm)
temperature = random.randint(20, 35)
humidity = random.randint(40, 80)
soil_moisture = random.randint(30, 70)
data = f"Temperature: {temperature}°C, Humidity: {humidity}%, Soil Moisture: {soil_moisture}%"

print("🌾 Original Sensor Data:", data)

# Step 3: Encrypt the data before sending
encrypted_data = cipher.encrypt(data.encode())
print("🔒 Encrypted Data:", encrypted_data)

# Step 4: Decrypt the data on receiver side (server)
decrypted_data = cipher.decrypt(encrypted_data).decode()
print("🔓 Decrypted Data:", decrypted_data)
