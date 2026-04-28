#Tanner Cole
#Week 4: Loops and Iterarion
#Goal: Identify internal and external ip addresses.

#Setting up a list of IP addresses to loop through
ip_addresses = ["192.168.1.25", 
                "10.0.0.8", 
                "172.16.5.14", 
                "8.8.8.8",
                 "172.15.3.2"
                 ]

for ip in ip_addresses:
    if ip.startswith("192.168."):
        zone = "Private (Class C)"
    elif ip.startswith("10."):
        zone = "Private (Class A)"
    elif ip.startswith("172.16.") or ip.startswith("172.17.") or ip.startswith("172.31."):
        zone = "Private (Class B)"
    else:
        zone = "Public"

    print(f"{ip} → {zone}")

#Using a While Loop
index = 0
while index < len(ip_addresses):
    ip = ip_addresses[index]

    if ip.startswith(("192.168.", "10.")):
        print(f"{ip} is internal.")
    else:
        print(f"{ip} is external.")

    index += 1

#Challenge 1 - Count Internal and External IPs
internal_count = 0
external_count = 0

for ip in ip_addresses:
    if ip.startswith(("192.168.", "10.")):
        internal_count += 1
    else:
        external_count += 1

print(f"Internal: {internal_count}")
print(f"External: {external_count}")

#Challenge 2 - Store Results in New Lists
internal_ips = []
external_ips = []

for ip in ip_addresses:
    if ip.startswith(("192.168.", "10.")):
        internal_ips.append(ip)
    else:
        external_ips.append(ip)

print("Internal IPs:", internal_ips)
print("External IPs:", external_ips)

#Challenge 3 - Looping from User Input
while True:
    ip = input("Enter an IP (or 'done' to finish): ")

    if ip.lower() == "done":
        break

    if ip.startswith(("192.168.", "10.")):
        print(f"{ip} is internal.")
    else:
        print(f"{ip} is external.")




        
      

