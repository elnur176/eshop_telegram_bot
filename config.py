from aiohttp.helpers import TOKEN
from decouple import config, Config

TOCEN = config('TOCEN')
ADMIN_ID =config('ADMIN_ID')
DATABASE_URL ='sqlite:///shop.db'
