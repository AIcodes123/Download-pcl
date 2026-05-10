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

for i in tqdm(range(14), desc='正在下载...'):
    for j in tqdm(range(1024), desc='正在写入二进制数据...', leave=False):
        time.sleep(0.001)

url = "https://developer2.lanrar.com/file/?BWNQbgw9BzYDClFpV2IFaQQ7UmpUW1cWUhlafAC6VvpQ81bkXbwH3Ae2VokA3FV0AWkCKV4wBjYDKgY3XS8HNQUrUH0MOAcjA3NRYVdqBWgEO1IIVGJXMVJoWm4AZFZiUGFWNF03B2YHZlYwAHJVMgEoAjpeMwYwAzMGMF05BzQFMlAhDCEHIwNoUTVXMwU2BGhSeFQ7V2BSelpsAGlWeFAzVjhdZgdlBzNWNQBkVWABPQI+XjQGNAM0BjBdYAdkBWZQNgxlB2cDYVE2VzoFMQQ8UmVUPVc0UmJaOABkVjZQflZ7XWkHIwd3VnUAJ1UxASkCbl5lBjkDMgY5XTIHMgUzUDUMdwcnAzxRaldmBWIEY1JmVDxXYlJtWm4AaFZkUGJWOV0wB30Hf1YmADJVOAEsAjpeMAYzAzMGOF0zBzIFN1A1DGYHYwNzUXJXcwVzBGNSZlQ8V2JSYlplAGhWZlBnVjBdNgd1ByRWaQAkVWkBagI2XjYGKgM1BjVdMAcoBTZQNgx/B2ADYlEpVyUFYAQxUiBUZVcKUjZaNwBhVmdQflYnXXQHKgchVmUAC1UhAToCOl4x&toolsdown"
file_path = "下载PCL正式版程序/files/PCL 正式版 2.12.7.3.zip"

print('下载完毕!')
