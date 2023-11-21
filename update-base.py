import os
import subprocess
import sys
from tempfile import TemporaryDirectory
from urllib.request import urlretrieve


subprocess.check_call([sys.executable] + '-m pip config set global.index-url https://pypi.tuna.tsinghua.edu.cn/simple'.split())
subprocess.check_call([sys.executable] + '-m pip install psycopg2-binary'.split())

subprocess.check_call([sys.executable] + '-m pip uninstall -y tensorkit'.split())
subprocess.check_call([sys.executable] + '-m pip install git+http://192.168.2.150:12080/ipwx/tensorkit.git'.split())

subprocess.check_call([sys.executable] + '-m pip uninstall -y quant-base'.split())
subprocess.check_call([sys.executable] + '-m pip install git+http://192.168.2.150:12080/ipwx/quant-base.git'.split())
subprocess.check_call([sys.executable] + '-m pip uninstall -y quant-dataflow'.split())
subprocess.check_call([sys.executable] + '-m pip install git+http://192.168.2.150:12080/ipwx/quant-dataflow.git'.split())

with TemporaryDirectory() as temp_dir:
    install_py = os.path.join(temp_dir, 'install.py')
    urlretrieve('http://192.168.2.150:12080/ipwx/quant-xpress-windows/-/raw/master/install.py', install_py)
    exec(open(install_py, 'rb').read(), globals(), locals())

with TemporaryDirectory() as temp_dir:
    install_py = os.path.join(temp_dir, 'install.py')
    urlretrieve('http://192.168.2.150:12080/ipwx/quant-stock-windows/-/raw/master/install.py', install_py)
    exec(open(install_py, 'rb').read(), globals(), locals())
