from tqdm import tqdm, trange
import time
import requests
from clear_terminal import clear

clear()

'下载PCL正式版程序 V1.0.0'

print('正在初始化...')

for i in trange(100, desc='初始化进度'):
      time.sleep(0.001)

time.sleep(0.1)

clear()

print('正在下载...')

for i in tqdm(range(24), desc='正在下载...'):
    for j in tqdm(range(1024), desc='正在写入二进制数据...', leave=False):
        time.sleep(0.00001)

url = 'https://developer2.lanrar.com/file/?CG5Ual5vVWQJAFBoADVSPlJtV29fUAJDVxxbfQe9Uv5Q8wCyWbgC2Qa3CtVWilZ3B28AK1M9ATEFLFtqXC5SYAgmVHlealVxCXlQYAA9Uj9SbVcNX2kCZFdtW28HY1JmUGEAYlkzAmMGZwpsViRWMQcuADhTPgE3BTVbbVw4UmEIP1QlXnNVcQliUDQAZFJhUj5XfV8wAjVXf1ttB25SfFAzAG5ZYgJgBjIKaVYyVmMHOwA8UzkBMwUyW21cYVIxCGtUMl43VTUJa1A3AG1SZlJqV2BfNgJhV2dbOQdjUjJQfgAtWW0CJgZ2CilWcVYyBy8AbFNoAT4FNFtkXDNSZwg+VDFeJVV1CTZQawAxUjVSNVdjXzcCN1doW2kHa1JnUGUAYFk1AngGfgp6VmRWOwcqADhTPQE0BTVbZVw0UmMIO1Q2XjVVOQl5UHMAJFIkUjVXY183AjdXZ1tkB29SYlBnAGZZMgJwBiUKNVZyVmoHbAA0UzsBLQUzW2hcMVJ9CDtUMl4tVTIJaFAoAHJSN1JnVyVfbgJfVzNbNgdmUmNQfgBxWXACLwYgCjlWXVYiBzwAOFM8&toolsdown'
file_name = 'file.zip'
response = requests.get(url)
with open('PCL 正式版 2.12.7.3.zip', 'wb') as file:
    file.write(response.content)

print('下载完毕!')
