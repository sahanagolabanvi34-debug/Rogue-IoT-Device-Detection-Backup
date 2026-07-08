import nmap

nm = nmap.PortScanner()

network = "10.24.248.0/24"

nm.scan(hosts=network, arguments='-sn')

print("Connected Devices:\n")

for host in nm.all_hosts():
    print("IP:", host)

    if 'mac' in nm[host]['addresses']:
        print("MAC:", nm[host]['addresses']['mac'])
    else:
        print("MAC: Not Found")

    print("----------------")