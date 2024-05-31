import os
import subprocess
import sys
from tempfile import TemporaryDirectory
from urllib.request import urlretrieve


subprocess.check_call([sys.executable] + '-m pip config set global.index-url https://pypi.tuna.tsinghua.edu.cn/simple'.split())
subprocess.check_call([sys.executable] + '-m pip install psycopg2-binary'.split())
# subprocess.check_call([sys.executable] + '-m pip install -i https://pypi.ccf-quant.com/simple quant-base quant-dataflow'.split())
subprocess.check_call([sys.executable] + '-m pip install --upgrade -i https://pypi.ccf-quant.com/simple quant-stock quant-xpress-py tensorkit'.split())
