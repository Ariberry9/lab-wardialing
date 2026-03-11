import requests

########################################
# FIXME 0
########################################

def is_server_at_hostname(hostname):

    try:

        # 如果 hostname 是 IP 地址
        if hostname.replace('.', '').isdigit():
            headers = {'Host': 'kcna.kp'}
        else:
            headers = {}

        requests.get(
            url='http://' + hostname,
            timeout=5,
            headers=headers
        )

        return True

    except requests.exceptions.RequestException:
        return False


def increment_ip(ip):

    parts = ip.split('.')
    a = int(parts[0])
    b = int(parts[1])
    c = int(parts[2])
    d = int(parts[3])

    d += 1
    if d > 255:
        d = 0
        c += 1
    if c > 255:
        c = 0
        b += 1
    if b > 255:
        b = 0
        a += 1
    if a > 255:
        a = 0

    return f'{a}.{b}.{c}.{d}'


def enumerate_ips(start_ip, n):

    ip = start_ip

    for _ in range(n):
        yield ip
        ip = increment_ip(ip)


########################################
# FIXME 1
########################################

dprk_ips = list(enumerate_ips('175.45.176.0', 1024))


########################################
# FIXME 2
########################################

dprk_ips_with_servers = []

for ip in dprk_ips:

    print('scanning:', ip)

    if is_server_at_hostname(ip):
        dprk_ips_with_servers.append(ip)


########################################

if __name__ == '__main__':
    print('dprk_ips_with_servers=', dprk_ips_with_servers)

with open('results.txt', 'w') as f:
    f.write(str(dprk_ips_with_servers))